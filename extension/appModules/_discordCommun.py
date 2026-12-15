# -*- coding: utf-8 -*-
"""Discord App Access : ce qui sert aux deux applications Discord (trace, dossier des rapports)."""

import os
import time

import globalVars
from logHandler import log

# Dossier des rapports et de la trace, dans la configuration de NVDA.
DOSSIER_RAPPORTS = "discordAppAccess-reports"
# Au-delà, la trace repart de zéro.
TRACE_MAX = 200000
# Classe de la fenêtre de la nouvelle application Discord (« Phoenix », écrite en Rust).
CLASSE_FENETRE_PHOENIX = "Zed::Window"


WM_MOUSEWHEEL = 0x020A


def messageDeMolette(x, y, crans):
	"""(message, wParam, lParam) d'un tour de molette au point d'écran (x, y) ; crans > 0 vers le haut."""
	return (WM_MOUSEWHEEL, ((120 * crans) & 0xFFFF) << 16, ((y & 0xFFFF) << 16) | (x & 0xFFFF))


def posterMessages(fenetre, messages):
	"""Poste les messages (message, wParam, lParam) à la fenêtre, dans l'ordre, sans attendre.

	Pour Phoenix, à la place de vraies touches ou d'une vraie molette : rien ne passe par le clavier, la souris ou
	NVDA, le pointeur ne bouge pas, les touches tenues par l'utilisateur ne s'y mêlent pas (essais du 15/12 :
	défilement, lettres, flèches et retour arrière acceptés ; une fenêtre cachée ne défile pas). Rend le nombre
	de messages postés."""
	import ctypes
	from ctypes import wintypes
	# Une bibliothèque à nous : changer les types de la fonction partagée de ctypes.windll toucherait NVDA.
	poster = ctypes.WinDLL("user32").PostMessageW
	poster.argtypes = (wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
	poster.restype = wintypes.BOOL
	postes = 0
	for message, wParam, lParam in messages:
		if poster(fenetre, message, wParam, lParam):
			postes += 1
	return postes


def _lire(obj, attribut):
	try:
		return getattr(obj, attribut)
	except Exception:
		return None


def estPhoenix(obj):
	"""Vrai pour un élément de la nouvelle application Discord, faux pour l'ancienne (Chromium)."""
	return _lire(obj, "windowClassName") == CLASSE_FENETRE_PHOENIX


def dossierRapports():
	dossier = os.path.join(globalVars.appArgs.configPath, DOSSIER_RAPPORTS)
	os.makedirs(dossier, exist_ok=True)
	return dossier


def tracer(texte):
	"""Note ce qui arrive au focus, pour comprendre un blocage après coup."""
	try:
		chemin = os.path.join(dossierRapports(), "trace.txt")
		grand = os.path.isfile(chemin) and os.path.getsize(chemin) > TRACE_MAX
		with open(chemin, "w" if grand else "a", encoding="utf-8") as f:
			f.write("%s %s\n" % (time.strftime("%d %H:%M:%S"), texte))
	except Exception:
		log.debug("discordAppAccess : trace impossible", exc_info=True)

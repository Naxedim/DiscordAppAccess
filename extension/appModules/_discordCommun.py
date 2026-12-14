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

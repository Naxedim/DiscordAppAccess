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


# Signes gardés tels quels dans un texte masqué : ils disent la forme du texte, rien de personnel.
PONCTUATION = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~«»’‘“”…–—·•"
# Attributs IA2 de l'ancien Discord sans rien de personnel (les autres sont masqués : id, src, href...).
IA2_SURS = {"tag", "display", "xml-roles", "class", "haspopup", "text-model", "explicit-name", "formatting",
	"text-input-type", "level", "setsize", "posinset", "live", "relevant", "atomic", "busy"}


def masquer(texte):
	"""Un texte venu de Discord sans rien de personnel, pour les rapports et la trace (demande du joueur, 16/12) :
	lettres -> x, chiffres -> 0, émojis et autres signes -> *. Espaces et ponctuation restent : la forme du texte
	(longueurs, virgules, heures) suffit pour comprendre une page mal lue. None reste None."""
	if texte is None:
		return None
	sortie = []
	for c in str(texte):
		if c.isalpha():
			sortie.append("x")
		elif c.isdigit():
			sortie.append("0")
		elif c.isspace() or c in PONCTUATION:
			sortie.append(c)
		else:
			sortie.append("*")
	return "".join(sortie)


def masquerIA2(attributs):
	"""Attributs IA2 (dictionnaire) : valeurs gardées pour les clés sûres, masquées pour les autres."""
	try:
		return {cle: (valeur if cle in IA2_SURS else masquer(valeur)) for cle, valeur in attributs.items()}
	except Exception:
		return masquer(attributs)


_derniersAvertissements = {}
# Un même avertissement au journal au plus une fois par cette durée (secondes).
DELAI_AVERTISSEMENT = 60


def avertir(texte):
	"""Erreur au journal normal (niveau warning, avec la trace), au plus une fois par minute pour un même texte.
	Audit 1.3.4 : les échecs de relecture n'étaient écrits qu'en debug, invisibles, et cachaient un bogue ;
	toutes les 500 ms au niveau warning, ils rempliraient le journal. À appeler dans un « except »."""
	maintenant = time.monotonic()
	if maintenant - _derniersAvertissements.get(texte, -DELAI_AVERTISSEMENT) >= DELAI_AVERTISSEMENT:
		_derniersAvertissements[texte] = maintenant
		log.warning(texte, exc_info=True)
	else:
		log.debugWarning(texte, exc_info=True)


WM_MOUSEWHEEL = 0x020A


def messageDeMolette(x, y, crans):
	"""(message, wParam, lParam) d'un tour de molette au point d'écran (x, y) ; crans > 0 vers le haut."""
	return (WM_MOUSEWHEEL, ((120 * crans) & 0xFFFF) << 16, ((y & 0xFFFF) << 16) | (x & 0xFFFF))


WM_MOUSEMOVE = 0x0200


def messageDeSurvol(fenetre, x, y):
	"""(message, wParam, lParam) d'un survol de la souris au point d'écran (x, y). WM_MOUSEMOVE veut le point dans la
	fenêtre (coordonnées client), au contraire de la molette."""
	import ctypes
	from ctypes import wintypes
	point = wintypes.POINT(x, y)
	versClient = ctypes.WinDLL("user32").ScreenToClient
	versClient.argtypes = (wintypes.HWND, ctypes.POINTER(wintypes.POINT))
	versClient.restype = wintypes.BOOL
	versClient(fenetre, ctypes.byref(point))
	return (WM_MOUSEMOVE, 0, ((point.y & 0xFFFF) << 16) | (point.x & 0xFFFF))


WM_NULL = 0x0000
SMTO_BLOCK = 0x0001
SMTO_ABORTIFHUNG = 0x0002
# Attente maximale de la réponse de Discord avant de le croire figé (millisecondes).
DELAI_REPONSE = 150


def repond(fenetre, delai=DELAI_REPONSE):
	"""Vrai si la fenêtre traite ses messages (WM_NULL rendu en moins de delai ms).

	Phoenix se fige parfois (jusqu'à 47 s, journaux du 15 et du 16/12) ; un appel UIA fait pendant ce temps
	attend avec lui sur le fil de NVDA, qui reste muet, clavier compris. Ce test coûte moins d'une milliseconde
	quand Discord répond, delai ms au plus sinon. Pas de fenêtre ou ctypes en erreur : vrai (rien n'est sauté par
	erreur) ; une fenêtre fermée : faux (rien à lire)."""
	if not fenetre:
		return True
	try:
		import ctypes
		from ctypes import wintypes
		envoyer = ctypes.WinDLL("user32").SendMessageTimeoutW
		envoyer.argtypes = (wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM, wintypes.UINT,
			wintypes.UINT, ctypes.POINTER(ctypes.c_size_t))
		envoyer.restype = ctypes.c_size_t
		resultat = ctypes.c_size_t()
		return bool(envoyer(fenetre, WM_NULL, 0, 0, SMTO_BLOCK | SMTO_ABORTIFHUNG, delai, ctypes.byref(resultat)))
	except Exception:
		return True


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

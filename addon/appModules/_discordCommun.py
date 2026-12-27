# -*- coding: utf-8 -*-
"""Discord App Access : ce qui sert aux deux applications Discord (trace, dossier des rapports)."""

import os
import re
import time

import globalVars
from logHandler import log

# Dossier des rapports et de la trace, dans la configuration de NVDA.
DOSSIER_RAPPORTS = "discordAppAccess-reports"
# Au-delà, la trace repart de zéro.
TRACE_MAX = 200000
# Classe de la fenêtre de la nouvelle application Discord (« Phoenix », écrite en Rust).
CLASSE_FENETRE_PHOENIX = "Zed::Window"


PONCTUATION = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~«»’‘“”…–—·•"
# Seuls signes gardés dans un texte masqué, isolés ou en fin de mot : Discord assemble ses noms avec les deux premiers
# (« Auteur , message , 12:05 »), NVDA écrit le dernier à la place d'un objet sans texte.
SIGNES_GARDES = (",", ":", "\ufffc")
# Mots montrés au début et à la fin d'une ligne, lignes au début et à la fin d'un texte ; entre les deux, « … ».
MOTS_AU_BORD = 3
LIGNES_AU_BORD = 2
# Mot -> numéro, tant que NVDA tourne : le même mot a le même numéro dans la trace et dans tous les rapports.
_numeros = {}
# Attributs IA2 de l'ancien Discord sans rien de personnel (les autres sont masqués : id, src, href, et setsize ou
# posinset, qui disent combien d'amis ou de membres).
IA2_SURS = {"tag", "display", "xml-roles", "class", "haspopup", "text-model", "explicit-name", "formatting",
	"text-input-type", "level", "live", "relevant", "atomic", "busy"}


def _bords(liste, nombre, montrer):
	"""montrer(x) pour le début et la fin de la liste, « … » à la place du milieu : sa longueur ne se devine pas."""
	if len(liste) <= 2 * nombre:
		return [montrer(x) for x in liste]
	return [montrer(x) for x in liste[:nombre]] + ["…"] + [montrer(x) for x in liste[-nombre:]]


def _masquerMot(mot):
	if mot in SIGNES_GARDES:
		return mot
	coeur = mot.strip(PONCTUATION)
	fin = mot[-1] if mot[-1] in SIGNES_GARDES else ""
	if any(c.isalpha() for c in coeur):
		return "m%d%s" % (_numeros.setdefault(coeur, len(_numeros) + 1), fin)
	if any(c.isdigit() for c in coeur):
		# Une heure ou une date reste reconnaissable (0:0, 0/0/0), sans sa valeur.
		return (re.sub(r"\d+", "0", coeur) if re.fullmatch(r"\d+([:./]\d+)*", coeur) else "0") + fin
	return "*"


def _masquerLigne(ligne):
	propre = " ".join(_bords(ligne.split(), MOTS_AU_BORD, _masquerMot))
	# L'espace au bord reste : deux textes collés l'un à l'autre sont une faute à voir.
	return " " * ligne[:1].isspace() + propre + " " * (bool(propre) and ligne[-1:].isspace())


def masquer(texte):
	"""Un texte venu de Discord sans rien de personnel, pour les rapports et la trace (demandes du joueur, 16 et 26/12).

	Mot -> m et un numéro, nombre -> 0, émoji ou signe -> *. Le premier masquage (lettres -> x) gardait la longueur des
	mots et la ponctuation : mesuré le 26/12 sur une vraie page, la moitié des textes avaient une forme à eux seuls, donc
	un pseudo ou un message se reconnaissait. Ce qui sert à comprendre une page mal lue reste : un même mot lu deux fois
	a le même numéro, et l'on voit les virgules, les heures, les retours à la ligne. None reste None."""
	if texte is None:
		return None
	return "\n".join(_bords(str(texte).split("\n"), LIGNES_AU_BORD, _masquerLigne))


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


# « (3) » ou « • » devant le titre de la fenêtre : messages non lus, pas un changement de salon.
NON_LUS = re.compile(r"^(?:\(\d+\+?\)|•)\s*")


def titreSansCompteur(titre):
	return NON_LUS.sub("", titre or "") or None


WM_MOUSEWHEEL = 0x020A


# Molette de Phoenix : 100 px par cran, exactement (journal du 16/12). Un message porte au plus CRANS_PAR_MESSAGE crans
# (le nombre doit tenir sur 16 bits signés).
PIXELS_PAR_CRAN = 100
CRANS_PAR_MESSAGE = 200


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
# Fenêtre figée : la réponse sert aussi aux tests des 300 ms qui suivent. Une seule flèche en fait trois ou quatre, NVDA
# attendait à chacun (relecture du 27/12).
DUREE_FIGE = 0.3
_figes = {}


def repond(fenetre, delai=DELAI_REPONSE):
	"""Vrai si la fenêtre traite ses messages (WM_NULL rendu en moins de delai ms).

	Phoenix se fige parfois (jusqu'à 47 s, journaux du 15 et du 16/12) ; un appel UIA fait pendant ce temps
	attend avec lui sur le fil de NVDA, qui reste muet, clavier compris. Ce test coûte moins d'une milliseconde
	quand Discord répond, delai ms au plus sinon. Pas de fenêtre ou ctypes en erreur : vrai (rien n'est sauté par
	erreur) ; une fenêtre fermée : faux (rien à lire)."""
	if not fenetre:
		return True
	vu = _figes.get(fenetre)
	if vu is not None and time.monotonic() - vu < DUREE_FIGE:
		return False
	try:
		import ctypes
		from ctypes import wintypes
		envoyer = ctypes.WinDLL("user32").SendMessageTimeoutW
		envoyer.argtypes = (wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM, wintypes.UINT,
			wintypes.UINT, ctypes.POINTER(ctypes.c_size_t))
		envoyer.restype = ctypes.c_size_t
		resultat = ctypes.c_size_t()
		ok = bool(envoyer(fenetre, WM_NULL, 0, 0, SMTO_BLOCK | SMTO_ABORTIFHUNG, delai, ctypes.byref(resultat)))
	except Exception:
		return True
	if ok:
		_figes.pop(fenetre, None)
	else:
		_figes[fenetre] = time.monotonic()
	return ok


def auPremierPlan(fenetre):
	"""Vrai si Discord est au premier plan : la fenêtre donnée, ou une autre du même processus (relecture du 16/12). Faux
	aussi si on ne peut pas le savoir : une touche, un clic ou un focus tomberait peut-être dans une autre application."""
	if not fenetre:
		return False
	try:
		import winUser
		devant = winUser.getForegroundWindow()
		return bool(devant) and (
			winUser.getWindowThreadProcessID(devant)[0] == winUser.getWindowThreadProcessID(fenetre)[0])
	except Exception:
		log.debugWarning("discordAppAccess : fenêtre au premier plan illisible", exc_info=True)
		return False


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


# Marge (pixels) gardée dans la partie visible d'une liste.
MARGE_VISIBLE = 5


def rectangle(element):
	"""La place à l'écran d'un élément UIA : (gauche, haut, droite, bas)."""
	r = element.CurrentBoundingRectangle
	return r.left, r.top, r.right, r.bottom


def milieuVisible(lieu, vue):
	"""Le point (écran) où survoler ou cliquer un élément : son milieu, ramené dans la partie visible de sa liste. lieu
	et vue : (gauche, haut, droite, bas). None si l'élément n'est pas visible du tout."""
	gauche, haut, droite, bas = lieu
	if vue is not None:
		vGauche, vHaut, vDroite, vBas = vue
		if bas <= vHaut or haut >= vBas or droite <= vGauche or gauche >= vDroite:
			return None
		haut, bas = max(haut, vHaut + MARGE_VISIBLE), min(bas, vBas - MARGE_VISIBLE)
		gauche, droite = max(gauche, vGauche), min(droite, vDroite)
	if bas <= haut or droite <= gauche:
		return None
	return (gauche + droite) // 2, (haut + bas) // 2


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


_seanceNotee = False


def tracer(texte):
	"""Note ce qui arrive au focus, pour comprendre un blocage après coup."""
	global _seanceNotee
	try:
		chemin = os.path.join(dossierRapports(), "trace.txt")
		grand = os.path.isfile(chemin) and os.path.getsize(chemin) > TRACE_MAX
		heure = time.strftime("%d %H:%M:%S")
		with open(chemin, "w" if grand else "a", encoding="utf-8") as f:
			if not _seanceNotee:
				# Un numéro ne désigne le même mot que jusqu'à la séance suivante.
				f.write("%s nouvelle séance de NVDA, numéros des mots remis à 1\n" % heure)
				_seanceNotee = True
			f.write("%s %s\n" % (heure, texte))
	except Exception:
		log.debug("discordAppAccess : trace impossible", exc_info=True)

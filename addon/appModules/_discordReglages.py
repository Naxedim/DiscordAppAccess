# -*- coding: utf-8 -*-
"""Discord App Access : réglages de l'extension (section discordAppAccess de la configuration de NVDA).

Mode navigation (demande du joueur, 16/12) : activé par défaut. Désactivé, l'extension ne fait plus de page dans la
nouvelle application : on se sert alors de la navigation au clavier de Discord lui-même (Tab, flèches, F6), et ses
touches sur un message (q, r, e, p...) lui arrivent toutes. L'ancienne application n'est pas concernée (joueur,
27/12) : c'est une page web de base, et NVDA+espace y laisse déjà passer les touches.
Il se change dans le panneau « Discord App Access » des paramètres de NVDA ou par NVDA+alt+n dans Discord.

Lecture des nouveaux messages (demande du joueur, 28/12) : désactivée par défaut, un salon actif parlerait sans arrêt.
Même panneau, ou NVDA+alt+a dans Discord.

Qui est en train d'écrire (demande du joueur, 28/12) : dit par défaut, comme dans l'ancienne application, où NVDA le lit
de lui-même. Même panneau.

Manière de lire les messages (demande du joueur, 31/12), même panneau : nouveaux messages dits en entier, par leur auteur ou
par un son ; combien d'un coup ; leur longueur ; quand leur heure est dite.

Arrivée dans un salon (demande du joueur, 31/12), les deux applications, même panneau : le champ pour écrire, le dernier
message, ou là où Discord met le focus.

Ancres sur des salons et des serveurs (demande du joueur, 31/12), même panneau : expérimental, donc désactivé par défaut.

Langue du correcteur (demande du joueur, 31/12), même panneau : celle de NVDA, ou une langue que Windows sait corriger.
"""

import config
from logHandler import log

from appModules._discordCommun import estPhoenix

SECTION = "discordAppAccess"
CLE_NAVIGATION = "browseMode"
CLE_NOUVEAUX = "readNewMessages"
CLE_ECRITURE = "reportTyping"
CLE_ANNONCE = "newMessageStyle"
CLE_MAXIMUM = "newMessagesMax"
CLE_LONGUEUR = "newMessageLength"
CLE_HEURE = "messageTime"
CLE_ARRIVEE = "channelFocus"
CLE_ANCRES = "anchors"
# Étiquette de Windows (« fr-FR ») ; vide : automatique.
CLE_LANGUE = "spellingLanguage"
# Valeurs de newMessageStyle et de messageTime, dans l'ordre du panneau.
ANNONCES = ANNONCE_ENTIERE, ANNONCE_AUTEUR, ANNONCE_SON = ("full", "author", "sound")
HEURES = HEURE_JAMAIS, HEURE_RELECTURE, HEURE_TOUJOURS = ("never", "rereading", "always")
ARRIVEES = ARRIVEE_CHAMP, ARRIVEE_MESSAGE, ARRIVEE_DISCORD = ("field", "message", "discord")
MAXIMUM_LE_PLUS_GRAND = 20
# Longueurs proposées, en caractères ; 0 : le message entier.
LONGUEURS = (0, 100, 200, 500, 1000)
DEFAUTS = {
	CLE_NAVIGATION: True, CLE_NOUVEAUX: False, CLE_ECRITURE: True, CLE_ANNONCE: ANNONCE_ENTIERE, CLE_MAXIMUM: 5,
	CLE_LONGUEUR: 0, CLE_HEURE: HEURE_RELECTURE, CLE_LANGUE: "",
	CLE_ARRIVEE: ARRIVEE_CHAMP, CLE_ANCRES: False,
}
SPECS = {
	CLE_ANNONCE: "option(%s, default=%s)" % (", ".join(ANNONCES), ANNONCE_ENTIERE),
	CLE_MAXIMUM: "integer(default=5, min=1, max=%d)" % MAXIMUM_LE_PLUS_GRAND,
	CLE_LONGUEUR: "integer(default=0, min=0)",
	CLE_HEURE: "option(%s, default=%s)" % (", ".join(HEURES), HEURE_RELECTURE),
	CLE_ARRIVEE: "option(%s, default=%s)" % (", ".join(ARRIVEES), ARRIVEE_CHAMP),
	CLE_LANGUE: "string(default='')",
}


def declarer():
	"""Ajoute les réglages à la configuration de NVDA, sans effacer ceux de la mise à jour (même section)."""
	try:
		spec = config.conf.spec.setdefault(SECTION, {})
		for cle, defaut in DEFAUTS.items():
			spec.setdefault(cle, SPECS.get(cle, "boolean(default=%s)" % defaut))
	except Exception:
		log.debugWarning("discordAppAccess : réglages non déclarés", exc_info=True)


def reglage(cle):
	"""La valeur d'un réglage de DEFAUTS, sa valeur par défaut s'il est illisible."""
	try:
		return type(DEFAUTS[cle])(config.conf[SECTION][cle])
	except Exception:
		return DEFAUTS[cle]


def changerReglage(cle, valeur):
	config.conf[SECTION][cle] = type(DEFAUTS[cle])(valeur)


def ditQuiEcrit():
	"""Qui est en train d'écrire est-il dit de soi-même ? Jamais si NVDA est réglé pour taire ce qui change tout seul
	(« Annoncer les changements de contenu dynamique », NVDA+5) : l'ancienne application se tait alors aussi."""
	try:
		if not config.conf["presentation"]["reportDynamicContentChanges"]:
			return False
	except Exception:
		log.debugWarning("discordAppAccess : réglage du contenu dynamique illisible", exc_info=True)
	return reglage(CLE_ECRITURE)


def modeNavigation():
	"""Vrai si l'extension doit faire le mode navigation dans Discord."""
	return reglage(CLE_NAVIGATION)


def changerModeNavigation(actif):
	"""Enregistre le réglage puis l'applique tout de suite à Discord."""
	changerReglage(CLE_NAVIGATION, actif)
	appliquer()


def appliquer():
	"""Ferme les pages du mode navigation de la nouvelle application, ou en refait une, sans attendre un changement de focus.
	Désactivé : pages fermées. Activé : NVDA ne crée une page qu'aux ancêtres nouveaux du focus ; on la demande
	donc nous-mêmes, du haut vers le bas, pour le focus actuel. Le focus n'est pas relu : la phrase de la touche
	suffit et ne doit pas être coupée. Depuis les paramètres de NVDA, le retour dans Discord fait le reste."""
	import api
	import treeInterceptorHandler
	actif = modeNavigation()
	if not actif:
		for page in list(treeInterceptorHandler.runningTable):
			if estPhoenix(getattr(page, "rootNVDAObject", None)):
				treeInterceptorHandler.killTreeInterceptor(page)
	focus = api.getFocusObject()
	if not estPhoenix(focus):
		return
	if actif:
		famille, page = list(api.getFocusAncestors()) + [focus], None
		for obj in famille:
			try:
				page = treeInterceptorHandler.update(obj)
				if page:
					break
			except Exception:
				log.debugWarning("discordAppAccess : page du mode navigation non créée", exc_info=True)
		if page:
			try:
				_donnerLaPage(page, famille, focus)
			except Exception:
				log.debugWarning("discordAppAccess : page du mode navigation non donnée au focus", exc_info=True)
	log.info("discordAppAccess : mode navigation %s" % ("activé" if actif else "désactivé"))


def _donnerLaPage(page, famille, focus):
	"""Le focus et ses ancêtres gardent en mémoire « pas de page » : sans cela, NVDA disait « activé » et les touches
	allaient encore à Discord jusqu'au changement de focus (audit 1.4.2). NVDA+espace fait de même dans NVDA. Le curseur va
	sur le focus, sans rien dire."""
	for obj in famille:
		if obj in page:
			obj.treeInterceptor = page
	placer = getattr(page, "curseurSurLeFocus", None)
	if placer is not None:
		placer(focus)
	if getattr(page, "isReady", False):
		import braille
		braille.handler.handleGainFocus(page)


declarer()

# -*- coding: utf-8 -*-
"""Discord App Access : réglages de l'extension (section discordAppAccess de la configuration de NVDA).

Mode navigation (demande du joueur, 16/12) : activé par défaut. Désactivé, l'extension ne fait plus de page dans la
nouvelle application : on se sert alors de la navigation au clavier de Discord lui-même (Tab, flèches, F6), et ses
touches sur un message (q, r, e, p...) lui arrivent toutes. L'ancienne application n'est pas concernée (joueur,
27/12) : c'est une page web de base, et NVDA+espace y laisse déjà passer les touches.
Il se change dans le panneau « Discord App Access » des paramètres de NVDA ou par NVDA+alt+n dans Discord.
"""

import config
from logHandler import log

from appModules._discordCommun import estPhoenix

SECTION = "discordAppAccess"
CLE_NAVIGATION = "browseMode"


def declarer():
	"""Ajoute le réglage à la configuration de NVDA, sans effacer ceux de la mise à jour (même section)."""
	try:
		spec = config.conf.spec.setdefault(SECTION, {})
		spec.setdefault(CLE_NAVIGATION, "boolean(default=True)")
	except Exception:
		log.debugWarning("discordAppAccess : réglage du mode navigation non déclaré", exc_info=True)


def modeNavigation():
	"""Vrai si l'extension doit faire le mode navigation dans Discord (vrai aussi si le réglage est illisible)."""
	try:
		return bool(config.conf[SECTION][CLE_NAVIGATION])
	except Exception:
		return True


def changerModeNavigation(actif):
	"""Enregistre le réglage puis l'applique tout de suite à Discord."""
	config.conf[SECTION][CLE_NAVIGATION] = bool(actif)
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
		for obj in list(api.getFocusAncestors()) + [focus]:
			try:
				if treeInterceptorHandler.update(obj):
					break
			except Exception:
				log.debugWarning("discordAppAccess : page du mode navigation non créée", exc_info=True)
	log.info("discordAppAccess : mode navigation %s" % ("activé" if actif else "désactivé"))


declarer()

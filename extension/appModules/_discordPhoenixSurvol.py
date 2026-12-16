# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : le curseur de NVDA tient lieu de pointeur.

Certains boutons n'existent que sous la souris : « Y aller » d'un message épinglé (joueur, 16/12 : seul le premier
l'avait). Quand le curseur du mode navigation arrive sur un message d'une fenêtre de Discord (messages épinglés,
boîte de réception...), un survol est posté à la fenêtre au milieu du message (WM_MOUSEMOVE, comme la molette :
le vrai pointeur ne bouge pas), puis la page est relue pour lire le bouton apparu.

Essais de l'assistant (16/12) : Discord au premier plan, le survol posté fait apparaître « Y aller » sur le message
visé ; Discord derrière une autre fenêtre, rien. Sur un message du salon, le survol n'ajoute rien de lisible :
seulement dans les fenêtres, donc.
"""

import time

import controlTypes
import wx
from logHandler import log

from . import _discordPhoenixReperes as reperes
from ._discordCommun import messageDeSurvol, posterMessages, repond

Role = controlTypes.Role

# Relecture après le survol : Phoenix montre le bouton en moins de 600 ms (essai du 16/12).
DELAI_APRES_SURVOL = 300
# Marge (pixels) gardée dans la partie visible de la liste.
MARGE_SURVOL = 5


def _estArticle(fiche):
	return fiche.champ is not None and fiche.champ.get("role") == Role.ARTICLE


def _estListe(fiche):
	return fiche.champ is not None and fiche.champ.get("role") == Role.LIST


def pointDeSurvol(lieu, vue):
	"""Le point (écran) où survoler un message : son milieu, ramené dans la partie visible de sa liste. lieu et vue :
	(gauche, haut, droite, bas). None si le message n'est pas visible du tout."""
	gauche, haut, droite, bas = lieu
	if vue is not None:
		vGauche, vHaut, vDroite, vBas = vue
		if bas <= vHaut or haut >= vBas or droite <= vGauche or gauche >= vDroite:
			return None
		haut, bas = max(haut, vHaut + MARGE_SURVOL), min(bas, vBas - MARGE_SURVOL)
		gauche, droite = max(gauche, vGauche), min(droite, vDroite)
	if bas <= haut or droite <= gauche:
		return None
	return (gauche + droite) // 2, (haut + bas) // 2


def _rectangle(element):
	r = element.CurrentBoundingRectangle
	return r.left, r.top, r.right, r.bottom


class Survol:
	"""Pièce du document : survol du message sous le curseur, dans les fenêtres de Discord."""

	_ridSurvole = None

	def _survoler(self, decalage):
		try:
			page = self._page
			if not reperes.dansUneBoite(page, decalage):
				# Hors des fenêtres : au retour, le message sera survolé de nouveau (fenêtre rouverte).
				self._ridSurvole = None
				return
			articles = page.fichesContenant(decalage, _estArticle)
			if not articles or articles[0].noeud.element is None:
				return
			article = articles[0]
			if article.noeud.rid is not None and article.noeud.rid == self._ridSurvole:
				return
			fenetre = self.rootNVDAObject.windowHandle
			import winUser
			if winUser.getForegroundWindow() != fenetre or not repond(fenetre):
				# Discord derrière une autre fenêtre : le survol n'y fait rien (essai du 16/12). Figé : rien.
				return
			listes = page.fichesContenant(decalage, _estListe)
			vue = _rectangle(listes[0].noeud.element) if listes and listes[0].noeud.element is not None else None
			point = pointDeSurvol(_rectangle(article.noeud.element), vue)
			if point is None:
				return
			if posterMessages(fenetre, [messageDeSurvol(fenetre, *point)]):
				self._ridSurvole = article.noeud.rid
				self._dernierSurvol = time.monotonic()
				wx.CallLater(DELAI_APRES_SURVOL, self._relireApresSurvol)
		except Exception:
			log.debugWarning("discordAppAccess : survol impossible", exc_info=True)

	def _relireApresSurvol(self):
		try:
			if getattr(self, "_termine", False) or not self.isAlive or not self._discordRepond():
				return
			if self._relire("survol"):
				import braille
				braille.handler.handleUpdate(self)
		except Exception:
			log.debugWarning("discordAppAccess : relecture après survol impossible", exc_info=True)

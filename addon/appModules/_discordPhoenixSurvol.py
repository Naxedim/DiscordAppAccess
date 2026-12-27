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

import controlTypes
import wx
from logHandler import log

from . import _discordPhoenixReperes as reperes
from ._discordCommun import messageDeSurvol, milieuVisible, posterMessages, rectangle, repond
from ._discordPhoenixZones import RESTE, TOUS

Role = controlTypes.Role

# Relecture après le survol : Phoenix montre le bouton en moins de 600 ms (essai du 16/12).
DELAI_APRES_SURVOL = 300


def _estArticle(fiche):
	return fiche.champ is not None and fiche.champ.get("role") == Role.ARTICLE


def _estListe(fiche):
	return fiche.champ is not None and fiche.champ.get("role") == Role.LIST


class Survol:
	"""Pièce du document : survol du message sous le curseur, dans les fenêtres de Discord."""

	_ridSurvole = None
	# Le message survolé à la relecture précédente : ses boutons ne sont plus là, il est relu avec le nouveau.
	_ridRelu = None
	# Une seule relecture en attente : dix messages parcourus vite faisaient dix lectures complètes (audit 1.4.2).
	_minuteurSurvol = None

	def _survoler(self, decalage):
		try:
			if self._lectureContinue():
				# Chaque message lu était survolé, et la page relue sous la voix (relecture du 27/12).
				return
			page = self._page
			if not reperes.dansUneBoite(page, decalage):
				# Hors des fenêtres : au retour, le message sera survolé de nouveau (fenêtre rouverte).
				self._ridSurvole = self._ridRelu = None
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
			vue = rectangle(listes[0].noeud.element) if listes and listes[0].noeud.element is not None else None
			point = milieuVisible(rectangle(article.noeud.element), vue)
			if point is None:
				return
			if posterMessages(fenetre, [messageDeSurvol(fenetre, *point)]):
				self._ridSurvole = article.noeud.rid
				if self._minuteurSurvol is not None:
					self._minuteurSurvol.Stop()
				self._minuteurSurvol = wx.CallLater(DELAI_APRES_SURVOL, self._relireApresSurvol)
		except Exception:
			log.debugWarning("discordAppAccess : survol impossible", exc_info=True)

	def _relireApresSurvol(self):
		"""Seulement la fenêtre du message survolé : le reste n'a pas changé."""
		self._minuteurSurvol = None
		try:
			if getattr(self, "_termine", False) or self._ridSurvole is None or not self.isAlive or not self._discordRepond():
				return
			zone, place = self._zones.zoneDe(self._ridSurvole) if self._zones is not None else (None, None)
			if zone is not None:
				zone.marques.add(place if zone.chemin else RESTE)
				# Fenêtre dont la liste est lue message par message : celui d'avant gardait un bouton « Y aller » qui n'existe
				# plus (relecture du 27/12).
				avant, placeDAvant = self._zones.zoneDe(self._ridRelu)
				if avant is not None:
					avant.marques.add(placeDAvant if avant.chemin else RESTE)
				elif zone.chemin:
					# Premier survol dans cette fenêtre : à l'ouverture, Discord montre déjà le bouton d'un autre message.
					zone.marques.add(TOUS)
			self._ridRelu = self._ridSurvole
			if self._relire("survol") if zone is None else self._relireZones(seulementMarquees=True):
				import braille
				braille.handler.handleUpdate(self)
		except Exception:
			log.debugWarning("discordAppAccess : relecture après survol impossible", exc_info=True)

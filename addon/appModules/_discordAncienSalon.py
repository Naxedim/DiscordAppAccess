# -*- coding: utf-8 -*-
"""Discord App Access, ANCIENNE application : après un changement de salon, le focus dans le champ pour écrire.

Au changement de serveur, l'ancien Discord met lui-même le focus sur la liste des membres, ou sur la page entière dans un
salon où l'on n'écrit pas (joueur, 26/12). Comme dans la nouvelle application : le focus va dans le champ, ou à défaut le
curseur va sur le dernier message, lu. Seulement juste après un changement de salon (le titre de la fenêtre a changé) et
jamais après une touche : F6 ou Tab vers les membres restent libres. Le joueur peut choisir le dernier message partout, ou que
le focus reste où Discord le met (31/12).

Le mode navigation reste (joueur, 27/12) : NVDA mettait le mode formulaire en arrivant dans le champ. Entrée pour écrire.

À retirer avec _discordAncien.py. Aucun texte de Discord : rôles et états seulement.
"""

import itertools
import time

import api
import browseMode
import controlTypes
import core
import textInfos
from logHandler import log

from appModules._discordCommun import _lire, estPhoenix, titreSansCompteur
from appModules._discordReglages import ARRIVEE_CHAMP, ARRIVEE_DISCORD, ARRIVEE_MESSAGE, CLE_ARRIVEE, reglage

# Rôles (noms) sur lesquels Discord pose le focus au lieu du champ : une partie de la page, ou toute la page.
ROLES_CONTENEUR = {"SECTION", "LANDMARK", "REGION", "GROUPING", "DOCUMENT"}
# Millisecondes entre deux essais, et leur nombre : le temps que Discord remplisse le salon et que NVDA le lise.
DELAI_ESSAI = 300
ESSAIS = 6
# Essais pendant lesquels on attend que le titre change (il peut suivre le focus de peu).
ESSAIS_DU_TITRE = 2
# Dernier message choisi pour l'arrivée : lu après ce nombre d'essais, le temps que Discord ajoute les plus récents.
ESSAIS_DU_MESSAGE = 3
# Le titre du salon où l'on s'installe est retenu après ce temps sans autre focus.
DELAI_NOTER = 1000
# Le focus demandé arrive dans le champ avant ce délai (secondes) : pas de mode formulaire.
DUREE_SANS_FORMULAIRE = 2.0
CHAMPS_MAX = 10
PARENTS_MAX = 8


def titreDuSalon(obj):
	"""Le titre de la fenêtre de Discord, sans le nombre de messages non lus ; None si on ne peut pas le lire."""
	try:
		import winUser
		fenetre = winUser.getAncestor(obj.windowHandle, winUser.GA_ROOT)
		return titreSansCompteur(winUser.getWindowText(fenetre))
	except Exception:
		return None


def _objetDe(element):
	return _lire(element, "obj") or _lire(_lire(element, "textInfo"), "NVDAObjectAtStart")


def estLeChamp(obj):
	"""Vrai pour une zone d'édition de plusieurs lignes, comme le champ pour écrire un message.

	La recherche du serveur, placée avant, a aussi plusieurs lignes, mais c'est une liste déroulante modifiable (relevé
	du 27/12) : NVDA la range parmi les zones d'édition, son rôle seul la distingue.
	"""
	if getattr(_lire(obj, "role"), "name", "") != "EDITABLETEXT":
		return False
	etats = {getattr(etat, "name", "") for etat in _lire(obj, "states") or ()}
	return "MULTILINE" in etats and not etats & {"READONLY", "UNAVAILABLE"}


def champPourEcrire(tampon):
	"""Le champ pour écrire un message : la première zone d'édition de plusieurs lignes."""
	for element in itertools.islice(tampon._iterNodesByType("edit"), CHAMPS_MAX):
		obj = _objetDe(element)
		if estLeChamp(obj):
			return obj
	return None


def salonVientDeSOuvrir(tampon):
	"""Vrai si le focus qui arrive dans le champ vient du changement de salon, pas du joueur : aucune touche depuis, et pas
	de mode formulaire choisi avec NVDA+espace."""
	ouvert = getattr(tampon, "salonOuvertA", 0)
	return (
		not getattr(tampon, "disableAutoPassThrough", False) and getattr(tampon, "derniereTouche", 0) <= ouvert
		and time.monotonic() - ouvert < DUREE_SANS_FORMULAIRE)


def dernierMessage(tampon):
	"""La place du dernier message dans la page de NVDA, sinon None."""
	fin = tampon.makeTextInfo(textInfos.POSITION_LAST)
	element = next(iter(tampon._iterNodesByType("article", "previous", fin)), None)
	if element is None:
		return None
	# L'aperçu d'un lien est aussi un article, dans celui du message : le plus extérieur des deux.
	message = courant = _objetDe(element)
	for _ in range(PARENTS_MAX):
		courant = _lire(courant, "parent")
		if courant is None:
			break
		if getattr(_lire(courant, "role"), "name", "") == "ARTICLE":
			message = courant
	try:
		return tampon.makeTextInfo(message)
	except Exception:
		return element.textInfo.copy()


class ChangementDeSalon:
	"""À mêler au module de l'ancienne application, qui appelle suivreLeSalon à chaque focus."""

	_titreNote = None
	_numeroDuFocus = 0

	def suivreLeSalon(self, obj):
		tampon = _lire(obj, "treeInterceptor")
		if estPhoenix(obj) or not tampon:
			return
		self._numeroDuFocus += 1
		self._reprendreLeTitre(tampon)
		arrivee = reglage(CLE_ARRIVEE)
		if self._titreNote is None:
			self._titreNote = titreDuSalon(obj)
		elif arrivee != ARRIVEE_DISCORD and getattr(_lire(obj, "role"), "name", "") in ROLES_CONTENEUR:
			core.callLater(DELAI_ESSAI, self._versLeChamp, obj, self._numeroDuFocus, time.monotonic(), ESSAIS)
			return
		elif estLeChamp(obj):
			# Message privé : Discord met lui-même le focus dans le champ. NVDA traite ce focus juste après.
			debut = time.monotonic()
			if titreDuSalon(obj) not in (None, self._titreNote):
				tampon.salonOuvertA = debut
			if arrivee == ARRIVEE_MESSAGE:
				core.callLater(DELAI_ESSAI, self._versLeChamp, obj, self._numeroDuFocus, debut, ESSAIS)
				return
			core.callLater(DELAI_ESSAI, self._resterEnNavigation, obj, self._numeroDuFocus, debut)
		core.callLater(DELAI_NOTER, self._noterLeTitre, obj, self._numeroDuFocus)

	def _reprendreLeTitre(self, tampon):
		"""Retient le titre d'avant la dernière touche, s'il n'a pas encore servi ; vrai si c'est fait. Le titre lu plus tard
		peut déjà être celui du salon que cette touche ouvre : le changement n'était pas vu et le focus restait sur les
		membres (journal du 27/12, Ctrl+7 une seconde après le salon d'avant)."""
		titre, tampon.titreALaTouche = getattr(tampon, "titreALaTouche", None), None
		self._titreNote = titre or self._titreNote
		return bool(titre)

	def _noterLeTitre(self, obj, numero):
		tampon = _lire(obj, "treeInterceptor")
		if numero == self._numeroDuFocus and tampon and not self._reprendreLeTitre(tampon):
			self._titreNote = titreDuSalon(obj) or self._titreNote

	def _resterEnNavigation(self, obj, numero, debut):
		"""Focus mis par Discord dans le champ d'un nouveau salon, à l'heure debut : le mode navigation, même si le titre a
		changé après le focus, et le curseur dans le champ, pour qu'Entrée permette d'écrire."""
		tampon = _lire(obj, "treeInterceptor")
		if (
			numero != self._numeroDuFocus or not tampon or titreDuSalon(obj) in (None, self._titreNote)
			or getattr(tampon, "derniereTouche", 0) > debut or getattr(tampon, "disableAutoPassThrough", False)
		):
			return
		if tampon.passThrough:
			tampon.passThrough = False
			browseMode.reportPassThrough(tampon)
		self._curseurDansLeChamp(obj, numero, debut, ESSAIS)

	def _curseurDansLeChamp(self, obj, numero, debut, essais):
		tampon = _lire(obj, "treeInterceptor")
		if numero != self._numeroDuFocus or not tampon or tampon.passThrough or getattr(tampon, "derniereTouche", 0) > debut:
			return
		try:
			info = tampon.makeTextInfo(obj)
		except Exception:
			# NVDA n'a pas encore lu le nouveau salon.
			if essais > 1:
				core.callLater(DELAI_ESSAI, self._curseurDansLeChamp, obj, numero, debut, essais - 1)
			return
		try:
			info.collapse()
			if info.compareEndPoints(tampon.selection, "startToStart") != 0:
				tampon.salonOuvertA = time.monotonic()
				tampon._set_selection(info, reason=controlTypes.OutputReason.FOCUS)
		except Exception:
			log.debugWarning("discordAppAccess : ancien Discord, curseur non mis dans le champ", exc_info=True)

	def _versLeChamp(self, obj, numero, debut, essais):
		"""obj : où Discord a mis le focus ; debut : à quelle heure."""
		try:
			tampon = _lire(obj, "treeInterceptor")
			if numero != self._numeroDuFocus or not tampon or api.getFocusObject() != obj:
				return
			titre = titreDuSalon(obj)
			if titre is None:
				return
			if titre == self._titreNote:
				if ESSAIS - essais + 1 < ESSAIS_DU_TITRE:
					core.callLater(DELAI_ESSAI, self._versLeChamp, obj, numero, debut, essais - 1)
				return
			if getattr(tampon, "derniereTouche", 0) > debut:
				# Le joueur lit ou se déplace déjà : on ne lui prend pas sa place.
				self._titreNote = titre
				return
			champ = champPourEcrire(tampon) if reglage(CLE_ARRIVEE) == ARRIVEE_CHAMP else None
			messagePret = (
				reglage(CLE_ARRIVEE) == ARRIVEE_MESSAGE and ESSAIS - essais + 1 >= ESSAIS_DU_MESSAGE
				and dernierMessage(tampon) is not None)
			if champ is None and not messagePret and essais > 1:
				core.callLater(DELAI_ESSAI, self._versLeChamp, obj, numero, debut, essais - 1)
				return
			self._titreNote = titre
			if champ is not None:
				log.info("discordAppAccess : ancien Discord, changement de salon, focus dans le champ pour écrire")
				tampon.salonOuvertA = time.monotonic()
				champ.setFocus()
			else:
				self._lireLeDernierMessage(tampon)
		except Exception:
			log.debugWarning("discordAppAccess : ancien Discord, focus non mis après un changement de salon", exc_info=True)

	def _lireLeDernierMessage(self, tampon):
		info = dernierMessage(tampon)
		if info is None:
			return
		if tampon.passThrough:
			if getattr(tampon, "disableAutoPassThrough", False):
				return
			tampon.passThrough = False
			browseMode.reportPassThrough(tampon)
		import speech
		log.info("discordAppAccess : ancien Discord, changement de salon, curseur sur le dernier message")
		info.collapse()
		tampon.selection = info
		info.expand(textInfos.UNIT_LINE)
		speech.speakTextInfo(info, unit=textInfos.UNIT_LINE, reason=controlTypes.OutputReason.CARET)

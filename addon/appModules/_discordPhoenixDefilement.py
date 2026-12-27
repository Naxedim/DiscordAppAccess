# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : listes qui se chargent en défilant.

Defilement (classe mêlée au document) : anciens messages en haut de la liste, retour aux messages récents
(bouton de la page, Ctrl+Fin), listes d'amis, de MP et de membres. Phoenix n'a aucun motif de défilement UIA :
la molette est postée à la fenêtre (posterMessages), le pointeur ne bouge pas.
"""

import time

import addonHandler
import api
import braille
import wx
from logHandler import log

from . import _discordPhoenixReperes as reperes
from ._discordCommun import CRANS_PAR_MESSAGE, PIXELS_PAR_CRAN, avertir, messageDeMolette, posterMessages

addonHandler.initTranslation()

# Haut de la liste des messages : Phoenix ne charge les plus anciens qu'en faisant défiler la liste (aucun motif
# de défilement UIA), et seulement une fois arrivé tout en haut (5 crans ne suffisaient pas, journal du 14/12).
# Quand le curseur arrive sur l'un des premiers messages, la molette tourne vers le haut au-dessus de
# la liste (crans de 120, message posté à la fenêtre), au plus une fois par INTERVALLE_DEFILEMENT secondes.
CRANS_DEFILEMENT = 20
# Retour aux messages récents (Ctrl+Fin) : jusqu'en bas des messages chargés à chaque pas. À 20 crans, il fallait 19 s
# après 94 messages (journal du 26/12). Vers le haut, 221 crans d'un coup marchent déjà.
CRANS_VERS_LES_RECENTS = 200
# Arrivé en bas : une dernière vérification après ce temps (millisecondes), Phoenix chargeant en 1,0 à 1,3 s.
DELAI_CONFIRMATION = 1500
INTERVALLE_DEFILEMENT = 1.0
# Monter d'un coup jusqu'au premier message chargé (cransJusquEnHaut) : 5 crans de marge, 600 crans au plus
# (60 000 px), envoyés par messages de CRANS_PAR_MESSAGE.
CRANS_DE_MARGE = 5
CRANS_MAX = 600
# Liste d'amis, de MP, de membres : 10 crans font arriver une nouvelle fenêtre qui chevauche encore l'ancienne
# (vu de l'extérieur le 15/12) ; 5 pour garder une marge.
CRANS_LISTE = 5
# Haut de la liste des messages : après autant de défilements sans aucun changement de la liste, le premier
# message étant visible, plus de molette (Phoenix met un moment à charger : pas moins de 3).
DEFILEMENTS_VAINS = 3
# Garde-fou si Phoenix donne une place fausse au premier message : arrêt après autant de défilements de suite
# sans changement de la liste, visible ou non (20 crans chacun : bien plus que 50 messages).
DEFILEMENTS_SANS_CHANGEMENT_MAX = 12
# Arrêt dès que la molette ne fait plus bouger du tout la liste (premier message au même pixel) autant de fois de
# suite : continuer ne charge rien et fatigue Discord (plantage du 16/12 après 13 défilements en 25 s).
DEFILEMENTS_IMMOBILES = 3
# Retour aux messages récents (bouton de la page, Ctrl+Fin dans la liste des messages) : la molette descend,
# la page est relue après DELAI_RECENTS ms ; arrivé quand le dernier message est visible et n'a pas changé
# depuis le pas précédent. Au plus ESSAIS_RECENTS pas.
DELAI_RECENTS = 600
ESSAIS_RECENTS = 25
# Après un défilement vers le bas fait en lisant (flèches) : vérifier ensuite si l'on est arrivé en bas.
DELAI_VERIF_BAS = 1500


class Defilement:
	"""Fait défiler les listes de Phoenix quand le curseur arrive à leur bord."""

	# Haut de la liste des messages : faire charger les plus anciens.

	def _curseurPose(self, decalage):
		try:
			if self._lectureContinue():
				# La lecture continue place le curseur à chaque ligne : la page changerait sous elle, et la voix sauterait dans
				# les messages chargés (audit 1.4.2). La liste défile au déplacement qui suit.
				return
			if time.monotonic() - getattr(self, "_dernierDefilement", 0) < INTERVALLE_DEFILEMENT:
				return
			if not self._discordRepond():
				# Discord figé : ni lecture de la liste ni molette (relecture du 16/12).
				return
			fiche, sens = reperes.listeEnHaut(self._page, decalage), 1
			if fiche is None and getattr(self, "_remonte", False):
				# Revenir aux messages récents : seulement après être remonté dans ce salon (en bas, rien à charger).
				fiche, sens = reperes.listeEnBas(self._page, decalage), -1
			if fiche is None:
				self._bordDeListe(decalage)
				return
			if sens > 0 and not self._hautUtile():
				return
			self._dernierDefilement = time.monotonic()
			self._messagesAuDefilement = reperes.nombreDeMessages(self._page)
			if sens > 0:
				self._remonte = True
			avant = self._ridDuDernier()
			self._defiler(self._objetDeFiche(fiche), sens)
			if sens < 0:
				wx.CallLater(DELAI_VERIF_BAS, self._verifierEnBas, avant)
		except Exception:
			avertir("discordAppAccess : défilement impossible")

	def _hautUtile(self):
		"""Faut-il encore faire défiler vers le haut ? Journal du 16/12 : la molette est partie 13 fois en 25 s,
		toujours avec 50 messages, puis Discord s'est figé et a planté. La page n'était pas relue entre deux
		défilements (flèches tenues : pas de relecture pendant la frappe), et rien ne se chargeait.
		Donc : la page est d'abord relue si elle ne l'a pas été depuis le dernier défilement ; si la liste n'a
		pas changé après DEFILEMENTS_VAINS défilements de suite AVEC le premier message visible, c'est le début
		du salon : plus de molette tant que la liste ne change pas.
		Premier message pas encore visible : la molette n'est pas encore en haut, où seulement Phoenix charge ;
		la liste ne change pas en chemin (joueur, 16/12 : arrêt après deux défilements, à tort)."""
		if getattr(self, "_derniereLectureComplete", 0) < getattr(self, "_dernierDefilement", 0):
			if self._relire("defilement"):
				# La page a changé (messages chargés) : le curseur n'est peut-être plus en haut, on verra au
				# prochain déplacement.
				braille.handler.handleUpdate(self)
				return False
		signature = getattr(self, "_signatureListe", None)
		inchangee = signature is not None and signature == getattr(self, "_signatureAuDefilement", None)
		haut = self._hautDuPremier()
		if inchangee:
			if self._premierVisible() is not False:
				self._defilementsVains = getattr(self, "_defilementsVains", 0) + 1
				self._sansChangement = getattr(self, "_sansChangement", 0) + 1
			elif haut is not None and haut != getattr(self, "_hautAuDefilement", None):
				# En chemin vers le haut, et la liste défile bien (le premier message se rapproche) : rien de
				# vain. Salon aux longs messages (joueur, 16/12) : premier message à 10 600 pixels au-dessus de
				# la vue, 12 défilements n'y arrivaient pas et la molette s'arrêtait.
				self._sansChangement = self._immobile = 0
			else:
				# La molette ne fait plus bouger la liste, ou on ne peut pas le savoir.
				self._sansChangement = getattr(self, "_sansChangement", 0) + 1
				if haut is not None:
					# Premier message au même pixel : la molette n'a rien fait (journal du 16/12, 16 h 14 : 12
					# défilements à -284 px, Discord figé 4,5 s au milieu ; 16 h 15 : 8 à -13 957 px).
					self._immobile = getattr(self, "_immobile", 0) + 1
		else:
			self._defilementsVains = self._sansChangement = self._immobile = 0
		self._signatureAuDefilement = signature
		self._hautAuDefilement = haut
		if getattr(self, "_immobile", 0) >= DEFILEMENTS_IMMOBILES:
			if self._immobile == DEFILEMENTS_IMMOBILES:
				log.info("discordAppAccess : la liste des messages ne bouge plus après %d défilements, arrêt"
					% DEFILEMENTS_IMMOBILES)
			return False
		if self._sansChangement >= DEFILEMENTS_SANS_CHANGEMENT_MAX:
			if self._sansChangement == DEFILEMENTS_SANS_CHANGEMENT_MAX:
				log.info("discordAppAccess : liste des messages inchangée après %d défilements, arrêt"
					% DEFILEMENTS_SANS_CHANGEMENT_MAX)
			return False
		if self._defilementsVains >= DEFILEMENTS_VAINS:
			if self._defilementsVains == DEFILEMENTS_VAINS:
				log.info("discordAppAccess : liste des messages inchangée après %d défilements, début du salon"
					% DEFILEMENTS_VAINS)
			return False
		return True

	def _premierVisible(self):
		"""Vrai si le haut du premier message chargé est dans la partie visible de la liste, faux sinon, None si
		on ne peut pas le savoir (alors compté comme visible : mieux vaut s'arrêter que défiler sans fin)."""
		liste, premier = reperes.listeDesMessages(self._page), reperes.premierMessage(self._page)
		if liste is None or premier is None or premier.noeud.element is None or liste.noeud.element is None:
			return None
		try:
			lieu = premier.noeud.element.CurrentBoundingRectangle
			vue = liste.noeud.element.CurrentBoundingRectangle
		except Exception:
			return None
		return lieu.bottom > lieu.top and vue.top <= lieu.top < vue.bottom

	def _hautDuPremier(self):
		"""La place (en pixels d'écran) du haut du premier message chargé, None si on ne peut pas la lire : elle
		change à chaque défilement qui fait bouger la liste."""
		premier = reperes.premierMessage(self._page)
		if premier is None or premier.noeud.element is None:
			return None
		try:
			return premier.noeud.element.CurrentBoundingRectangle.top
		except Exception:
			return None

	# Retour aux messages récents.

	def _ridDuDernier(self):
		fiche = reperes.dernierMessage(self._page)
		return fiche.noeud.rid if fiche is not None else None

	def _dernierVisible(self):
		"""Vrai si le dernier message chargé est dans la partie visible de la liste (Phoenix donne aux messages
		hors de la vue une place en dehors de la liste)."""
		liste, dernier = reperes.listeDesMessages(self._page), reperes.dernierMessage(self._page)
		if liste is None or dernier is None or dernier.noeud.element is None or liste.noeud.element is None:
			return False
		try:
			lieu = dernier.noeud.element.CurrentBoundingRectangle
			vue = liste.noeud.element.CurrentBoundingRectangle
		except Exception:
			return False
		return lieu.bottom > lieu.top and vue.top <= lieu.top < vue.bottom

	def _remonteDansDiscord(self, liste):
		"""La liste des messages (noeud) est-elle remontée dans Discord ? Vrai si son dernier message est tout
		entier sous la partie visible (Phoenix donne aux messages hors de la vue une place hors de la liste), faux
		s'il commence dans la vue ou au-dessus (long dernier message), None si on ne peut pas le lire.

		Lu dans Discord plutôt que retenu : après un redémarrage de NVDA, Discord était resté remonté et
		l'extension l'avait oublié (joueur, 16/12 : plus de bouton ni de Ctrl+Fin)."""
		if liste is None or not liste.enfants or liste.element is None or liste.enfants[-1].element is None:
			return None
		try:
			lieu = liste.enfants[-1].element.CurrentBoundingRectangle
			vue = liste.element.CurrentBoundingRectangle
		except Exception:
			return None
		if vue.bottom <= vue.top:
			return None
		return lieu.top >= vue.bottom

	def _enBas(self, ridAvant):
		"""Arrivé aux messages récents : un défilement vers le bas n'a rien ajouté et le dernier se voit."""
		return ridAvant is not None and self._ridDuDernier() == ridAvant and self._dernierVisible()

	def _verifierEnBas(self, ridAvant):
		"""Après un défilement vers le bas fait en lisant : si l'on est arrivé en bas, le bouton s'en va."""
		try:
			if not self.isAlive or not getattr(self, "_remonte", False) or api.getFocusObject() not in self:
				return
			self._relire()
			if self._enBas(ridAvant):
				log.info("discordAppAccess : messages récents atteints en lisant")
				self._remonte = False
				if self._relire():
					braille.handler.handleUpdate(self)
		except Exception:
			log.debugWarning("discordAppAccess : bas de la liste non vérifié", exc_info=True)

	def allerAuxRecents(self):
		"""Fait descendre la liste jusqu'aux messages récents, puis met le curseur sur le dernier et le lit.
		Faux s'il n'y a pas de liste de messages."""
		liste = reperes.listeDesMessages(self._page)
		if liste is None:
			return False
		import ui
		# Translators: said when going back to the most recent messages, while Discord loads them.
		ui.message(_("Recent messages"))
		log.info("discordAppAccess : retour aux messages récents")
		enCours = getattr(self, "_versLesRecents", 0) > 0 and time.monotonic() - getattr(
			self, "_dernierDefilement", 0) < 2 * DELAI_RECENTS / 1000
		self._versLesRecents = ESSAIS_RECENTS
		self._recentsAConfirmer = True
		self._toucheDesRecents = getattr(self, "_derniereToucheVoulue", 0)
		if not enCours:
			# Ctrl+Fin pressé deux fois : une seule chaîne de défilement (deux allaient deux fois plus vite).
			self._pasVersLesRecents(None)
		return True

	def _joueurAilleurs(self):
		"""Vrai si le joueur a fait autre chose depuis Ctrl+Fin : une touche, un autre salon, une autre application, une lecture
		continue (sa touche NVDA n'est pas comptée). La
		molette s'arrête, et le curseur reste où il l'a mis (audit 1.4.2 : il était ramené au dernier message, lu par-dessus
		ce que le joueur faisait). Ctrl+Fin de nouveau reprend."""
		return (
			getattr(self, "_derniereToucheVoulue", 0) != getattr(self, "_toucheDesRecents", 0)
			or api.getFocusObject() not in self or self._salonChange() or self._lectureContinue())

	def _pasVersLesRecents(self, ridAvant):
		# Toute sortie sans nouveau défilement remet _versLesRecents à zéro : sinon Ctrl+Fin croyait la chaîne
		# encore en cours et ne relançait rien (relecture du 16/12).
		try:
			# Discord figé : aucune lecture (NVDA se figerait avec lui), la chaîne s'arrête ; Ctrl+Fin la relance.
			if not self.isAlive or not self._discordRepond():
				self._versLesRecents = 0
				return
			# Pas au premier pas : la liste des éléments (NVDA+F7), d'où l'on active le bouton, a encore le focus.
			if ridAvant is not None and self._joueurAilleurs():
				log.info("discordAppAccess : retour aux messages récents interrompu, le joueur est ailleurs")
				self._versLesRecents = 0
				return
			if ridAvant is not None:
				self._relire()
			if self._enBas(ridAvant) or self._versLesRecents <= 0:
				self._arriveAuxRecents()
				return
			self._versLesRecents -= 1
			liste = reperes.listeDesMessages(self._page)
			if liste is None:
				self._versLesRecents = 0
				return
			avant = self._ridDuDernier()
			self._dernierDefilement = time.monotonic()
			self._defiler(self._objetDeFiche(liste), -1, CRANS_VERS_LES_RECENTS, "retour aux messages récents")
			wx.CallLater(DELAI_RECENTS, self._pasVersLesRecents, avant)
		except Exception:
			self._versLesRecents = 0
			avertir("discordAppAccess : retour aux messages récents impossible")

	def _arriveAuxRecents(self):
		self._remonte = False
		self._relire()
		dernier = reperes.dernierMessage(self._page)
		log.info("discordAppAccess : messages récents%s" % ("" if self._versLesRecents > 0 else ", essais épuisés"))
		# Chaîne finie : un nouveau Ctrl+Fin en relance une.
		self._versLesRecents = 0
		if dernier is None:
			return
		self._allerEtLire(dernier.debut)
		if getattr(self, "_recentsAConfirmer", False):
			self._recentsAConfirmer = False
			wx.CallLater(DELAI_CONFIRMATION, self._confirmerRecents, dernier.noeud.rid, getattr(self, "_derniereTouche", 0))

	def _confirmerRecents(self, rid, touche):
		"""Phoenix charge parfois la suite plus d'une seconde après la molette : le curseur était alors sur un message qui
		n'est plus le dernier. Une seule fois par Ctrl+Fin, et jamais après une touche (le joueur lit déjà)."""
		try:
			if (
				not self.isAlive or getattr(self, "_derniereTouche", 0) != touche or self._joueurAilleurs()
				or not self._discordRepond()
			):
				return
			self._relire()
			dernier = reperes.dernierMessage(self._page)
			if dernier is not None and (dernier.noeud.rid != rid or getattr(self, "_remonte", False)):
				log.info("discordAppAccess : messages récents chargés après l'arrivée, on continue")
				self._versLesRecents = ESSAIS_RECENTS
				self._pasVersLesRecents(None)
		except Exception:
			avertir("discordAppAccess : retour aux messages récents impossible")

	def _surLeBoutonRecents(self, position):
		bouton = reperes.boutonRecents(self._page)
		return bouton is not None and bouton.debut <= position < max(bouton.fin, bouton.debut + 1)

	def _focusLastFocusableObject(self, activatePosition=False):
		"""Entrée sur le bouton « Aller aux messages récents » : NVDA chercherait d'abord un élément de Discord à
		focaliser (le message d'avant) ; le bouton n'est pas dans Discord, on y va directement (audit 1.3.4)."""
		if activatePosition and self._surLeBoutonRecents(self._selection[0]):
			self.allerAuxRecents()
			return
		# Discord figé : NVDA chercherait l'élément et son rôle dans Discord, et attendrait avec lui (audit 1.4.2).
		if not (self._repondOuLeDit() if activatePosition else self._discordRepond()):
			return
		return super()._focusLastFocusableObject(activatePosition=activatePosition)

	def _activatePosition(self, *args, **kwargs):
		"""Entrée sur le bouton « Aller aux messages récents » de la page : il n'est pas dans Discord."""
		# Depuis la liste des éléments (NVDA+F7), la place vient dans info, pas dans le curseur.
		position = getattr(kwargs.get("info"), "_startOffset", self._selection[0])
		if self._surLeBoutonRecents(position):
			self.allerAuxRecents()
			return
		if not self._repondOuLeDit():
			return
		return super()._activatePosition(*args, **kwargs)

	def script_finDePage(self, gesture):
		# Ctrl+Fin : dans la liste des messages, après être remonté, revenir aux messages récents (demande du
		# joueur, 15/12). Déjà en bas : le dernier message aussi (joueur, 26/12 : le curseur partait sur le bouton
		# « Fermer », à la fin de la page). Partout ailleurs, le bas de la page, comme NVDA.
		# Commentaires, pas docstring : NVDA la montrerait dans l'aide de saisie (audit 1.3.4).
		if reperes.dansLaListeDesMessages(self._page, self._selection[0]):
			if getattr(self, "_remonte", False):
				if self.allerAuxRecents():
					return
			else:
				dernier = reperes.dernierMessage(self._page)
				if dernier is not None:
					self._allerEtLire(dernier.debut)
					return
		return self.script_bottomOfDocument(gesture)

	def _bordDeListe(self, decalage):
		"""Liste d'amis, de MP ou de membres : au bord, la faire défiler pour que Phoenix charge la suite. Vers le
		haut seulement si l'extension l'a déjà fait descendre (au départ, la liste est en haut)."""
		fiche, sens = reperes.bordDeListe(self._page, decalage)
		if fiche is None:
			return
		descendues = self.__dict__.setdefault("_listesDescendues", set())
		cle = tuple(fiche.noeud.rid or ())
		if sens > 0 and cle not in descendues:
			return
		if sens < 0:
			descendues.add(cle)
		self._dernierDefilement = time.monotonic()
		self._defiler(self._objetDeFiche(fiche), sens, CRANS_LISTE, "liste")

	def _mesurerChargement(self, page):
		"""Au journal : combien de temps Phoenix a mis à ajouter les anciens messages après le défilement."""
		avant = getattr(self, "_messagesAuDefilement", None)
		if avant is None:
			return
		apres = reperes.nombreDeMessages(page)
		if apres != avant:
			log.info("discordAppAccess : messages chargés, %d -> %d, %.1f s après le défilement"
				% (avant, apres, time.monotonic() - self._dernierDefilement))
			self._messagesAuDefilement = None

	def _defiler(self, liste, sens=1, crans=CRANS_DEFILEMENT, quoi="liste des messages"):
		"""Molette au milieu de la liste : sens 1 vers le haut (anciens messages), -1 vers le bas (récents)."""
		lieu = getattr(liste, "location", None)
		if not lieu or lieu[2] <= 0 or lieu[3] <= 0:
			return
		# Haut du premier message par rapport au haut de la liste (négatif : au-dessus de la vue) : d'un défilement
		# à l'autre, montre si la molette fait bouger la liste (salon aux longs messages, joueur, 16/12).
		haut = self._hautDuPremier() if quoi == "liste des messages" else None
		if haut is not None and sens > 0:
			crans = cransJusquEnHaut(lieu[1] - haut, crans)
		# Molette postée à la fenêtre au milieu de la liste : le pointeur ne bouge pas (voir posterMessages).
		centre = (lieu[0] + lieu[2] // 2, lieu[1] + lieu[3] // 2)
		messages = []
		reste = crans
		while reste > 0:
			# Un message porte au plus CRANS_PAR_MESSAGE crans (le nombre doit tenir sur 16 bits signés).
			messages.append(messageDeMolette(*centre, sens * min(reste, CRANS_PAR_MESSAGE)))
			reste -= CRANS_PAR_MESSAGE
		postes = posterMessages(getattr(liste, "windowHandle", None), messages)
		log.info("discordAppAccess : %s (%d), défilement vers le %s%s, %d crans%s"
			% (quoi, getattr(self, "_messagesAuDefilement", 0) or 0, "haut" if sens > 0 else "bas",
				"" if haut is None else ", premier message à %d px" % (haut - lieu[1]), crans,
				"" if postes == len(messages) else ", message refusé"))


def cransJusquEnHaut(distance, crans=CRANS_DEFILEMENT):
	"""Crans de molette pour monter la liste des messages de distance pixels d'un coup (joueur, 16/12 : 7 appuis de
	flèche haut pour 13 600 px dans un salon aux longs messages). Journal du 16/12 : 100 px par cran, exactement.
	Quelques crans de plus pour être sûr d'arriver tout en haut (Phoenix s'y arrête de lui-même) ; jamais moins
	qu'un défilement ordinaire, jamais plus que CRANS_MAX."""
	if distance <= 0:
		return crans
	return max(crans, min(CRANS_MAX, -(-distance // PIXELS_PAR_CRAN) + CRANS_DE_MARGE))

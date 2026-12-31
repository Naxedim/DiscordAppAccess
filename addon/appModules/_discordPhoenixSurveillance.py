# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : la page suit la fenêtre.

Surveillance (classe mêlée au document) : lecture complète de l'arbre, sonde légère, relecture par zone, relecture après
un changement de salon ou de nom, minuteur. La lecture UIA elle-même est dans _discordPhoenixLecture, les zones de l'arbre
dans _discordPhoenixZones.
"""

import time

import addonHandler
import api
import braille
import controlTypes
import winUser
import wx
from logHandler import log

try:
	from scriptHandler import isScriptWaiting
except ImportError:  # pragma: no cover
	def isScriptWaiting():
		return False

from ._discordCommun import avertir, repond, titreSansCompteur
from ._discordReglages import ARRIVEE_CHAMP, ARRIVEE_DISCORD, ARRIVEE_MESSAGE, CLE_ARRIVEE, reglage
from . import _discordPhoenixPage as pagePhoenix
from . import _discordPhoenixReperes as reperes
from ._discordPhoenixLecture import (
	Bilan, enfantsUIA, noeudDe, noterSiLente, requeteDeCache, requeteDeSonde, ridDe, signatureUIA)
from ._discordPhoenixZones import LISTE, RESTE, TOUS, Zones, copie

addonHandler.initTranslation()

DELAI_RELECTURE = 500
# Focus hors de Discord : réveil espacé (seulement pour vérifier où est le focus) ; au retour, réveil après
# DELAI_RETOUR ms.
DELAI_HORS_DISCORD = 5000
DELAI_RETOUR = 50
# Relecture légère (demande du joueur, 16/12 : « plus fiable et beaucoup plus optimisé ») : Phoenix ne signale
# aucun ajout ni retrait d'élément (écoute UIA de 60 s pendant l'activité : aucun StructureChanged), seulement des
# changements de nom. Toutes les DELAI_RELECTURE ms, une sonde ne lit que les enfants de la fenêtre, de son grand volet et
# de la liste des messages.
# Relecture par zone (idée du joueur, 26/12 : seule compte la zone où l'on est) : un changement ne fait relire que la zone
# où il a lieu, tout de suite si le curseur y est, sinon avant la prochaine touche ou au prochain réveil. Le reste change
# parfois sans que rien ne le dise : la zone du curseur est relue au bout de AGE_ZONE_DU_CURSEUR s avant une touche, les
# autres au bout de AGE_ZONE s, les plus vieilles d'abord, BUDGET_DES_ZONES s de lecture par réveil. Tout l'arbre n'est
# relu qu'au changement de salon, quand la fenêtre change de forme (menu, fenêtre interne, volet), en cas de doute, et au
# bout de AGE_MAX_COMPLET s. Avant : 50 relectures complètes par minute en changeant souvent de salon, dont plus de la
# moitié pour un nom changé n'importe où.
AGE_ZONE_DU_CURSEUR = 1.0
AGE_ZONE = 10.0
AGE_ZONE_PERIMEE = 25.0
# Messages tous relus en détail au bout de ce temps (secondes) : une réaction que Phoenix n'a pas signalée n'était vue
# qu'à la lecture complète, une minute après (relecture du 27/12). Une trentaine de millisecondes pour 60 messages.
AGE_LISTE_EN_DETAIL = 25.0
# Salon qui vient de s'ouvrir, sans aucun message (pas encore arrivés, ou vide) : la sonde n'a pas de liste à suivre ; la
# conversation est relue au bout de AGE_SANS_LISTE secondes, pendant DUREE_SANS_LISTE secondes au plus. Ensuite, comme les
# autres zones. Relecture du 27/12 : Paramètres, Amis, recherche, sans messages eux non plus, étaient relus sans fin.
AGE_SANS_LISTE = 2.0
DUREE_SANS_LISTE = 15.0
BUDGET_DES_ZONES = 0.015
AGE_MAX_COMPLET = 60.0
AGE_MAX_COMPLET_AVANT_TOUCHE = 30.0
DELAI_APRES_NOM = 150
# Pas de relecture juste après une touche : NVDA reste vif.
CALME_APRES_TOUCHE = 0.25
# Avant une touche, une page lue il y a plus longtemps est relue d'abord (nouveaux messages même en naviguant
# sans pause) : ~30 ms de lecture UIA + ~3 ms de page.
AGE_MAX_AVANT_TOUCHE = 0.3
# Relecture après un changement de salon (millisecondes) : Phoenix remplit les messages après le titre. Une seule
# (il y en avait deux, à 300 et 900 ms), annulée si l'on change encore de salon avant : en passant vite d'un salon
# à l'autre, les relectures complètes ne s'empilent plus (Phoenix a déjà planté sous des lectures UIA rapprochées
# juste après un changement d'onglet, 15/12). La sonde voit ensuite ce qui arrive plus tard.
DELAI_APRES_CHANGEMENT = 1000
# Secondes : le temps laissé à un serveur pour s'ouvrir quand il l'est pour une ancre (arriveeSansFocus).
DUREE_ANCRE_DEMANDEE = 10
# Page du nouveau salon lue il y a moins de ce temps (secondes), pour une autre raison : pas relue tout de suite.
AGE_DEJA_LU = 0.5
# Discord figé (il ne traite plus ses messages) : rien n'est lu, nouvel essai après ce délai (millisecondes).
DELAI_DISCORD_FIGE = 2000
# Sonde en échec : relecture complète les ECHECS_SONDE_MAX premières fois, puis seulement le filet.
ECHECS_SONDE_MAX = 3
# Lecture complète en échec autant de fois de suite : la suivante après 1 s, puis 2, 5, et toutes les 10 s ; pas au prochain
# réveil. 10 s tout de suite faisaient attendre pour rien quand Discord allait mieux aussitôt (relecture du 27/12).
DELAIS_APRES_ECHECS = (1.0, 2.0, 5.0, 10.0)


# Champ pour écrire pas encore là une seconde après le changement de salon : encore tant d'essais, un par seconde.
ESSAIS_ZONE = 3


ROLES_DE_CHAMP = {controlTypes.Role.EDITABLETEXT, controlTypes.Role.COMBOBOX}


def _etats(page):
	"""Les états de chaque champ de la page, dans l'ordre : pour voir un changement d'état sans changement de texte."""
	return [frozenset(fiche.champ.get("states", ())) for fiche in page.fiches if fiche.champ is not None]


class Surveillance:
	"""Garde la page (self._page) à jour avec la fenêtre de Phoenix, sans perdre la place du curseur."""

	# Lecture de l'arbre.

	def _ancre(self, decalage=None):
		"""Les éléments sous ce décalage (le curseur par défaut), du plus intérieur au plus extérieur, chacun avec
		la place dans cet élément, pour le retrouver après relecture."""
		if decalage is None:
			decalage = self._selection[0]
		fiches = self._page.fichesContenant(max(decalage - 1, 0) if decalage == len(self._page.texte) else decalage)
		return [(fiche.noeud.rid, decalage - fiche.debut) for fiche in fiches if fiche.noeud.rid is not None]

	def _retrouver(self, page, ancre, ancien, fin=False):
		"""Le décalage d'une ancre dans la nouvelle page (fin : la fin d'une sélection peut être au bout de
		l'élément).

		Élément disparu (message supprimé, bouton d'une barre d'actions) : la même place dans le plus proche de ceux qui
		le contenaient, au début de la ligne. Avant (26/12), le décalage brut : un texte qui s'allonge plus haut
		(durée d'un appel) envoyait le curseur ailleurs. Les deux cas sont comptés au bilan du journal."""
		longueur = len(page.texte)
		for rang, (rid, place) in enumerate(ancre or ()):
			fiche = page.parRid.get(rid)
			if fiche is None:
				continue
			borne = fiche.fin if fin else max(fiche.fin - 1, fiche.debut)
			decalage = max(min(fiche.debut + place, borne), 0)
			if rang == 0 or fin:
				return decalage
			self._compter("parent", 0)
			return page.ligneDe(decalage)[0]
		if not fin:
			self._compter("perdu", 0)
		return max(min(ancien, longueur if fin else longueur - 1), 0)

	# _titre : le salon dont l'ouverture a été suivie (focus dans le champ). _titreLu : celui de la dernière lecture complète.
	# Un seul des deux jusqu'à la 1.4.2 : une lecture faite pour une autre raison juste après le changement (focus absent
	# de la page) prenait le nouveau titre, le changement n'était plus vu et le focus n'allait pas dans le champ.
	_titre = None
	_titreLu = None
	# Le dernier salon dont la lecture a été essayée à l'ouverture.
	_titreEssaye = None

	def _titreDeFenetre(self):
		try:
			return titreSansCompteur(winUser.getWindowText(self.rootNVDAObject.windowHandle))
		except Exception:
			return None

	def _salonChange(self):
		"""Le titre de la fenêtre suit le salon (« #salon | serveur - Discord », « @pseudo - Discord ») : le lire
		ne coûte presque rien, on le compare à chaque touche."""
		titre = self._titreDeFenetre()
		return titre is not None and titre != self._titre

	def _relireApresChangement(self):
		"""Changement de salon : relire tout de suite (la touche lit déjà le nouveau salon), puis une fois un peu
		après, Phoenix remplissant les messages après le titre."""
		titre = self._titreDeFenetre()
		if self._lectureEnEchec() and titre == self._titreEssaye:
			# Le changement sera vu de nouveau au réveil qui suit le délai. Un autre salon est toujours essayé une fois.
			return
		self._titreEssaye = titre
		self._remonte = False
		debut = time.monotonic()
		dejaLu = self._titreLu is not None and self._titreLu == self._titreDeFenetre()
		if not (dejaLu and debut - getattr(self, "_derniereLectureComplete", 0) < AGE_DEJA_LU) and self._relire():
			braille.handler.handleUpdate(self)
		# Discord figé : rien n'a été lu, le changement sera vu de nouveau.
		self._titre = self._titreLu
		# Mesure (joueur, 16/12 : latence au changement de certains serveurs) : à comparer avec les blocages de
		# Discord (comparer_blocages.py). Aucun nom : seulement des durées et un nombre.
		log.info("discordAppAccess : changement de salon vu %d ms après la dernière touche, page relue en %d ms, "
			"%d messages" % ((debut - getattr(self, "_derniereTouche", debut)) * 1000, (time.monotonic() - debut) * 1000,
			reperes.nombreDeMessages(self._page) if getattr(self, "_page", None) is not None else 0))
		self._debutChangement = self._salonOuvertA = debut
		# Demande du joueur (16/12) : au changement de serveur ou de salon, le focus va dans la zone pour écrire,
		# comme Discord dans un navigateur. Sinon (zone pas encore là), à la relecture différée.
		# Autre choix possible (joueur, 31/12). Le dernier message : à la relecture différée seulement, Phoenix montre d'abord
		# les messages qu'il a gardés, puis ajoute les autres.
		arrivee = ARRIVEE_DISCORD if self._arriveePourUneAncre() else reglage(CLE_ARRIVEE)
		self._focusAEcrire = arrivee == ARRIVEE_MESSAGE or (arrivee == ARRIVEE_CHAMP and not self._focusDansLaZone())
		self._essaisZone = ESSAIS_ZONE
		self._programmerApresChangement()

	def arriveeSansFocus(self):
		"""Le prochain salon s'ouvre avec son serveur, pour mettre le focus sur une ancre (_discordPhoenixAncres) : ni le champ
		pour écrire ni le dernier message ne doivent le prendre."""
		self._ancreDemandeeA = time.monotonic()

	def _arriveePourUneAncre(self):
		"""Une touche depuis (Entrée sur l'ancre atteinte) : c'est le joueur qui ouvre, son réglage compte de nouveau."""
		demande = getattr(self, "_ancreDemandeeA", None)
		return demande is not None and time.monotonic() - demande < DUREE_ANCRE_DEMANDEE and (
			demande > getattr(self, "_derniereToucheVoulue", 0))

	def _programmerApresChangement(self):
		precedent = getattr(self, "_minuteurChangement", None)
		if precedent is not None:
			try:
				precedent.Stop()
			except Exception:
				pass
		try:
			self._minuteurChangement = wx.CallLater(DELAI_APRES_CHANGEMENT, self._relireSiVivant)
		except Exception:
			self._minuteurChangement = None

	def _discordRepond(self):
		"""Faux si Discord est figé : aucun appel UIA alors, NVDA attendrait avec lui (muet, clavier compris).
		Le début et la fin de chaque blocage sont écrits au journal (comparer_blocages.py peut les lire)."""
		try:
			fenetre = self.rootNVDAObject.windowHandle
		except Exception:
			fenetre = None
		ok = repond(fenetre)
		maintenant = time.monotonic()
		debut = getattr(self, "_figeDepuis", None)
		if not ok and debut is None:
			self._figeDepuis = maintenant
			log.info("discordAppAccess : Discord ne répond pas, page non relue")
		elif ok and debut is not None:
			self._figeDepuis = None
			log.info("discordAppAccess : Discord répond de nouveau, après %.1f s" % (maintenant - debut))
		return ok

	def _focusDansLaZone(self):
		"""Met le focus dans la zone pour écrire de la page ; vrai si c'est fait."""
		page = getattr(self, "_page", None)
		fiche = reperes.zoneDEcriture(page) if page is not None else None
		if fiche is None:
			log.info("discordAppAccess : changement de salon, pas de zone pour écrire (%s)" % (
				"salon où l'on n'écrit pas" if self._salonSansZone() else "pas encore là"))
			return False
		if not self._discordRepond():
			return False
		try:
			from ._discordPhoenixActions import annoncerLeFocus
			import core
			fiche.noeud.element.SetFocus()
			self._selection = (fiche.debut, fiche.debut)
			# Phoenix ne signale pas toujours le focus posé par l'extension.
			core.callLater(200, annoncerLeFocus, fiche.noeud.element, self.rootNVDAObject.windowHandle)
			log.info("discordAppAccess : changement de salon, focus dans la zone pour écrire")
			return True
		except Exception:
			avertir("discordAppAccess : focus non mis dans la zone pour écrire")
			return False

	def _salonSansZone(self):
		"""Vrai si Discord montre un avis (« Suis pour que... », pas la permission) à la place de la zone pour écrire."""
		page = getattr(self, "_page", None)
		return page is not None and reperes.avisSansZone(page)

	def _relireSiVivant(self):
		self._minuteurChangement = None
		# Une seule relecture, qui sert aussi à trouver la zone pour écrire (deux de suite jusqu'au 26/12).
		aEcrire, self._focusAEcrire = getattr(self, "_focusAEcrire", False), False
		try:
			if aEcrire and self.isAlive and api.getFocusObject() in self and not self._discordRepond():
				# Discord se fige souvent en ouvrant un gros salon : le focus attend qu'il réponde (relecture du 27/12 : il
				# n'allait alors jamais dans le champ).
				self._focusAEcrire = True
				self._programmerApresChangement()
				return
			if self.isAlive and api.getFocusObject() in self and self._salonChange() and self._discordRepond():
				# Encore un autre salon, que le minuteur n'a pas encore vu : c'est lui qui compte.
				self._relireApresChangement()
				return
			if self.isAlive and (aEcrire or not self._lectureContinue()) and self._discordRepond():
				if self._relire("salon"):
					braille.handler.handleUpdate(self)
				if aEcrire and self._peutPrendreLeFocus() and not self._arriver():
					if self._zoneAAttendre():
						self._essaisZone -= 1
						self._focusAEcrire = True
						self._programmerApresChangement()
					else:
						self._lireLeDernierMessage()
			debut = getattr(self, "_debutChangement", None)
			if debut is not None:
				self._debutChangement = None
				log.info("discordAppAccess : changement de salon, %d messages %.1f s après" % (
					reperes.nombreDeMessages(self._page), time.monotonic() - debut))
		except Exception:
			avertir("discordAppAccess : relecture impossible")

	def _arriver(self):
		"""Va à l'endroit choisi pour l'arrivée dans un salon ; faux s'il n'est pas encore là."""
		if reglage(CLE_ARRIVEE) != ARRIVEE_MESSAGE:
			return self._focusDansLaZone()
		if reperes.dernierMessage(self._page) is None:
			return False
		self._lireLeDernierMessage()
		return True

	def _peutPrendreLeFocus(self):
		"""Une seconde ou plus après l'ouverture du salon : le focus (ou le curseur) ne bouge plus si le joueur est parti dans
		une autre application, s'il a appuyé sur une touche ou s'il écoute une lecture continue : il lit déjà, et le focus
		mis dans le champ lui prenait sa place, ou ramenait Discord devant (audit 1.4.2)."""
		if api.getFocusObject() in self and not self._toucheDepuisLOuverture() and not self._lectureContinue():
			return True
		log.info("discordAppAccess : changement de salon, le joueur est déjà ailleurs, focus laissé où il est")
		return False

	def _zoneAAttendre(self):
		"""Vrai s'il faut réessayer (joueur, 26/12 : le champ arrivait parfois après les deux essais). Pas dans un salon où
		l'on n'écrit pas."""
		return getattr(self, "_essaisZone", 0) > 0 and not self._salonSansZone()

	def _toucheDepuisLOuverture(self):
		return getattr(self, "_derniereToucheVoulue", 0) > getattr(self, "_salonOuvertA", 0)

	def _lireLeDernierMessage(self):
		"""Dernier message choisi pour l'arrivée, ou salon où l'on n'écrit pas (demande du joueur, 26/12) : à défaut de champ, le curseur va sur le dernier message,
		lu comme après Ctrl+Fin ; les flèches lisent autour. Rien si le joueur est ailleurs que dans Discord, si une
		lecture continue est en cours ou s'il a choisi lui-même le mode formulaire."""
		dernier = reperes.dernierMessage(self._page)
		if dernier is None or api.getFocusObject() not in self or self._lectureContinue():
			return
		if self.passThrough:
			if self.disableAutoPassThrough:
				return
			import browseMode
			self.passThrough = False
			browseMode.reportPassThrough(self)
		log.info("discordAppAccess : changement de salon, curseur sur le dernier message")
		self._allerEtLire(dernier.debut)

	def _relire(self, raison="autre"):
		# Discord figé : aucune lecture, NVDA attendrait avec lui (audit 1.3.4 : plusieurs appelants ne le
		# vérifiaient pas). La page déjà lue reste.
		if not self._discordRepond():
			return False
		debutLecture = time.monotonic()
		self._nomChange = False
		try:
			change = self._relireSansMesure()
			self._echecsLecture = 0
			return change
		except Exception:
			self._echecsLecture += 1
			raise
		finally:
			self._derniereLecture = self._derniereLectureComplete = time.monotonic()
			duree = self._derniereLecture - debutLecture
			self._compter("complete", duree, raison)
			if duree > 0.15:
				log.debug("discordAppAccess : relecture lente, %d ms" % (duree * 1000))

	_echecsLecture = 0

	def _lectureEnEchec(self):
		"""Vrai tant qu'il vaut mieux ne rien demander à Discord : la lecture complète vient d'échouer plusieurs fois de suite.
		Audit 1.4.2 : elle était retentée toutes les 500 ms, sans fin, sur un Discord déjà en difficulté."""
		rang = self._echecsLecture - ECHECS_SONDE_MAX
		return rang >= 0 and time.monotonic() - getattr(self, "_derniereLectureComplete", 0) < DELAIS_APRES_ECHECS[
			min(rang, len(DELAIS_APRES_ECHECS) - 1)]

	# Relecture légère : sonde, puis relecture complète seulement si besoin.

	def _relireSiBesoin(self, ageMax=AGE_MAX_COMPLET):
		"""Relit ce qui a pu changer : les zones marquées ou vieilles, ou tout si la lecture complète est trop vieille ou si
		la fenêtre a changé de forme. Vrai si la page a changé."""
		if self._lectureEnEchec() or not self._discordRepond():
			return False
		if time.monotonic() - getattr(self, "_derniereLectureComplete", 0) > ageMax:
			return self._relire("filet")
		if self._toutSale or getattr(self, "_nomChange", False) and self._zones is None:
			return self._relire("nom")
		if self._sondeVoitUnChangement() and (self._toutSale or self._zones is None):
			return self._relire("sonde")
		return self._relireZones(avantTouche=ageMax == AGE_MAX_COMPLET_AVANT_TOUCHE)

	# Relecture par zone.

	_zones = None
	_toutSale = False
	# Vrai pendant une relecture par zone : un appel UIA peut laisser passer un minuteur, qui toucherait à l'arbre.
	_zonesEnCours = False

	def _zoneDuCurseur(self):
		"""(zone, place) sous le curseur : place est l'identifiant du message, dans la liste des messages."""
		for rid, _place in self._ancre():
			zone, place = self._zones.zoneDe(rid)
			if zone is not None:
				return zone, place
		return None, None

	_champChange = False

	def champChange(self):
		"""Phoenix signale le texte d'un champ à chaque lettre : seulement noté ici, rien n'est lu (joueur, 15/12 : latence en
		écrivant). La zone du champ est relue une fois revenu au mode navigation. Audit 1.4.2 : après l'envoi, les flèches
		relisaient l'ancien brouillon pendant 10 à 25 s."""
		self._champChange = True

	def _zonesDesChamps(self):
		"""(zone, place) de chaque champ où l'on écrit : celui de la conversation, celui de « Modifier le message »."""
		places = [self._zones.zoneDe(fiche.noeud.rid) for fiche in self._page.fiches
			if fiche.noeud.role in ROLES_DE_CHAMP and fiche.noeud.rid is not None]
		return [(zone, place) for zone, place in places if zone is not None]

	def _relireZones(self, avantTouche=False, seulementMarquees=False):
		"""Relit les zones marquées, puis celles qui sont trop vieilles. Vrai si la page a changé."""
		zones = self._zones
		if zones is None or self._zonesEnCours:
			return False
		debut = time.monotonic()
		self._nomChange = False
		ici, message = self._zoneDuCurseur()
		if not seulementMarquees:
			if debut - min((zone.lueA for zone in zones.zones), default=debut) > AGE_ZONE_PERIMEE:
				# Retour dans Discord après un moment : une lecture complète vaut mieux que quinze petites.
				return self._relire("retour")
			if ici is not None:
				if message not in (None, RESTE, LISTE):
					# Une réaction ajoutée n'est pas dans le nom du message : celui du curseur est toujours relu.
					ici.marques.add(message)
				if avantTouche and not ici.chemin and debut - ici.lueA > AGE_ZONE_DU_CURSEUR:
					ici.marques.add(RESTE)
			if zones.liste is None and debut - getattr(self, "_salonOuvertA", 0) < DUREE_SANS_LISTE:
				for zone in zones.zones:
					if zone.noeud.roleWeb == "main" and debut - zone.lueA > AGE_SANS_LISTE:
						zone.marques.add(RESTE)
		if self._champChange and not getattr(self, "passThrough", False):
			self._champChange = False
			for zone, place in self._zonesDesChamps():
				zone.marques.add(place if zone.chemin else RESTE)
		faites, change = 0, False
		self._zonesEnCours = True
		try:
			# La zone du curseur d'abord. Trop vieille, elle est relue en entier même si le message du curseur est déjà
			# marqué : il l'est à chaque passage, et les autres messages n'étaient relus qu'au bout de 25 s (audit 1.4.2).
			for zone in sorted(zones.zones, key=lambda zone: (zone is not ici, not zone.marques, zone.lueA)):
				if (
					not seulementMarquees and not avantTouche and debut - zone.lueA >= AGE_ZONE
					and time.monotonic() - debut <= BUDGET_DES_ZONES
				):
					zone.marques.update((RESTE, LISTE))
					if zone.chemin and debut - zone.listeLueA > AGE_LISTE_EN_DETAIL:
						zone.marques.add(TOUS)
				if not zone.marques:
					continue
				change = zones.relire(zone, self._lireElement, self._enfantsDe) or change
				faites += 1
		except Exception:
			# Élément parti pendant la lecture, autre forme : la lecture complète s'en charge.
			log.debugWarning("discordAppAccess : zone non relue, page relue en entier", exc_info=True)
			# Si elle ne se fait pas non plus (Discord figé, erreur) : à refaire, les marques sont déjà parties.
			self._toutSale = True
			return self._relire("zone")
		finally:
			self._zonesEnCours = False
		if not faites:
			return False
		if change:
			zones.chercherLaListe()
		self._derniereLecture = time.monotonic()
		self._compter("zone", self._derniereLecture - debut)
		noterSiLente("zone", self._derniereLecture - debut)
		return self._refairePage() if change else False

	def _lireElement(self, element):
		if self._requete is None:
			self._requete = requeteDeCache()
		return noeudDe(element.BuildUpdatedCache(self._requete))

	def _enfantsDe(self, element):
		if getattr(self, "_requeteSonde", None) is None:
			self._requeteSonde = requeteDeSonde()
		return enfantsUIA(element.BuildUpdatedCache(self._requeteSonde))

	def _marquer(self, obj):
		"""Marque ce que cet élément, dont le nom a changé, fait relire. Vrai s'il faut le relire bientôt."""
		zones = self._zones
		if obj is None or zones is None:
			self._toutSale = True
			return True
		rid = ridDe(obj)
		if rid is not None and rid == zones.racine.rid:
			# Le titre de la fenêtre : _salonChange le compare déjà.
			return False
		zone, place = zones.zoneDe(rid)
		ici, _message = self._zoneDuCurseur()
		if zone is None:
			if getattr(obj, "role", None) in pagePhoenix.ROLES_IGNORES or self._estUneInfobulle(obj):
				return False
			# Élément apparu depuis la dernière lecture, on ne sait pas où : la zone du curseur, et les messages.
			zone, place = ici, LISTE
			messages = zones.zoneDesMessages()
			if messages is not None:
				messages.marques.add(LISTE)
			if zone is None:
				return False
		if not zone.chemin:
			zone.marques.add(RESTE)
		else:
			zone.marques.add(place)
		return zone is ici

	@staticmethod
	def _estUneInfobulle(obj):
		try:
			return obj.UIAElement.cachedClassName in pagePhoenix.CLASSES_IGNOREES
		except Exception:
			return False

	def _sondeVoitUnChangement(self):
		"""Les enfants de la fenêtre (fenêtres internes, menus), de son grand volet et de la liste des messages, comparés à
		la dernière lecture. En cas de doute (liste disparue, erreur UIA) : vrai, et _toutSale dit de tout relire ; pour la
		liste des messages seule, elle est marquée."""
		debut = time.monotonic()
		try:
			if getattr(self, "_requeteSonde", None) is None:
				self._requeteSonde = requeteDeSonde()
			racine = self.rootNVDAObject.UIAElement.BuildUpdatedCache(self._requeteSonde)
			if signatureUIA(racine) != getattr(self, "_signatureRacine", None):
				self._toutSale = True
				return True
			zones = self._zones
			if zones is not None and zones.volet is not None and zones.volet.element is not None:
				if [rid for rid, _nom, _element in self._enfantsDe(zones.volet.element)] != zones.ridsDuVolet():
					self._toutSale = True
					return True
			liste = getattr(self, "_liste", None)
			if liste is None:
				self._echecsSonde = 0
				return False
			change = signatureUIA(liste.BuildUpdatedCache(self._requeteSonde)) != getattr(self, "_signatureListe", None)
			self._echecsSonde = 0
			if change and zones is not None and zones.zoneDesMessages() is not None:
				zones.zoneDesMessages().marques.add(LISTE)
			return change
		except Exception:
			# Audit 1.3.4 : une sonde qui échoue à chaque tic faisait une relecture complète toutes les 500 ms.
			# Après ECHECS_SONDE_MAX échecs de suite, on s'en remet au filet (AGE_MAX_COMPLET).
			self._echecsSonde = getattr(self, "_echecsSonde", 0) + 1
			log.debugWarning("discordAppAccess : sonde impossible (%d de suite)" % self._echecsSonde, exc_info=True)
			self._toutSale = self._echecsSonde <= ECHECS_SONDE_MAX
			return self._toutSale
		finally:
			self._derniereLecture = time.monotonic()
			self._compter("sonde", self._derniereLecture - debut)
			noterSiLente("sonde", self._derniereLecture - debut)

	def changementSignale(self, obj=None):
		"""Phoenix signale que le nom de cet élément a changé (message modifié, réaction, non lus). Dans la zone du curseur :
		relue bientôt, une fois pour une rafale. Ailleurs : seulement marquée, relue avant la prochaine touche ou au
		prochain réveil."""
		if not self._marquer(obj):
			return
		self._nomChange = True
		if getattr(self, "_minuteurNom", None) is not None:
			return
		try:
			self._minuteurNom = wx.CallLater(DELAI_APRES_NOM, self._apresNom)
		except Exception:
			self._minuteurNom = None

	def _apresNom(self):
		self._minuteurNom = None
		try:
			if not (self.isAlive and getattr(self, "_nomChange", False)):
				return
			calme = time.monotonic() - getattr(self, "_derniereTouche", 0) > CALME_APRES_TOUCHE
			if (
				api.getFocusObject() in self and calme and not isScriptWaiting() and not self._lectureContinue()
				and not self._lectureEnEchec() and self._discordRepond()
			):
				if self._relire("nom") if self._toutSale else self._relireZones(seulementMarquees=True):
					braille.handler.handleUpdate(self)
			# Sinon le drapeau reste : la prochaine vérification (minuteur ou touche) relira.
		except Exception:
			avertir("discordAppAccess : relecture après un changement de nom impossible")

	def _compter(self, quoi, duree, raison=None):
		if getattr(self, "_lectures", None) is None:
			self._lectures = Bilan()
		self._lectures.compter(quoi, duree, raison)

	def _relireSansMesure(self):
		titre = self._titreDeFenetre()
		if self._requete is None:
			self._requete = requeteDeCache()
		# Durée de chaque étape au bilan : Phoenix (UIA), conversion en noeuds (appels COM), page (pur Python).
		t0 = time.monotonic()
		try:
			element = self.rootNVDAObject.UIAElement.BuildUpdatedCache(self._requete)
		finally:
			# Aussi quand Discord répond par une erreur après une longue attente.
			t1 = time.monotonic()
			noterSiLente("complète", t1 - t0)
		zones = Zones(noeudDe(element))
		self._compter("uia", t1 - t0)
		self._compter("noeuds", time.monotonic() - t1)
		self._zones, self._toutSale, self._titreLu, self._champChange = zones, False, titre, False
		return self._refairePage()

	def _refairePage(self):
		"""La page, d'après l'arbre brut tel qu'il est maintenant. Vrai si son texte a changé."""
		t3 = time.monotonic()
		debut, fin = self._selection
		ancre = self._ancre(debut)
		ancreFin = self._ancre(fin) if fin != debut else None
		# Une copie : la page touche à l'arbre (boutons fusionnés, bouton ajouté), les zones le gardent tel que Phoenix le
		# donne. La sonde compare des signatures prises avant.
		self._racine = copie(self._zones.racine)
		self._signatureRacine = reperes.signature(self._racine)
		liste = reperes.noeudListeDesMessages(self._racine)
		self._liste = liste.element if liste is not None else None
		self._signatureListe = reperes.signature(liste) if liste is not None else None
		# Remontée ou non : lu dans Discord à chaque relecture (Defilement._remonteDansDiscord), pas seulement
		# retenu quand l'extension fait défiler (perdu au redémarrage de NVDA, joueur, 16/12).
		lue = self._remonteDansDiscord(liste) if hasattr(self, "_remonteDansDiscord") else None
		if lue is not None:
			self._remonte = lue
		if getattr(self, "_remonte", False):
			# Translators: button added after the messages, when the user has scrolled up; it goes back to the
			# most recent messages (the new Discord app has no such button).
			reperes.ajouterBoutonRecents(self._racine, _("Go to recent messages"))
		page = pagePhoenix.construirePage(self._racine)
		self._compter("page", time.monotonic() - t3)
		self._noterLesMessages()
		change = page.texte != self._page.texte
		if change:
			self._mesurerChargement(page)
		etatsChanges = not change and _etats(page) != _etats(self._page)
		self._page = page
		self._objets = {}
		if not change:
			# Même texte : la sélection (maj+flèches, comme dans une page web) reste telle quelle.
			if etatsChanges:
				# Seul un état a changé (micro coupé, section repliée) : l'afficheur braille le montre tout de
				# suite (audit 1.3.4). Rendu faux quand même : pour les appelants, la page n'a pas bougé.
				try:
					braille.handler.handleUpdate(self)
				except Exception:
					log.debugWarning("discordAppAccess : braille non mis à jour", exc_info=True)
			return False
		nouveauDebut = self._retrouver(page, ancre, debut)
		if fin == debut:
			self._selection = (nouveauDebut, nouveauDebut)
		else:
			nouvelleFin = self._retrouver(page, ancreFin, fin, fin=True)
			self._selection = (nouveauDebut, max(nouvelleFin, nouveauDebut))
		return change

	def _noterLesMessages(self):
		"""La liste des messages vient d'être relue (voir _discordPhoenixConversation)."""

	def _direLaConversation(self):
		"""Réveil dans Discord, le clavier calme, la page à jour (voir _discordPhoenixConversation)."""

	def _programmer(self):
		"""Prochain réveil : toutes les DELAI_RELECTURE ms dans Discord, DELAI_HORS_DISCORD ms ailleurs (rien n'y
		est lu ; demande du joueur, 16/12). Le retour dans Discord réveille tout de suite (reveiller)."""
		try:
			dedans = api.getFocusObject() in self
		except Exception:
			dedans = True
		self._horsDiscord = not dedans
		if not dedans:
			delai = DELAI_HORS_DISCORD
		elif getattr(self, "_figeDepuis", None) is not None:
			delai = DELAI_DISCORD_FIGE
		else:
			delai = DELAI_RELECTURE
		try:
			self._minuteur = wx.CallLater(delai, self._tic)
		except Exception:
			log.debugWarning("discordAppAccess : minuteur impossible", exc_info=True)

	def reveiller(self):
		"""Le focus revient dans Discord : réveil sans attendre la fin du long délai d'hors Discord."""
		if not getattr(self, "_horsDiscord", False) or self._minuteur is None:
			return
		self._horsDiscord = False
		try:
			self._minuteur.Stop()
			self._minuteur = wx.CallLater(DELAI_RETOUR, self._tic)
		except Exception:
			log.debugWarning("discordAppAccess : réveil impossible", exc_info=True)

	def _tic(self):
		self._minuteur = None
		if not self.isAlive:
			return
		try:
			focus = api.getFocusObject()
			calme = time.monotonic() - getattr(self, "_derniereTouche", 0) > CALME_APRES_TOUCHE
			if focus in self and not self._discordRepond():
				pass  # Discord figé : rien n'est lu, nouvel essai dans DELAI_DISCORD_FIGE ms.
			elif focus in self and self._salonChange() and not isScriptWaiting():
				# Nouveau salon : sans attendre que les touches se calment (journal du 14/12 : l'ancien salon
				# restait lu plusieurs secondes en naviguant).
				self._relireApresChangement()
			elif focus in self and calme and not isScriptWaiting() and not self._lectureContinue():
				if self._relireSiBesoin():
					braille.handler.handleUpdate(self)
				self._direLaConversation()
			if getattr(self, "_lectures", None) is not None:
				self._lectures.ecrire()
		except Exception:
			avertir("discordAppAccess : relecture impossible")
		self._programmer()

	def _lectureContinue(self):
		try:
			# speech.sayAll (« import sayAll » échouait toujours : la lecture continue n'était jamais vue, audit 1.3.4).
			from speech.sayAll import SayAllHandler
			return SayAllHandler.isRunning()
		except Exception:
			return False

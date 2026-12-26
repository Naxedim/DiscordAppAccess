# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : la page suit la fenêtre.

Surveillance (classe mêlée au document) : lecture complète de l'arbre, sonde légère, relecture après un
changement de salon ou de nom, minuteur. La lecture UIA elle-même est dans _discordPhoenixLecture.
"""

import time

import addonHandler
import api
import braille
import winUser
import wx
from logHandler import log

try:
	from scriptHandler import isScriptWaiting
except ImportError:  # pragma: no cover
	def isScriptWaiting():
		return False

from ._discordCommun import avertir, repond
from . import _discordPhoenixPage as pagePhoenix
from . import _discordPhoenixReperes as reperes
from ._discordPhoenixLecture import Bilan, noeudDe, noterSiLente, requeteDeCache, requeteDeSonde, signatureUIA

addonHandler.initTranslation()

DELAI_RELECTURE = 500
# Focus hors de Discord : réveil espacé (seulement pour vérifier où est le focus) ; au retour, réveil après
# DELAI_RETOUR ms.
DELAI_HORS_DISCORD = 5000
DELAI_RETOUR = 50
# Relecture légère (demande du joueur, 16/12 : « plus fiable et beaucoup plus optimisé ») : Phoenix ne signale
# aucun ajout ni retrait d'élément (écoute UIA de 60 s pendant l'activité : aucun StructureChanged), seulement des
# changements de nom. Toutes les DELAI_RELECTURE ms, une sonde ne lit que les enfants de la fenêtre et de la liste
# des messages ; tout l'arbre n'est relu que si elle voit un changement, après un changement de nom (au bout de
# DELAI_APRES_NOM ms), ou si la lecture complète a plus de AGE_MAX_COMPLET s (AGE_MAX_COMPLET_AVANT_TOUCHE avant
# une touche lue par NVDA) : le reste de la fenêtre (non lus, statuts) change sans que la sonde le voie.
# Journal du 16/12 : une relecture complète coûtait 230 ms et ce filet en faisait 9 sur 10 (environ 30 par
# minute) ; la sonde et les changements de nom voient déjà les messages : filet espacé.
AGE_MAX_COMPLET = 10.0
AGE_MAX_COMPLET_AVANT_TOUCHE = 5.0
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
# Discord figé (il ne traite plus ses messages) : rien n'est lu, nouvel essai après ce délai (millisecondes).
DELAI_DISCORD_FIGE = 2000
# Sonde en échec : relecture complète les ECHECS_SONDE_MAX premières fois, puis seulement le filet.
ECHECS_SONDE_MAX = 3


# Champ pour écrire pas encore là une seconde après le changement de salon : encore tant d'essais, un par seconde.
ESSAIS_ZONE = 3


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

	def _titreDeFenetre(self):
		try:
			return winUser.getWindowText(self.rootNVDAObject.windowHandle)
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
		self._remonte = False
		debut = time.monotonic()
		if self._relire():
			braille.handler.handleUpdate(self)
		# Mesure (joueur, 16/12 : latence au changement de certains serveurs) : à comparer avec les blocages de
		# Discord (comparer_blocages.py). Aucun nom : seulement des durées et un nombre.
		log.info("discordAppAccess : changement de salon vu %d ms après la dernière touche, page relue en %d ms, "
			"%d messages" % ((debut - getattr(self, "_derniereTouche", debut)) * 1000, (time.monotonic() - debut) * 1000,
			reperes.nombreDeMessages(self._page) if getattr(self, "_page", None) is not None else 0))
		self._debutChangement = self._salonOuvertA = debut
		# Demande du joueur (16/12) : au changement de serveur ou de salon, le focus va dans la zone pour écrire,
		# comme Discord dans un navigateur. Sinon (zone pas encore là), à la relecture différée.
		self._focusAEcrire = not self._focusDansLaZone()
		self._essaisZone = ESSAIS_ZONE
		self._programmerApresChangement()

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
			if self.isAlive and (aEcrire or not self._lectureContinue()) and self._discordRepond():
				if self._relire("salon"):
					braille.handler.handleUpdate(self)
				if aEcrire and not self._focusDansLaZone():
					if self._zoneAAttendre():
						self._essaisZone -= 1
						self._focusAEcrire = True
						self._programmerApresChangement()
					elif not self._toucheDepuisLOuverture():
						self._lireLeDernierMessage()
			debut = getattr(self, "_debutChangement", None)
			if debut is not None:
				self._debutChangement = None
				log.info("discordAppAccess : changement de salon, %d messages %.1f s après" % (
					reperes.nombreDeMessages(self._page), time.monotonic() - debut))
		except Exception:
			avertir("discordAppAccess : relecture impossible")

	def _zoneAAttendre(self):
		"""Vrai s'il faut réessayer (joueur, 26/12 : le champ arrivait parfois après les deux essais). Pas dans un salon où
		l'on n'écrit pas, ni après une touche : le joueur lit déjà, le focus ne doit plus lui prendre sa place."""
		return (
			getattr(self, "_essaisZone", 0) > 0 and not self._salonSansZone() and not self._toucheDepuisLOuverture())

	def _toucheDepuisLOuverture(self):
		return getattr(self, "_derniereTouche", 0) > getattr(self, "_salonOuvertA", 0)

	def _lireLeDernierMessage(self):
		"""Salon où l'on n'écrit pas (demande du joueur, 26/12) : à défaut de champ, le curseur va sur le dernier message,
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
			return self._relireSansMesure()
		finally:
			self._derniereLecture = self._derniereLectureComplete = time.monotonic()
			duree = self._derniereLecture - debutLecture
			self._compter("complete", duree, raison)
			if duree > 0.15:
				log.debug("discordAppAccess : relecture lente, %d ms" % (duree * 1000))

	# Relecture légère : sonde, puis relecture complète seulement si besoin.

	def _relireSiBesoin(self, ageMax=AGE_MAX_COMPLET):
		"""Relit tout si un nom a changé, si la lecture complète est trop vieille ou si la sonde voit un
		changement. Vrai si la page a changé."""
		if not self._discordRepond():
			return False
		if getattr(self, "_nomChange", False):
			return self._relire("nom")
		if time.monotonic() - getattr(self, "_derniereLectureComplete", 0) > ageMax:
			return self._relire("filet")
		if self._sondeVoitUnChangement():
			return self._relire("sonde")
		return False

	def _sondeVoitUnChangement(self):
		"""Les enfants de la fenêtre (fenêtres internes, menus) et de la liste des messages, comparés à la
		dernière lecture complète. En cas de doute (liste disparue, erreur UIA) : vrai."""
		debut = time.monotonic()
		try:
			if getattr(self, "_requeteSonde", None) is None:
				self._requeteSonde = requeteDeSonde()
			racine = self.rootNVDAObject.UIAElement.BuildUpdatedCache(self._requeteSonde)
			if signatureUIA(racine) != getattr(self, "_signatureRacine", None):
				return True
			liste = getattr(self, "_liste", None)
			if liste is None:
				self._echecsSonde = 0
				return False
			change = signatureUIA(liste.BuildUpdatedCache(self._requeteSonde)) != getattr(self, "_signatureListe", None)
			self._echecsSonde = 0
			return change
		except Exception:
			# Audit 1.3.4 : une sonde qui échoue à chaque tic faisait une relecture complète toutes les 500 ms.
			# Après ECHECS_SONDE_MAX échecs de suite, on s'en remet au filet (AGE_MAX_COMPLET).
			self._echecsSonde = getattr(self, "_echecsSonde", 0) + 1
			log.debugWarning("discordAppAccess : sonde impossible (%d de suite)" % self._echecsSonde, exc_info=True)
			return self._echecsSonde <= ECHECS_SONDE_MAX
		finally:
			self._derniereLecture = time.monotonic()
			self._compter("sonde", self._derniereLecture - debut)
			noterSiLente("sonde", self._derniereLecture - debut)

	def changementSignale(self):
		"""Phoenix signale qu'un nom a changé (message modifié, réaction, non lus) : relecture complète bientôt,
		une seule pour une rafale de changements."""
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
				and self._discordRepond()
			):
				if self._relire("nom"):
					braille.handler.handleUpdate(self)
			# Sinon le drapeau reste : la prochaine vérification (minuteur ou touche) relira.
		except Exception:
			avertir("discordAppAccess : relecture après un changement de nom impossible")

	def _compter(self, quoi, duree, raison=None):
		if getattr(self, "_lectures", None) is None:
			self._lectures = Bilan()
		self._lectures.compter(quoi, duree, raison)

	def _relireSansMesure(self):
		self._titre = self._titreDeFenetre()
		debut, fin = self._selection
		ancre = self._ancre(debut)
		ancreFin = self._ancre(fin) if fin != debut else None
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
		self._racine = noeudDe(element)
		t2 = time.monotonic()
		self._compter("uia", t1 - t0)
		self._compter("noeuds", t2 - t1)
		# Ce que la sonde comparera, pris avant que la page ne touche à l'arbre (boutons fusionnés, bouton ajouté).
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
		t3 = time.monotonic()
		page = pagePhoenix.construirePage(self._racine)
		self._compter("page", time.monotonic() - t3)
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

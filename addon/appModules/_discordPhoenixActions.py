# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : actions en mode navigation.

Entrée (serveurs, catégories, boutons qui ouvrent un menu, fenêtres qui s'ouvrent), Échap (boîtes de dialogue),
focus déplacé par Phoenix. Actions (classe mêlée au document) et les fonctions sur les objets NVDA qu'elle utilise.
"""

import time

import addonHandler
import api
import browseMode
import controlTypes
import core
from logHandler import log

from . import _discordPhoenixReperes as reperes
from ._discordCommun import auPremierPlan, repond

addonHandler.initTranslation()

Role = controlTypes.Role

# Entrée sur un serveur ou un MP de la liste des serveurs : Phoenix n'y offre que la sélection (pas de clic).
# L'extension donne le focus à l'élément puis lui envoie Entrée (millisecondes), sans mode formulaire :
# pendant DUREE_SANS_FORMULAIRE secondes, les focus qui suivent (zone d'édition du salon ouvert) ne le
# mettent pas non plus.
ROLES_VALIDES_PAR_ENTREE = {Role.TREEVIEWITEM}
DELAI_ENTREE = 100
# Focus encore dans une zone d'écriture au moment d'envoyer Entrée ou Échap : nouvel essai, autant de fois.
ESSAIS_FOCUS = 3
# Entrée qui ouvre une fenêtre : Phoenix la montre en 200 ms environ (essai du 15/12) ; vérifiée 6 fois.
DELAI_FENETRE = 150
ESSAIS_FENETRE = 6
# Focus donné par Phoenix à un serveur jusqu'à ce délai (s) après une touche lue par NVDA : ignoré.
DUREE_FOCUS_PARASITE = 1.5
DUREE_SANS_FORMULAIRE = 1.5
# Un menu de Phoenix et ses options.
ROLES_DE_MENU = {Role.POPUPMENU, Role.MENUITEM, Role.CHECKMENUITEM, Role.RADIOMENUITEM}
# Touche Applications : le menu s'ouvre avant ce délai (s), défilement vers l'élément compris. Après, un menu qui
# s'ouvre vient d'ailleurs.
DELAI_OUVERTURE_DU_MENU = 5.0


def elementAValider(obj, profondeur=4):
	"""L'élément de la liste des serveurs qui contient obj (ou obj lui-même), sinon None."""
	for _ in range(profondeur):
		if obj is None:
			return None
		try:
			if obj.role in ROLES_VALIDES_PAR_ENTREE:
				return obj
			obj = obj.parent
		except Exception:
			return None
	return None


def boutonQuiSOuvre(obj):
	"""Vrai pour un bouton focalisable réduit (il ouvre un menu) : « Ton statut » dans la fenêtre du profil.
	Phoenix n'y accepte pas l'action de NVDA (doAction échoue, journal du 15/12) et le clic de souris que NVDA fait
	à la place ouvre puis referme le menu ; Entrée, en mode formulaire, l'ouvre bien."""
	try:
		etats = obj.states
		return (
			obj.role in (controlTypes.Role.BUTTON, controlTypes.Role.SPLITBUTTON)
			and controlTypes.State.COLLAPSED in etats and controlTypes.State.FOCUSABLE in etats
		)
	except Exception:
		return False


def _fenetresUIA(obj):
	"""Les fenêtres de Phoenix ouvertes au-dessus de la page (éléments Window enfants de la racine)."""
	import UIAHandler
	client = UIAHandler.handler.clientObject
	racine = client.ElementFromHandle(obj.windowHandle)
	trouves = racine.FindAll(
		UIAHandler.TreeScope_Children,
		client.CreatePropertyCondition(UIAHandler.UIA_ControlTypePropertyId, UIAHandler.UIA_WindowControlTypeId),
	)
	return [trouves.GetElement(i) for i in range(trouves.Length if trouves else 0)]


# Réponse d'autreZoneDEcritureFocalisee quand Discord ne dit pas où est son focus.
FOCUS_ILLISIBLE = "illisible"


def autreZoneDEcritureFocalisee(cible):
	"""La zone d'édition de Phoenix qui a le focus si ce n'est pas la cible (objet NVDA de Phoenix) : une touche
	envoyée maintenant y arriverait (Entrée enverrait le brouillon). Sinon None ; FOCUS_ILLISIBLE si on ne peut pas le
	savoir : c'est peut-être une zone d'écriture."""
	try:
		import UIAHandler
		client = UIAHandler.handler.clientObject
		focus = client.GetFocusedElement()
		if not focus or focus.CurrentControlType != UIAHandler.UIA_EditControlTypeId:
			return None
		element = getattr(cible, "UIAElement", None)
		if element is not None and client.CompareElements(focus, element):
			return None
		return focus
	except Exception:
		log.debugWarning("discordAppAccess : focus de Discord illisible", exc_info=True)
		return FOCUS_ILLISIBLE


def fenetresOuvertes(obj):
	"""Le nombre de fenêtres de Phoenix ouvertes, ou None si illisible (Discord figé compris)."""
	if not repond(getattr(obj, "windowHandle", None)):
		return None
	try:
		return len(_fenetresUIA(obj))
	except Exception:
		log.debugWarning("discordAppAccess : fenêtres illisibles", exc_info=True)
		return None


def focusDansLaNouvelleFenetre(obj, avant, essai=0):
	"""Après Entrée en mode navigation : si une fenêtre de Phoenix vient de s'ouvrir (« Détails de la voix »),
	le focus sur son premier élément focalisable. Phoenix le laisse sur le bouton et NVDA ne disait rien (joueur,
	15/12) ; dans l'ancien Discord, le focus entrait dans la fenêtre, annoncée « dialogue »."""
	fenetre = getattr(obj, "windowHandle", None)
	if not auPremierPlan(fenetre) or not repond(fenetre):
		# Le joueur est parti ailleurs (Alt+Tab) : lui donner ce focus ramènerait Discord devant (audit 1.4.2).
		return
	try:
		fenetres = _fenetresUIA(obj)
		if len(fenetres) <= avant:
			if essai < ESSAIS_FENETRE:
				core.callLater(DELAI_FENETRE, focusDansLaNouvelleFenetre, obj, avant, essai + 1)
			return
		import UIAHandler
		client = UIAHandler.handler.clientObject
		premier = fenetres[-1].FindFirst(
			UIAHandler.TreeScope_Descendants,
			client.CreatePropertyCondition(UIAHandler.UIA_IsKeyboardFocusablePropertyId, True),
		)
		if premier:
			# Debug : le nom peut être celui d'une personne ou d'un salon (audit 1.3.4).
			log.debug("discordAppAccess : fenêtre ouverte, focus sur %r" % premier.CurrentName)
			premier.SetFocus()
			core.callLater(DELAI_FENETRE, annoncerLeFocus, premier, getattr(obj, "windowHandle", None))
	except Exception:
		log.debugWarning("discordAppAccess : focus non mis dans la fenêtre ouverte", exc_info=True)


def annoncerLeFocus(element, fenetre=None):
	"""Phoenix ne signale pas à NVDA le focus posé par l'extension (journal du 15/12 : focus mis sur l'onglet,
	rien dit). Si NVDA n'y est pas, l'événement de focus lui est donné, comme si Phoenix l'avait envoyé.
	fenetre : la fenêtre de Discord, pour ne rien lire s'il est figé, et ne rien dire si le joueur est parti ailleurs entre
	temps (audit 1.4.2 : NVDA se croyait encore dans Discord)."""
	if not auPremierPlan(fenetre) or getattr(api.getFocusObject(), "windowHandle", None) != fenetre or not repond(fenetre):
		return
	try:
		import UIAHandler
		import eventHandler
		from NVDAObjects.UIA import UIA
		client = UIAHandler.handler.clientObject
		focus = getattr(api.getFocusObject(), "UIAElement", None)
		if focus is not None and client.CompareElements(focus, element):
			return
		objet = UIA(UIAElement=element.BuildUpdatedCache(UIAHandler.handler.baseCacheRequest))
		log.debug("discordAppAccess : focus donné à NVDA (%r)" % objet.name)
		eventHandler.queueEvent("gainFocus", objet)
	except Exception:
		log.debugWarning("discordAppAccess : focus non annoncé", exc_info=True)


def dansUneFenetre(obj, niveaux=12):
	"""Vrai si obj est dans une fenêtre de Phoenix au-dessus de la page (profil, paramètres) : DIALOG pour NVDA."""
	courant = obj
	for _ in range(niveaux):
		try:
			courant = courant.parent
		except Exception:
			return False
		if courant is None:
			return False
		if courant.role == controlTypes.Role.DIALOG:
			return True
	return False


def dansUnMenu(obj, niveaux=4):
	"""Vrai si obj est un menu de Phoenix (touche Applications, bouton qui s'ouvre), une de ses options, ou un élément
	d'une option (curseur du volume d'une personne, boutons radio des notifications)."""
	courant = obj
	for _ in range(niveaux):
		if courant is None:
			return False
		try:
			if courant.role in ROLES_DE_MENU:
				return True
			courant = courant.parent
		except Exception:
			return False
	return False


def replierOuDeplier(obj):
	"""Catégorie de salons : Entrée en mode navigation la replie ou la déplie, comme dans l'ancien Discord.
	doAction échoue et le clic de souris de NVDA ne fait rien (joueur, 15/12) ; le motif UIA ExpandCollapse de
	Phoenix marche (essai de l'assistant). Rend le nouvel état, ou None si ce n'est pas une telle catégorie."""
	try:
		etats = obj.states
		# Une catégorie est le premier bouton d'un élément de la liste des salons ; les autres boutons réduits
		# (actions du serveur, profil) ouvrent un menu : Entrée, plus bas.
		if obj.role != controlTypes.Role.BUTTON or dansUneFenetre(obj):
			return None
		if obj.parent is None or obj.parent.role != controlTypes.Role.LISTITEM:
			return None
		if controlTypes.State.EXPANDED in etats:
			replier = True
		elif controlTypes.State.COLLAPSED in etats:
			replier = False
		else:
			return None
		import UIAHandler
		motif = obj.UIAElement.GetCurrentPattern(UIAHandler.UIA_ExpandCollapsePatternId).QueryInterface(
			UIAHandler.IUIAutomationExpandCollapsePattern)
		if replier:
			motif.Collapse()
			return controlTypes.State.COLLAPSED
		motif.Expand()
		return controlTypes.State.EXPANDED
	except Exception:
		log.debugWarning("discordAppAccess : catégorie ni repliée ni dépliée", exc_info=True)
		return None


class Actions:
	"""Ce que fait une touche en mode navigation quand Phoenix ne réagit pas comme une page web."""

	# Entrée sur un serveur : valider directement, sans mode formulaire.

	def shouldPassThrough(self, obj, reason=None):
		if reason is None and elementAValider(obj) is not None:
			return False
		if reason == controlTypes.OutputReason.FOCUS and time.monotonic() < getattr(self, "_sansFormulaireJusqua", 0):
			return False
		return super().shouldPassThrough(obj, reason=reason)

	def _repondOuLeDit(self):
		"""Avant une action qui lit Discord : s'il est figé, le dire au lieu d'attendre avec lui (audit 1.4.2)."""
		if self._discordRepond():
			return True
		import ui
		ui.message(_("Discord is not responding"))
		return False

	def _activateNVDAObject(self, obj):
		element = elementAValider(obj)
		if element is None:
			etat = replierOuDeplier(obj)
			if etat is not None:
				log.info("discordAppAccess : catégorie %s" % etat.name)
				import ui
				ui.message(etat.displayString)
				return
		if element is None and boutonQuiSOuvre(obj):
			# Comme en mode formulaire : le focus sur le bouton, puis Entrée pour Discord.
			log.info("discordAppAccess : bouton qui s'ouvre, focus puis Entrée")
			obj.setFocus()
			# Si Phoenix laisse le focus dans la zone d'écriture (journal du 16/12, 16 h 15 : Entrée refusée,
			# rien ne s'ouvrait), le clic de NVDA plutôt que rien.
			core.callLater(DELAI_ENTREE, self._envoyerEntree, obj,
				lambda: super(Actions, self)._activateNVDAObject(obj))
			return
		if element is None:
			avant = fenetresOuvertes(obj)
			super()._activateNVDAObject(obj)
			if avant is not None:
				core.callLater(DELAI_FENETRE, focusDansLaNouvelleFenetre, obj, avant)
			return
		self._sansFormulaireJusqua = time.monotonic() + DUREE_SANS_FORMULAIRE
		element.setFocus()
		core.callLater(DELAI_ENTREE, self._envoyerEntree, element)

	def event_gainFocus(self, obj, nextHandler):
		"""En mode navigation, Phoenix déplace parfois le focus d'un serveur au voisin, un peu après une flèche
		lue par NVDA dans une autre partie de la page (liste des membres, joueur, 15/12 : flèche haut,
		0,8 s plus tard focus sur le serveur précédent). NVDA y emmenait le curseur : la place était perdue.
		Ce focus-là est ignoré ; Entrée et Ctrl+6 ne sont pas touchés (curseur dans la liste ou sélection)."""
		if self._focusParasite(obj):
			log.info("discordAppAccess : focus déplacé par Discord dans la liste des serveurs, ignoré")
			return
		if self._retourDuMenu(obj):
			return
		return super().event_gainFocus(obj, nextHandler)

	def focusSansParler(self, obj):
		"""Met le focus sur l'élément du curseur sans que NVDA le redise ni ne quitte le mode navigation : ce que NVDA
		fait lui-même dans une page web avant la touche Applications (_focusLastFocusableObject). Sans cela (essais du
		26/12), l'élément et tout ce qui l'entoure étaient dits avant le menu, un long message était relu en entier
		avant qu'Échap ne ferme sa fenêtre, et un serveur laissait la page en mode formulaire."""
		dejaLa = obj == api.getFocusObject()
		try:
			obj.setFocus()
			if dejaLa:
				return
			import speech
			# Les états d'avant l'action, pour que NVDA dise ensuite seulement ce qui change.
			speech.speakObject(obj, controlTypes.OutputReason.ONLYCACHE)
			self._attendreCeFocus(obj)
		except Exception:
			log.debugWarning("discordAppAccess : focus impossible", exc_info=True)

	def _attendreCeFocus(self, obj):
		"""Le prochain événement de focus, s'il est pour obj, ne sera pas dit (NVDA : _objPendingFocusBeforeActivate).
		_lastFocusObj oublié : s'il a disparu de Discord (option d'un menu fermé), NVDA dirait l'élément quand même."""
		self._objPendingFocusBeforeActivate = obj
		self._lastFocusObj = None

	# Menu de la touche Applications : ouvert depuis le mode navigation, il y ramène en se fermant.

	def menuDemande(self, cible):
		# Cette touche ne passe pas par getAlternativeScript : notée ici, pour que le focus d'un salon qui vient de s'ouvrir et
		# Ctrl+Fin s'arrêtent (relecture du 27/12 : ils pouvaient fermer le menu). Pas Ctrl+Maj+M : couper le micro n'empêche
		# pas le focus d'aller dans le champ.
		self._derniereTouche = self._derniereToucheVoulue = time.monotonic()
		self._avantMenu = {
			"cible": cible, "ancre": self._ancre(), "place": self._selection[0], "demande": time.monotonic(),
			"ouvert": False, "echap": False,
		}

	def _retourDuMenu(self, obj):
		"""Le menu ouvert depuis le mode navigation vient de se fermer : le mode navigation revient, le curseur à la place
		où était le joueur, et sa ligne est relue. Vrai si c'est fait. Discord rend le focus à l'élément, à la fenêtre ou
		à la zone pour écrire : NVDA relisait tout un message, laissait un serveur en mode formulaire, ou ne disait que le
		titre de la fenêtre (essais du 26/12)."""
		avant = getattr(self, "_avantMenu", None)
		if avant is None:
			return False
		if dansUnMenu(obj):
			if not avant["ouvert"] and time.monotonic() - avant["demande"] > DELAI_OUVERTURE_DU_MENU:
				# Un autre menu, ouvert plus tard (Entrée sur un bouton).
				self._avantMenu = None
				return False
			avant["ouvert"], avant["echap"] = True, False
			return False
		if not avant["ouvert"]:
			# Le focus posé sur l'élément juste avant le clic droit.
			return False
		self._avantMenu = None
		if not avant["echap"] and obj != avant["cible"] and obj != self.rootNVDAObject:
			# Une option a mené ailleurs (répondre, profil d'une personne) : NVDA suit.
			return False
		try:
			self._relire()
			place = self._retrouver(self._page, avant["ancre"], avant["place"])
			if self.passThrough:
				self.passThrough = False
				browseMode.reportPassThrough(self)
			self._allerEtLire(place)
			# Discord rend parfois le focus en deux fois (la fenêtre, puis l'élément).
			self._attendreCeFocus(avant["cible"])
			return True
		except Exception:
			log.debugWarning("discordAppAccess : retour du menu impossible", exc_info=True)
			return False

	def _focusParasite(self, obj):
		try:
			if self.passThrough or getattr(obj, "role", None) != controlTypes.Role.TREEVIEWITEM:
				return False
			if time.monotonic() - getattr(self, "_derniereToucheDeNavigation", 0) > DUREE_FOCUS_PARASITE:
				return False
			return not reperes.dansLaListeDesServeurs(self._page, self._selection[0])
		except Exception:
			log.debugWarning("discordAppAccess : focus non vérifié", exc_info=True)
			return False

	def script_echap(self, gesture):
		# Échap : Phoenix ne ferme une boîte de dialogue (boîte de réception, paramètres...) que si le focus est
		# dedans ; en mode navigation il est souvent resté ailleurs (liste des serveurs), Échap ne fermait rien
		# (joueur, 15/12). Le focus va d'abord dans la boîte, puis Échap part. En mode formulaire : comme NVDA.
		# Commentaires, pas docstring : NVDA la montrerait dans l'aide de saisie (audit 1.3.4).
		if self.passThrough and dansUnMenu(api.getFocusObject()):
			# Menu ouvert : Échap le ferme tout de suite, comme NVDA le fait pour les menus d'une page web.
			if getattr(self, "_avantMenu", None) is not None:
				self._avantMenu["echap"] = True
			gesture.send()
			return
		if self.passThrough and not getattr(self, "disableAutoPassThrough", False):
			return self.script_disablePassThrough(gesture)
		if self.passThrough and self._dansLaZoneDEcriture():
			# Zone d'écriture d'un salon (hors boîte) : Échap revient au mode navigation, comme dans l'ancien
			# Discord, même si le mode formulaire n'y est pas venu tout seul (essai du 15/12 : Échap partait à
			# Discord et les lettres suivantes s'écrivaient dans la zone). Un 2e Échap part à Discord.
			self.disableAutoPassThrough = False
			return self.script_disablePassThrough(gesture)
		try:
			position = self._selection[0]
			if self.passThrough:
				# Mode formulaire mis par NVDA+espace : NVDA envoie Échap à Discord. Si le focus est hors de la
				# boîte ouverte (resté sur un serveur, journal du 15/12), il faut d'abord l'y mettre.
				try:
					decalages = self._decalagesDe(api.getFocusObject())
				except LookupError:
					# Focus sur un élément qui n'est pas dans la page : la place du curseur.
					decalages = None
				if decalages is not None:
					if reperes.dansUneBoite(self._page, decalages[0]):
						gesture.send()
						return
					position = decalages[0]
			fiche = reperes.ficheAFocaliserPourEchap(self._page, position)
			if fiche is not None and not self._repondOuLeDit():
				return
			cible = self._objetDeFiche(fiche) if fiche is not None else None
		except Exception:
			log.debugWarning("discordAppAccess : boîte de dialogue introuvable pour Échap", exc_info=True)
			cible = None
		if cible is None:
			gesture.send()
			return
		self.focusSansParler(cible)
		core.callLater(DELAI_ENTREE, self._envoyerQuandLeFocusEstPret, gesture.send, cible, 0, True)

	# En mode formulaire, NVDA ne donne une touche à la page que si son script porte cette marque (comme son propre
	# script_disablePassThrough). Sans elle, Échap partait toujours à Discord : seul NVDA+espace ramenait au mode
	# navigation, depuis la zone de message comme depuis un serveur (essai du 26/12).
	script_echap.ignoreTreeInterceptorPassThrough = True

	def _dansLaZoneDEcriture(self):
		try:
			focus = api.getFocusObject()
			if getattr(focus, "role", None) != controlTypes.Role.EDITABLETEXT:
				return False
			return not reperes.dansUneBoite(self._page, self._decalagesDe(focus)[0])
		except Exception:
			log.debugWarning("discordAppAccess : zone d'écriture non vérifiée", exc_info=True)
			return False

	def _envoyerEntree(self, cible=None, secours=None):
		import keyboardHandler

		def envoyer():
			try:
				keyboardHandler.KeyboardInputGesture.fromName("enter").send()
			except Exception:
				log.debugWarning("discordAppAccess : Entrée non envoyée", exc_info=True)
		self._envoyerQuandLeFocusEstPret(envoyer, cible, secours=secours)

	def _elementDansUneBoite(self, element):
		try:
			fiche = self._page.parRid.get(tuple(element.GetRuntimeId()))
			return fiche is not None and reperes.dansUneBoite(self._page, fiche.debut)
		except Exception:
			log.debugWarning("discordAppAccess : place du focus illisible", exc_info=True)
			return False

	def _envoyerQuandLeFocusEstPret(self, envoyer, cible, essai=0, dansUneBoiteOk=False, secours=None):
		"""Envoie la touche (Entrée, Échap) une fois le focus demandé à Phoenix arrivé. Audit 1.3.4 : la touche
		partait 100 ms après, sans vérifier ; si Phoenix n'avait pas encore bougé le focus et qu'il était resté
		dans une zone d'écriture, Entrée envoyait le brouillon dans le salon. Discord figé, ou plus au premier plan (la
		touche irait à l'autre application, audit 1.4.2) : rien n'est envoyé."""
		if getattr(self, "_termine", False):
			return
		fenetre = getattr(getattr(self, "rootNVDAObject", None), "windowHandle", None)
		if not repond(fenetre):
			log.info("discordAppAccess : Discord ne répond pas, touche non envoyée")
			import ui
			ui.message(_("Discord is not responding"))
			return
		devant = auPremierPlan(fenetre)
		zone = autreZoneDEcritureFocalisee(cible) if devant else None
		if devant and (zone is None or (dansUneBoiteOk and self._elementDansUneBoite(zone))):
			# Échap : une zone de recherche dans la boîte à fermer ne gêne pas (Phoenix y met parfois le focus).
			envoyer()
			return
		if essai < ESSAIS_FOCUS:
			core.callLater(DELAI_ENTREE, self._envoyerQuandLeFocusEstPret, envoyer, cible, essai + 1, dansUneBoiteOk,
				secours)
			return
		if not devant:
			log.info("discordAppAccess : Discord n'est plus au premier plan, touche non envoyée")
			return
		if secours is not None:
			# Rien n'est envoyé dans la zone d'écriture ; l'action passe autrement (clic de NVDA).
			log.info("discordAppAccess : focus resté dans une zone d'écriture, action par NVDA à la place")
			try:
				secours()
			except Exception:
				log.debugWarning("discordAppAccess : action de secours impossible", exc_info=True)
			return
		import ui
		if zone is FOCUS_ILLISIBLE:
			log.info("discordAppAccess : focus de Discord illisible, touche non envoyée")
			ui.message(_("Discord is not responding"))
			return
		log.info("discordAppAccess : focus resté dans une zone d'écriture, touche non envoyée")
		# Translators: Enter or Escape was not sent to Discord, because the focus stayed in a text field.
		ui.message(_("Focus still in a text field, key not sent"))

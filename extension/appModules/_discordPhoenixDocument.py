# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : le mode navigation de Phoenix, comme sur une page web.

L'arbre UIAutomation de la fenêtre est lu d'un seul coup (une requête de cache, environ 30 ms pour
900 éléments), écrit en page par _discordPhoenixPage, puis surveillé toutes les DELAI_RELECTURE ms tant que
le focus est dans Phoenix (sonde légère, relecture complète seulement si besoin), et avant une touche si la
vérification date de plus de AGE_MAX_AVANT_TOUCHE. NVDA s'en sert comme d'une page : flèches, touches rapides, NVDA+F7, Entrée.
"""

import time

import addonHandler
import api
import braille
import browseMode
import controlTypes
import core
import textInfos
import textInfos.offsets
import winUser
import wx
from logHandler import log

try:
	from scriptHandler import isScriptWaiting
except ImportError:  # pragma: no cover
	def isScriptWaiting():
		return False

from . import _discordPhoenixPage as pagePhoenix
from ._discordCommun import messageDeMolette, posterMessages

addonHandler.initTranslation()

Role = controlTypes.Role
State = controlTypes.State

# Propriétés UIAutomation lues pour chaque élément (numéros fixes de UIAutomationClient).
UIA_RUNTIME_ID = 30000
UIA_CONTROL_TYPE = 30003
UIA_NAME = 30005
UIA_IS_KEYBOARD_FOCUSABLE = 30009
UIA_IS_ENABLED = 30010
UIA_CLASS_NAME = 30012
UIA_IS_PASSWORD = 30019
UIA_VALUE = 30045
UIA_EXPAND_COLLAPSE = 30070
UIA_IS_SELECTED = 30079
UIA_TOGGLE = 30086
UIA_HEADING_LEVEL = 30173
PROPRIETES = (
	UIA_RUNTIME_ID, UIA_CONTROL_TYPE, UIA_NAME, UIA_IS_KEYBOARD_FOCUSABLE, UIA_IS_ENABLED, UIA_CLASS_NAME,
	UIA_IS_PASSWORD, UIA_VALUE, UIA_EXPAND_COLLAPSE, UIA_IS_SELECTED, UIA_TOGGLE, UIA_HEADING_LEVEL,
)
TREE_SCOPE_SUBTREE = 7
# UIA_HeadingLevel1 vaut 80051, ... jusqu'à 80059.
NIVEAU_TITRE_1 = 80051

DELAI_RELECTURE = 500
# Relecture légère (demande du joueur, 16/12 : « plus fiable et beaucoup plus optimisé ») : Phoenix ne signale
# aucun ajout ni retrait d'élément (écoute UIA de 60 s pendant l'activité : aucun StructureChanged), seulement des
# changements de nom. Toutes les DELAI_RELECTURE ms, une sonde ne lit que les enfants de la fenêtre et de la liste
# des messages ; tout l'arbre n'est relu que si elle voit un changement, après un changement de nom (au bout de
# DELAI_APRES_NOM ms), ou si la lecture complète a plus de AGE_MAX_COMPLET s (AGE_MAX_COMPLET_AVANT_TOUCHE avant
# une touche lue par NVDA) : le reste de la fenêtre (non lus, statuts) change sans que la sonde le voie.
AGE_MAX_COMPLET = 3.0
AGE_MAX_COMPLET_AVANT_TOUCHE = 1.0
DELAI_APRES_NOM = 150
TREE_SCOPE_ELEMENT_ET_ENFANTS = 3
# Bilan au journal (niveau info) : nombre et durée des lectures, toutes les BILAN_TOUTES_LES secondes.
BILAN_TOUTES_LES = 60.0
# Pas de relecture juste après une touche : NVDA reste vif.
CALME_APRES_TOUCHE = 0.25
# Avant une touche, une page lue il y a plus longtemps est relue d'abord (nouveaux messages même en naviguant
# sans pause) : ~30 ms de lecture UIA + ~3 ms de page.
AGE_MAX_AVANT_TOUCHE = 0.3
# Relectures après un changement de salon (millisecondes) : Phoenix remplit les messages après le titre.
DELAIS_APRES_CHANGEMENT = (300, 900)
PROFONDEUR_MAX = 60
# Entrée sur un serveur ou un MP de la liste des serveurs : Phoenix n'y offre que la sélection (pas de clic).
# L'extension donne le focus à l'élément puis lui envoie Entrée (millisecondes), sans mode formulaire :
# pendant DUREE_SANS_FORMULAIRE secondes, les focus qui suivent (zone d'édition du salon ouvert) ne le
# mettent pas non plus.
ROLES_VALIDES_PAR_ENTREE = {Role.TREEVIEWITEM}
DELAI_ENTREE = 100
# Entrée qui ouvre une fenêtre : Phoenix la montre en 200 ms environ (essai du 15/12) ; vérifiée 6 fois.
DELAI_FENETRE = 150
ESSAIS_FENETRE = 6
# Focus donné par Phoenix à un serveur jusqu'à ce délai (s) après une touche lue par NVDA : ignoré.
DUREE_FOCUS_PARASITE = 1.5
DUREE_SANS_FORMULAIRE = 1.5
# Haut de la liste des messages : Phoenix ne charge les plus anciens qu'en faisant défiler la liste (aucun motif
# de défilement UIA), et seulement une fois arrivé tout en haut (5 crans ne suffisaient pas, journal du 14/12).
# Quand le curseur arrive sur l'un des premiers messages, la molette tourne vers le haut au-dessus de
# la liste (crans de 120, message posté à la fenêtre), au plus une fois par INTERVALLE_DEFILEMENT secondes.
CRANS_DEFILEMENT = 20
INTERVALLE_DEFILEMENT = 1.0
# Liste d'amis, de MP, de membres : 10 crans font arriver une nouvelle fenêtre qui chevauche encore l'ancienne
# (vu de l'extérieur le 15/12) ; 5 pour garder une marge.
CRANS_LISTE = 5
# Retour aux messages récents (bouton de la page, Ctrl+Fin dans la liste des messages) : la molette descend,
# la page est relue après DELAI_RECENTS ms ; arrivé quand le dernier message est visible et n'a pas changé
# depuis le pas précédent. Au plus ESSAIS_RECENTS pas.
DELAI_RECENTS = 600
ESSAIS_RECENTS = 25
# Après un défilement vers le bas fait en lisant (flèches) : vérifier ensuite si l'on est arrivé en bas.
DELAI_VERIF_BAS = 1500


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


def fenetresOuvertes(obj):
	"""Le nombre de fenêtres de Phoenix ouvertes, ou None si illisible."""
	try:
		return len(_fenetresUIA(obj))
	except Exception:
		log.debugWarning("discordAppAccess : fenêtres illisibles", exc_info=True)
		return None


def focusDansLaNouvelleFenetre(obj, avant, essai=0):
	"""Après Entrée en mode navigation : si une fenêtre de Phoenix vient de s'ouvrir (« Détails de la voix »),
	le focus sur son premier élément focalisable. Phoenix le laisse sur le bouton et NVDA ne disait rien (joueur,
	15/12) ; dans l'ancien Discord, le focus entrait dans la fenêtre, annoncée « dialogue »."""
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
			log.info("discordAppAccess : fenêtre ouverte, focus sur %r" % premier.CurrentName)
			premier.SetFocus()
			core.callLater(DELAI_FENETRE, annoncerLeFocus, premier)
	except Exception:
		log.debugWarning("discordAppAccess : focus non mis dans la fenêtre ouverte", exc_info=True)


def annoncerLeFocus(element):
	"""Phoenix ne signale pas à NVDA le focus posé par l'extension (journal du 15/12 : focus mis sur l'onglet,
	rien dit). Si NVDA n'y est pas, l'événement de focus lui est donné, comme si Phoenix l'avait envoyé."""
	try:
		import UIAHandler
		import eventHandler
		from NVDAObjects.UIA import UIA
		client = UIAHandler.handler.clientObject
		focus = getattr(api.getFocusObject(), "UIAElement", None)
		if focus is not None and client.CompareElements(focus, element):
			return
		objet = UIA(UIAElement=element.BuildUpdatedCache(UIAHandler.handler.baseCacheRequest))
		log.info("discordAppAccess : focus donné à NVDA (%r)" % objet.name)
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


def _valeur(element, propriete, type_):
	"""La valeur en cache, ou None si l'élément ne la fournit pas.

	Ex avec ignoreDefaultValue : sans lui, UIA rend la valeur par défaut d'une propriété non fournie,
	et l'état de bascule par défaut est « indéterminé » (tous les boutons étaient lus « semi-coché »).
	"""
	try:
		valeur = element.GetCachedPropertyValueEx(propriete, True)
	except Exception:
		return None
	if type_ is bool:
		return valeur if isinstance(valeur, bool) else None
	if type_ is int:
		return valeur if isinstance(valeur, int) and not isinstance(valeur, bool) else None
	if type_ is tuple:
		return tuple(valeur) if isinstance(valeur, (tuple, list)) and valeur else None
	return valeur if isinstance(valeur, type_) else None


def roleUIA(typeDeControle):
	import UIAHandler
	return UIAHandler.UIAControlTypesToNVDARoles.get(typeDeControle, Role.UNKNOWN)


def noeudDe(element, profondeur=0):
	"""Un Noeud (avec ses enfants) d'après un élément UIA lu avec la requête de cache."""
	role = roleUIA(_valeur(element, UIA_CONTROL_TYPE, int))
	nom = _valeur(element, UIA_NAME, str) or ""
	role, etats = pagePhoenix.roleEtEtatsDeBascule(
		role, _valeur(element, UIA_TOGGLE, int), _valeur(element, UIA_EXPAND_COLLAPSE, int), bool(nom.strip())
	)
	if _valeur(element, UIA_IS_ENABLED, bool) is False:
		etats.add(State.UNAVAILABLE)
	if _valeur(element, UIA_IS_PASSWORD, bool):
		etats.add(State.PROTECTED)
	if _valeur(element, UIA_IS_SELECTED, bool):
		etats.add(pagePhoenix.etatChoisi(role))
	niveau = _valeur(element, UIA_HEADING_LEVEL, int)
	if niveau and NIVEAU_TITRE_1 <= niveau <= NIVEAU_TITRE_1 + 8:
		# Le rôle reste celui de Phoenix (texte) : les règles de la page (faites sur l'arbre vu de l'extérieur,
		# où ces titres sont des textes) s'appliquent ; le niveau de Phoenix ne sert que si aucune ne donne de titre.
		niveau = niveau - NIVEAU_TITRE_1 + 1
	else:
		niveau = None
	rid = _valeur(element, UIA_RUNTIME_ID, tuple)
	enfants = []
	if profondeur < PROFONDEUR_MAX:
		try:
			tableau = element.GetCachedChildren()
		except Exception:
			tableau = None
		if tableau:
			for rang in range(tableau.Length):
				enfants.append(noeudDe(tableau.GetElement(rang), profondeur + 1))
	return pagePhoenix.Noeud(
		role,
		nom=nom,
		classe=_valeur(element, UIA_CLASS_NAME, str) or "",
		focalisable=bool(_valeur(element, UIA_IS_KEYBOARD_FOCUSABLE, bool)),
		etats=etats,
		valeur=_valeur(element, UIA_VALUE, str) or None,
		enfants=enfants,
		element=element,
		rid=tuple(rid) if rid else None,
		niveau=niveau,
	)


def _requeteDeCache():
	import UIAHandler
	requete = UIAHandler.handler.baseCacheRequest.Clone()
	for propriete in PROPRIETES:
		try:
			requete.AddProperty(propriete)
		except Exception:
			log.debugWarning("discordAppAccess : propriété UIA %d refusée" % propriete)
	requete.TreeScope = TREE_SCOPE_SUBTREE
	requete.TreeFilter = UIAHandler.handler.clientObject.RawViewCondition
	return requete


def _requeteDeSonde():
	"""Identifiant et nom de l'élément et de ses enfants seulement."""
	import UIAHandler
	requete = UIAHandler.handler.clientObject.CreateCacheRequest()
	requete.AddProperty(UIA_RUNTIME_ID)
	requete.AddProperty(UIA_NAME)
	requete.TreeScope = TREE_SCOPE_ELEMENT_ET_ENFANTS
	requete.TreeFilter = UIAHandler.handler.clientObject.RawViewCondition
	return requete


def signatureUIA(element):
	"""La signature (pagePhoenix.signatureDesEnfants) des enfants d'un élément lu avec la requête de sonde."""
	try:
		tableau = element.GetCachedChildren()
	except Exception:
		tableau = None
	enfants = []
	if tableau:
		for rang in range(tableau.Length):
			enfant = tableau.GetElement(rang)
			rid = _valeur(enfant, UIA_RUNTIME_ID, tuple)
			enfants.append((tuple(rid) if rid else None, _valeur(enfant, UIA_NAME, str) or ""))
	return pagePhoenix.signatureDesEnfants(enfants)


def ridDe(obj):
	try:
		return tuple(obj.UIAElement.GetRuntimeId())
	except Exception:
		return None


class TextePhoenix(browseMode.BrowseModeDocumentTextInfo, textInfos.offsets.OffsetsTextInfo):
	# Décalages en caractères Python (les émojis comptent pour un).
	encoding = None

	def allowMoveToUnitOffsetPastEnd(self, unit):
		return False

	def _page(self):
		return self.obj._page

	def _getStoryText(self):
		return self._page().texte

	def _getStoryLength(self):
		return len(self._page().texte)

	def _getTextRange(self, start, end):
		return self._page().texte[start:end]

	def _getCaretOffset(self):
		return self.obj._selection[0]

	def _setCaretOffset(self, offset):
		self.obj._selection = (offset, offset)
		self.obj._curseurPose(offset)

	def _getSelectionOffsets(self):
		return self.obj._selection

	def _setSelectionOffsets(self, start, end):
		self.obj._selection = (start, end)
		self.obj._curseurPose(start)

	def _getLineOffsets(self, offset):
		return self._page().ligneDe(offset)

	def _getParagraphOffsets(self, offset):
		return self._page().ligneDe(offset)

	def _getLineNumFromOffset(self, offset):
		return None

	def _getNVDAObjectFromOffset(self, offset):
		return self.obj._objetA(offset)

	def _getOffsetsFromNVDAObject(self, obj):
		return self.obj._decalagesDe(obj)

	def _getUnitOffsets(self, unit, offset):
		if unit == textInfos.UNIT_CONTROLFIELD:
			fiches = self._page().fichesContenant(offset, lambda f: f.champ is not None)
			if fiches:
				return fiches[0].debut, fiches[0].fin
			return self._page().ligneDe(offset)
		return super()._getUnitOffsets(unit, offset)

	def getTextWithFields(self, formatConfig=None):
		if self._startOffset == self._endOffset:
			return []
		sortie = []
		for element in self._page().champsEntre(self._startOffset, self._endOffset):
			if isinstance(element, str):
				sortie.append(element)
			elif element[0] == "start":
				sortie.append(textInfos.FieldCommand("controlStart", textInfos.ControlField(element[1])))
			else:
				sortie.append(textInfos.FieldCommand("controlEnd", None))
		return sortie


class ElementRapide(browseMode.TextInfoQuickNavItem):
	def __init__(self, itemType, document, fiche):
		self.fiche = fiche
		info = document.makeTextInfo(textInfos.offsets.Offsets(fiche.debut, fiche.fin))
		super().__init__(itemType, document, info)

	@property
	def obj(self):
		return self.document._objetDeFiche(self.fiche)

	@property
	def label(self):
		champ = self.fiche.champ or {}
		return self._getLabelForProperties(lambda propriete: champ.get(propriete))


class DocumentPhoenix(browseMode.BrowseModeDocumentTreeInterceptor):
	TextInfo = TextePhoenix
	# NVDA gère lui-même le curseur : chaque focus le déplace.
	_focusEventMustUpdateCaretPosition = True

	def __init__(self, rootNVDAObject):
		self._page = pagePhoenix.Page()
		self._selection = (0, 0)
		self._objets = {}
		self._minuteur = None
		self._requete = None
		self._titre = None
		super().__init__(rootNVDAObject)
		self._relire()
		self._programmer()

	def _get_isAlive(self):
		try:
			return bool(winUser.isWindow(self.rootNVDAObject.windowHandle))
		except Exception:
			return False

	isReady = True

	def __contains__(self, obj):
		try:
			return obj.windowHandle == self.rootNVDAObject.windowHandle
		except Exception:
			return False

	def _get_documentConstantIdentifier(self):
		return None

	def terminate(self):
		for nom in ("_minuteur", "_minuteurNom"):
			minuteur = getattr(self, nom, None)
			if minuteur is not None:
				minuteur.Stop()
				setattr(self, nom, None)
		super().terminate()

	# Lecture de l'arbre.

	def _ancre(self, decalage=None):
		"""L'élément sous ce décalage (le curseur par défaut) et la place dans cet élément, pour le retrouver
		après relecture."""
		if decalage is None:
			decalage = self._selection[0]
		for fiche in self._page.fichesContenant(max(decalage - 1, 0) if decalage == len(self._page.texte) else decalage):
			if fiche.noeud.rid is not None:
				return fiche.noeud.rid, decalage - fiche.debut
		return None

	def _retrouver(self, page, ancre, ancien, fin=False):
		"""Le décalage d'une ancre dans la nouvelle page (fin : la fin d'une sélection peut être au bout de
		l'élément)."""
		longueur = len(page.texte)
		if ancre is not None:
			fiche = page.parRid.get(ancre[0])
			if fiche is not None:
				borne = fiche.fin if fin else max(fiche.fin - 1, fiche.debut)
				return max(min(fiche.debut + ancre[1], borne), 0)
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
		"""Changement de salon : relire tout de suite (la touche lit déjà le nouveau salon), puis encore un peu
		après, Phoenix remplissant les messages après le titre."""
		self._remonte = False
		if self._relire():
			braille.handler.handleUpdate(self)
		for delai in DELAIS_APRES_CHANGEMENT:
			try:
				wx.CallLater(delai, self._relireSiVivant)
			except Exception:
				pass

	def _relireSiVivant(self):
		try:
			if self.isAlive and not self._lectureContinue() and self._relire():
				braille.handler.handleUpdate(self)
		except Exception:
			log.debugWarning("discordAppAccess : relecture impossible", exc_info=True)

	def _relire(self, raison="autre"):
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
				self._requeteSonde = _requeteDeSonde()
			racine = self.rootNVDAObject.UIAElement.BuildUpdatedCache(self._requeteSonde)
			if signatureUIA(racine) != getattr(self, "_signatureRacine", None):
				return True
			liste = getattr(self, "_liste", None)
			if liste is None:
				return False
			return signatureUIA(liste.BuildUpdatedCache(self._requeteSonde)) != getattr(self, "_signatureListe", None)
		except Exception:
			log.debugWarning("discordAppAccess : sonde impossible, relecture complète", exc_info=True)
			return True
		finally:
			self._derniereLecture = time.monotonic()
			self._compter("sonde", self._derniereLecture - debut)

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
			if api.getFocusObject() in self and calme and not isScriptWaiting() and not self._lectureContinue():
				if self._relire("nom"):
					braille.handler.handleUpdate(self)
			# Sinon le drapeau reste : la prochaine vérification (minuteur ou touche) relira.
		except Exception:
			log.debugWarning("discordAppAccess : relecture après un changement de nom impossible", exc_info=True)

	def _compter(self, quoi, duree, raison=None):
		stats = getattr(self, "_stats", None)
		if stats is None:
			stats = self._stats = {"debut": time.monotonic()}
		nombre, total = stats.get(quoi, (0, 0.0))
		stats[quoi] = (nombre + 1, total + duree)
		if raison is not None:
			stats["raison " + raison] = stats.get("raison " + raison, 0) + 1

	def _bilan(self):
		"""Une ligne au journal toutes les BILAN_TOUTES_LES secondes : combien de lectures, de quelle durée."""
		stats = getattr(self, "_stats", None)
		if stats is None or time.monotonic() - stats["debut"] < BILAN_TOUTES_LES:
			return
		self._stats = None
		completes, dureeCompletes = stats.get("complete", (0, 0.0))
		sondes, dureeSondes = stats.get("sonde", (0, 0.0))
		raisons = ", ".join(
			"%s %d" % (cle[len("raison "):], valeur) for cle, valeur in sorted(stats.items()) if cle.startswith("raison ")
		)
		log.info(
			"discordAppAccess : relecture légère, %d s : %d complètes (%d ms en moyenne ; %s), %d sondes (%.1f ms en moyenne)"
			% (
				time.monotonic() - stats["debut"], completes, dureeCompletes * 1000 / completes if completes else 0,
				raisons or "aucune", sondes, dureeSondes * 1000 / sondes if sondes else 0,
			)
		)

	def _relireSansMesure(self):
		self._titre = self._titreDeFenetre()
		debut, fin = self._selection
		ancre = self._ancre(debut)
		ancreFin = self._ancre(fin) if fin != debut else None
		if self._requete is None:
			self._requete = _requeteDeCache()
		element = self.rootNVDAObject.UIAElement.BuildUpdatedCache(self._requete)
		self._racine = noeudDe(element)
		# Ce que la sonde comparera, pris avant que la page ne touche à l'arbre (boutons fusionnés, bouton ajouté).
		self._signatureRacine = pagePhoenix.signature(self._racine)
		liste = pagePhoenix.noeudListeDesMessages(self._racine)
		self._liste = liste.element if liste is not None else None
		self._signatureListe = pagePhoenix.signature(liste) if liste is not None else None
		if getattr(self, "_remonte", False):
			# Translators: button added after the messages, when the user has scrolled up; it goes back to the
			# most recent messages (the new Discord app has no such button).
			pagePhoenix.ajouterBoutonRecents(self._racine, _("Go to recent messages"))
		page = pagePhoenix.construirePage(self._racine)
		change = page.texte != self._page.texte
		if change:
			self._mesurerChargement(page)
		self._page = page
		self._objets = {}
		if not change:
			# Même texte : la sélection (maj+flèches, comme dans une page web) reste telle quelle.
			return False
		nouveauDebut = self._retrouver(page, ancre, debut)
		if fin == debut:
			self._selection = (nouveauDebut, nouveauDebut)
		else:
			nouvelleFin = self._retrouver(page, ancreFin, fin, fin=True)
			self._selection = (nouveauDebut, max(nouvelleFin, nouveauDebut))
		return change

	def _programmer(self):
		try:
			self._minuteur = wx.CallLater(DELAI_RELECTURE, self._tic)
		except Exception:
			log.debugWarning("discordAppAccess : minuteur impossible", exc_info=True)

	def _tic(self):
		self._minuteur = None
		if not self.isAlive:
			return
		try:
			focus = api.getFocusObject()
			calme = time.monotonic() - getattr(self, "_derniereTouche", 0) > CALME_APRES_TOUCHE
			if focus in self and self._salonChange() and not isScriptWaiting():
				# Nouveau salon : sans attendre que les touches se calment (journal du 14/12 : l'ancien salon
				# restait lu plusieurs secondes en naviguant).
				self._relireApresChangement()
			elif focus in self and calme and not isScriptWaiting() and not self._lectureContinue():
				if self._relireSiBesoin():
					braille.handler.handleUpdate(self)
			self._bilan()
		except Exception:
			log.debugWarning("discordAppAccess : relecture impossible", exc_info=True)
		self._programmer()

	def _lectureContinue(self):
		try:
			import sayAll
			return sayAll.SayAllHandler.isRunning()
		except Exception:
			return False

	def _set_passThrough(self, state):
		"""Passage en mode formulaire : on recommence à écrire, le mot en mémoire de NVDA (fin du message envoyé
		avant, journal du 15/12) ne doit pas se coller au premier mot tapé."""
		if state and not self.passThrough:
			try:
				import speech
				speech.clearTypedWordBuffer()
			except Exception:
				log.debugWarning("discordAppAccess : mot tapé non effacé", exc_info=True)
		super()._set_passThrough(state)

	# Entrée sur un serveur : valider directement, sans mode formulaire.

	def shouldPassThrough(self, obj, reason=None):
		if reason is None and elementAValider(obj) is not None:
			return False
		if reason == controlTypes.OutputReason.FOCUS and time.monotonic() < getattr(self, "_sansFormulaireJusqua", 0):
			return False
		return super().shouldPassThrough(obj, reason=reason)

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
			core.callLater(DELAI_ENTREE, self._envoyerEntree)
			return
		if element is None:
			avant = fenetresOuvertes(obj)
			super()._activateNVDAObject(obj)
			if avant is not None:
				core.callLater(DELAI_FENETRE, focusDansLaNouvelleFenetre, obj, avant)
			return
		self._sansFormulaireJusqua = time.monotonic() + DUREE_SANS_FORMULAIRE
		element.setFocus()
		core.callLater(DELAI_ENTREE, self._envoyerEntree)

	# Haut de la liste des messages : faire charger les plus anciens.

	def _curseurPose(self, decalage):
		try:
			if time.monotonic() - getattr(self, "_dernierDefilement", 0) < INTERVALLE_DEFILEMENT:
				return
			fiche, sens = pagePhoenix.listeEnHaut(self._page, decalage), 1
			if fiche is None and getattr(self, "_remonte", False):
				# Revenir aux messages récents : seulement après être remonté dans ce salon (en bas, rien à charger).
				fiche, sens = pagePhoenix.listeEnBas(self._page, decalage), -1
			if fiche is None:
				self._bordDeListe(decalage)
				return
			self._dernierDefilement = time.monotonic()
			self._messagesAuDefilement = pagePhoenix.nombreDeMessages(self._page)
			if sens > 0:
				self._remonte = True
			avant = self._ridDuDernier()
			self._defiler(self._objetDeFiche(fiche), sens)
			if sens < 0:
				wx.CallLater(DELAI_VERIF_BAS, self._verifierEnBas, avant)
		except Exception:
			log.debugWarning("discordAppAccess : défilement impossible", exc_info=True)

	# Retour aux messages récents.

	def _ridDuDernier(self):
		fiche = pagePhoenix.dernierMessage(self._page)
		return fiche.noeud.rid if fiche is not None else None

	def _dernierVisible(self):
		"""Vrai si le dernier message chargé est dans la partie visible de la liste (Phoenix donne aux messages
		hors de la vue une place en dehors de la liste)."""
		liste, dernier = pagePhoenix.listeDesMessages(self._page), pagePhoenix.dernierMessage(self._page)
		if liste is None or dernier is None or dernier.noeud.element is None or liste.noeud.element is None:
			return False
		try:
			lieu = dernier.noeud.element.CurrentBoundingRectangle
			vue = liste.noeud.element.CurrentBoundingRectangle
		except Exception:
			return False
		return lieu.bottom > lieu.top and vue.top <= lieu.top < vue.bottom

	def _enBas(self, ridAvant):
		"""Arrivé aux messages récents : un défilement vers le bas n'a rien ajouté et le dernier se voit."""
		return ridAvant is not None and self._ridDuDernier() == ridAvant and self._dernierVisible()

	def _verifierEnBas(self, ridAvant):
		"""Après un défilement vers le bas fait en lisant : si l'on est arrivé en bas, le bouton s'en va."""
		try:
			if not self.isAlive or not getattr(self, "_remonte", False):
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
		liste = pagePhoenix.listeDesMessages(self._page)
		if liste is None:
			return False
		import ui
		# Translators: said when going back to the most recent messages, while Discord loads them.
		ui.message(_("Recent messages"))
		log.info("discordAppAccess : retour aux messages récents")
		self._versLesRecents = ESSAIS_RECENTS
		self._pasVersLesRecents(None)
		return True

	def _pasVersLesRecents(self, ridAvant):
		try:
			if not self.isAlive:
				return
			if ridAvant is not None:
				self._relire()
			if self._enBas(ridAvant) or self._versLesRecents <= 0:
				self._arriveAuxRecents()
				return
			self._versLesRecents -= 1
			liste = pagePhoenix.listeDesMessages(self._page)
			if liste is None:
				return
			avant = self._ridDuDernier()
			self._dernierDefilement = time.monotonic()
			self._defiler(self._objetDeFiche(liste), -1, CRANS_DEFILEMENT, "retour aux messages récents")
			wx.CallLater(DELAI_RECENTS, self._pasVersLesRecents, avant)
		except Exception:
			log.debugWarning("discordAppAccess : retour aux messages récents impossible", exc_info=True)

	def _arriveAuxRecents(self):
		self._remonte = False
		self._relire()
		dernier = pagePhoenix.dernierMessage(self._page)
		log.info("discordAppAccess : messages récents%s" % ("" if self._versLesRecents > 0 else ", essais épuisés"))
		if dernier is None:
			return
		import speech
		info = self.makeTextInfo(textInfos.offsets.Offsets(dernier.debut, dernier.debut))
		self._selection = (dernier.debut, dernier.debut)
		info.expand(textInfos.UNIT_LINE)
		speech.speakTextInfo(info, unit=textInfos.UNIT_LINE, reason=controlTypes.OutputReason.CARET)
		braille.handler.handleUpdate(self)

	def _activatePosition(self, *args, **kwargs):
		"""Entrée sur le bouton « Aller aux messages récents » de la page : il n'est pas dans Discord."""
		bouton = pagePhoenix.boutonRecents(self._page)
		# Depuis la liste des éléments (NVDA+F7), la place vient dans info, pas dans le curseur.
		position = getattr(kwargs.get("info"), "_startOffset", self._selection[0])
		if bouton is not None and bouton.debut <= position < max(bouton.fin, bouton.debut + 1):
			self.allerAuxRecents()
			return
		return super()._activatePosition(*args, **kwargs)

	def script_finDePage(self, gesture):
		"""Ctrl+Fin : dans la liste des messages, après être remonté, revenir aux messages récents (demande du
		joueur, 15/12). Partout ailleurs, et déjà en bas, le bas de la page, comme NVDA."""
		if getattr(self, "_remonte", False) and pagePhoenix.dansLaListeDesMessages(self._page, self._selection[0]):
			if self.allerAuxRecents():
				return
		return self.script_bottomOfDocument(gesture)

	def _bordDeListe(self, decalage):
		"""Liste d'amis, de MP ou de membres : au bord, la faire défiler pour que Phoenix charge la suite. Vers le
		haut seulement si l'extension l'a déjà fait descendre (au départ, la liste est en haut)."""
		fiche, sens = pagePhoenix.bordDeListe(self._page, decalage)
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
		apres = pagePhoenix.nombreDeMessages(page)
		if apres != avant:
			log.info("discordAppAccess : messages chargés, %d -> %d, %.1f s après le défilement"
				% (avant, apres, time.monotonic() - self._dernierDefilement))
			self._messagesAuDefilement = None

	def _defiler(self, liste, sens=1, crans=CRANS_DEFILEMENT, quoi="liste des messages"):
		"""Molette au milieu de la liste : sens 1 vers le haut (anciens messages), -1 vers le bas (récents)."""
		lieu = getattr(liste, "location", None)
		if not lieu or lieu[2] <= 0 or lieu[3] <= 0:
			return
		# Molette postée à la fenêtre au milieu de la liste : le pointeur ne bouge pas (voir posterMessages).
		centre = (lieu[0] + lieu[2] // 2, lieu[1] + lieu[3] // 2)
		postes = posterMessages(getattr(liste, "windowHandle", None), [messageDeMolette(*centre, sens * crans)])
		log.info("discordAppAccess : %s (%d), défilement vers le %s%s"
			% (quoi, getattr(self, "_messagesAuDefilement", 0) or 0, "haut" if sens > 0 else "bas",
				"" if postes else ", message refusé"))

	def event_gainFocus(self, obj, nextHandler):
		"""En mode navigation, Phoenix déplace parfois le focus d'un serveur au voisin, un peu après une flèche
		lue par NVDA dans une autre partie de la page (liste des membres, joueur, 15/12 : flèche haut,
		0,8 s plus tard focus sur le serveur précédent). NVDA y emmenait le curseur : la place était perdue.
		Ce focus-là est ignoré ; Entrée et Ctrl+6 ne sont pas touchés (curseur dans la liste ou sélection)."""
		if self._focusParasite(obj):
			log.info("discordAppAccess : focus déplacé par Discord dans la liste des serveurs, ignoré")
			return
		return super().event_gainFocus(obj, nextHandler)

	def _focusParasite(self, obj):
		try:
			if self.passThrough or getattr(obj, "role", None) != controlTypes.Role.TREEVIEWITEM:
				return False
			if time.monotonic() - getattr(self, "_derniereToucheDeNavigation", 0) > DUREE_FOCUS_PARASITE:
				return False
			return not pagePhoenix.dansLaListeDesServeurs(self._page, self._selection[0])
		except Exception:
			log.debugWarning("discordAppAccess : focus non vérifié", exc_info=True)
			return False

	def script_echap(self, gesture):
		"""Échap : Phoenix ne ferme une boîte de dialogue (boîte de réception, paramètres...) que si le focus est
		dedans ; en mode navigation il est souvent resté ailleurs (liste des serveurs), Échap ne fermait rien
		(joueur, 15/12). Le focus va d'abord dans la boîte, puis Échap part. En mode formulaire : comme NVDA."""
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
				decalages = self._decalagesDe(api.getFocusObject())
				if decalages is None or pagePhoenix.dansUneBoite(self._page, decalages[0]):
					gesture.send()
					return
				position = decalages[0]
			fiche = pagePhoenix.ficheAFocaliserPourEchap(self._page, position)
			cible = self._objetDeFiche(fiche) if fiche is not None else None
		except Exception:
			log.debugWarning("discordAppAccess : boîte de dialogue introuvable pour Échap", exc_info=True)
			cible = None
		if cible is None:
			gesture.send()
			return
		try:
			cible.setFocus()
		except Exception:
			log.debugWarning("discordAppAccess : focus impossible avant Échap", exc_info=True)
		core.callLater(DELAI_ENTREE, gesture.send)

	def _dansLaZoneDEcriture(self):
		try:
			focus = api.getFocusObject()
			if getattr(focus, "role", None) != controlTypes.Role.EDITABLETEXT:
				return False
			decalages = self._decalagesDe(focus)
			return decalages is not None and not pagePhoenix.dansUneBoite(self._page, decalages[0])
		except Exception:
			log.debugWarning("discordAppAccess : zone d'écriture non vérifiée", exc_info=True)
			return False

	def _envoyerEntree(self):
		import keyboardHandler
		try:
			keyboardHandler.KeyboardInputGesture.fromName("enter").send()
		except Exception:
			log.debugWarning("discordAppAccess : Entrée non envoyée", exc_info=True)

	def getAlternativeScript(self, gesture, script):
		self._derniereTouche = time.monotonic()
		if not self.passThrough and script is not None:
			self._derniereToucheDeNavigation = self._derniereTouche
		if self.passThrough:
			# Mode formulaire (zone d'écriture) : la page ne sert pas. NVDA appelle cette fonction sur le fil du
			# clavier avant de laisser passer la touche : une relecture ici retardait chaque lettre dans Discord
			# (latence en écrivant, joueur, 15/12). La relecture régulière suffit.
			return super().getAlternativeScript(gesture, script)
		try:
			if self._salonChange():
				self._relireApresChangement()
			elif (
				time.monotonic() - getattr(self, "_derniereLecture", 0) > AGE_MAX_AVANT_TOUCHE
				and not self._lectureContinue()
			):
				if self._relireSiBesoin(AGE_MAX_COMPLET_AVANT_TOUCHE):
					braille.handler.handleUpdate(self)
		except Exception:
			log.debugWarning("discordAppAccess : relecture impossible", exc_info=True)
		return super().getAlternativeScript(gesture, script)

	def texteDuRapport(self):
		"""La page lue par NVDA et l'arbre de Phoenix d'où elle vient, relus à l'instant."""
		self._relire()
		return "\n".join([
			"Page du mode navigation (curseur au caractère %d) :" % self._selection[0],
			pagePhoenix.decrirePage(self._page, True),
			"",
			"Arbre de Phoenix vu par NVDA :",
		] + pagePhoenix.decrireArbre(self._racine)) + "\n"

	def casesACocher(self):
		"""Les cases à cocher (micro, son) lues à l'instant."""
		if self._relire():
			braille.handler.handleUpdate(self)
		return pagePhoenix.casesACocher(self._page)

	# Correspondance page <-> objets NVDA.

	def _objetDeFiche(self, fiche):
		cle = id(fiche)
		obj = self._objets.get(cle)
		if obj is None and fiche.noeud.element is not None:
			from NVDAObjects.UIA import UIA
			try:
				obj = UIA(windowHandle=self.rootNVDAObject.windowHandle, UIAElement=fiche.noeud.element)
			except Exception:
				log.debugWarning("discordAppAccess : objet introuvable", exc_info=True)
				obj = None
			self._objets[cle] = obj
		return obj

	def _objetA(self, decalage):
		for fiche in self._page.fichesContenant(decalage):
			obj = self._objetDeFiche(fiche)
			if obj is not None:
				return obj
		return self.rootNVDAObject

	def _decalagesDe(self, obj, relire=True):
		if obj == self.rootNVDAObject:
			return 0, len(self._page.texte)
		courant = obj
		for _ in range(8):
			rid = ridDe(courant)
			fiche = self._page.parRid.get(rid) if rid else None
			if fiche is not None and fiche.fin > fiche.debut:
				return fiche.debut, fiche.fin
			courant = getattr(courant, "parent", None)
			if courant is None or courant == self.rootNVDAObject:
				break
		if relire:
			# Élément apparu depuis la dernière lecture (menu, fenêtre de profil) : on relit tout.
			self._relire()
			return self._decalagesDe(obj, relire=False)
		raise LookupError

	# Touches rapides et liste des éléments.

	def _iterNodesByType(self, nodeType, direction="next", pos=None):
		decalage = pos._startOffset if pos is not None else None
		for fiche in pagePhoenix.fichesDuType(self._page, nodeType, direction, decalage):
			yield ElementRapide(nodeType, self, fiche)

	def script_refreshBuffer(self, gesture):
		self._relire()
		braille.handler.handleUpdate(self)
		import ui
		# Translators: the Discord Phoenix page was read again.
		ui.message(_("Refreshed"))

	__gestures = {
		"kb:NVDA+f5": "refreshBuffer",
		"kb:escape": "echap",
		"kb:control+end": "finDePage",
	}

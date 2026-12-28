# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : le mode navigation de Phoenix, comme sur une page web.

Phoenix n'a pas de document : l'extension en fabrique un. DocumentPhoenix assemble les pièces :
- _discordPhoenixLecture : lecture de la fenêtre par UIAutomation (arbre complet, sonde légère) ;
- _discordPhoenixPage : la page écrite à partir de l'arbre (pur Python, essayée sans NVDA), faite des
  Noeud, Fiche et Page de _discordPhoenixStructure ;
- _discordPhoenixReperes : ce qu'on cherche dans la page (liste des messages, serveurs, touches rapides) ;
- _discordPhoenixZones : l'arbre par zones, pour ne relire que ce qui a changé ;
- _discordPhoenixSurveillance : quand relire (minuteur, touches, changement de salon ou de nom) ;
- _discordPhoenixDefilement : listes qui se chargent en défilant (anciens messages, membres) ;
- _discordPhoenixActions : Entrée, Échap et focus quand Phoenix ne réagit pas comme une page web ;
- _discordPhoenixConversation : messages qui arrivent, derniers messages, qui écrit, sans quitter sa place ;
- _discordPhoenixTexte : le texte à décalages que NVDA lit (flèches, touches rapides, NVDA+F7).
Ici : ce qui lie ces pièces à NVDA (vie du document, touches, objets NVDA de la page).
Les touches de toutes les pièces sont dans __gestures, ici : NVDA ne lit qu'une table par classe.
"""

import bisect
import builtins
import time

import addonHandler
import braille
import browseMode
import controlTypes
import queueHandler
import textInfos
import textInfos.offsets
import winUser
from logHandler import log

from . import _discordPhoenixPage as pagePhoenix
from . import _discordPhoenixReperes as reperes
from ._discordCommun import avertir
from ._discordPhoenixActions import Actions
from ._discordPhoenixConversation import Conversation
from ._discordPhoenixDefilement import Defilement
from ._discordPhoenixLecture import ridDe
from ._discordPhoenixSurveillance import AGE_MAX_AVANT_TOUCHE, AGE_MAX_COMPLET_AVANT_TOUCHE, Surveillance
from ._discordPhoenixSurvol import Survol
from ._discordPhoenixTexte import ElementRapide, TextePhoenix

addonHandler.initTranslation()

Role = controlTypes.Role

# Focus sur un élément qui n'est pas dans la page : au plus tant de niveaux remontés pour trouver ce qui le contient.
NIVEAUX_AUTOUR = 8
# Focus sur un volet ou une liste (toute la fenêtre, tous les messages) : NVDA en dit le nom, il ne lit pas tout son
# contenu et le curseur ne bouge pas. De même pour un groupe sans nom (la partie qui défile).
ROLES_DE_VOLET = {Role.PANE, Role.DOCUMENT, Role.LIST, Role.TREEVIEW}
# Élément cherché en vain après une relecture : pas de nouvelle relecture pour lui pendant ce temps (secondes).
DUREE_ABSENT = 2.0


def sansEffetDansDiscord(gesture):
	"""Vrai pour une touche qui ne lit ni ne change rien dans Discord : Ctrl ou Maj seule (faire taire la voix), commande de
	NVDA (NVDA+T). Elle n'empêche pas le focus d'aller dans le champ d'un salon qui vient de s'ouvrir."""
	try:
		return bool(gesture.isModifier or "NVDA" in gesture.modifierNames)
	except Exception:
		return False


# Conversation d'abord : elle complète ce que Surveillance fait à chaque nouvelle page et à chaque réveil.
class DocumentPhoenix(
		Conversation, Surveillance, Defilement, Survol, Actions, browseMode.BrowseModeDocumentTreeInterceptor):
	TextInfo = TextePhoenix
	# NVDA gère lui-même le curseur : chaque focus le déplace.
	_focusEventMustUpdateCaretPosition = True

	def __init__(self, rootNVDAObject):
		self._page = pagePhoenix.Page()
		self._selection = (0, 0)
		self._objets = {}
		self._minuteur = None
		self._requete = None
		super().__init__(rootNVDAObject)
		# Le salon déjà ouvert : ce n'est pas un changement de salon.
		self._titre = self._titreDeFenetre()
		try:
			self._relire()
		except Exception:
			# Page vide en attendant : sans ce rattrapage, le document n'était pas créé et l'erreur revenait à
			# chaque focus (audit 1.3.4). Le minuteur relira.
			log.warning("discordAppAccess : première lecture impossible", exc_info=True)
		self._programmer()

	def _get_isAlive(self):
		# Après terminate, les minuteurs encore en route (défilement, Entrée, relectures) s'arrêtent d'eux-mêmes :
		# tous testent isAlive (audit 1.3.4 : ils continuaient après NVDA+ctrl+F3, la fenêtre existant encore).
		if getattr(self, "_termine", False):
			return False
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
		self._termine = True
		for nom in ("_minuteur", "_minuteurNom", "_minuteurChangement", "_minuteurSurvol"):
			minuteur = getattr(self, nom, None)
			if minuteur is not None:
				minuteur.Stop()
				setattr(self, nom, None)
		super().terminate()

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

	def _set_selection(self, info, reason=controlTypes.OutputReason.CARET):
		"""À chaque flèche, NVDA demande à Discord si l'élément du curseur prend le focus. Discord figé : seule la place
		change, la ligne est lue dans la page (relecture du 27/12 : NVDA attendait avec lui)."""
		if self._discordRepond():
			super()._set_selection(info, reason=reason)
		else:
			import cursorManager
			cursorManager.CursorManager._set_selection(self, info)

	def getAlternativeScript(self, gesture, script):
		self._derniereTouche = time.monotonic()
		if not sansEffetDansDiscord(gesture):
			self._derniereToucheVoulue = self._derniereTouche
		if not self.passThrough and script is not None:
			self._derniereToucheDeNavigation = self._derniereTouche
		if self.passThrough:
			# Mode formulaire (zone d'écriture) : la page ne sert pas. La relecture régulière suffit.
			return super().getAlternativeScript(gesture, script)
		script = super().getAlternativeScript(gesture, script)
		# Une seule en file à la fois (touche tenue) ; au-delà d'une seconde, on n'attend plus celle d'avant.
		if script is not None and self._derniereTouche - getattr(self, "_avantToucheEnFile", 0) > 1.0:
			# NVDA appelle cette fonction sur le fil du crochet clavier (audit 1.3.4) : aucune lecture de Discord
			# ici (touche retardée, deux lectures UIA en même temps, minuteurs wx refusés hors du fil principal).
			# La relecture est mise dans la file des événements : NVDA y met le script juste après, elle passe
			# donc avant lui, sur le fil principal, et le script garde son identité (touche pressée deux fois).
			self._avantToucheEnFile = self._derniereTouche
			queueHandler.queueFunction(queueHandler.eventQueue, self._avantTouche)
		return script

	def _avantTouche(self):
		"""Sur le fil principal, juste avant le script d'une touche du mode navigation : relire si la page est
		vieille ou si le salon a changé."""
		self._avantToucheEnFile = 0
		if self.passThrough:
			return
		try:
			if not self._discordRepond():
				# Discord figé : la touche agit sur la page déjà lue, sans attendre Discord (150 ms au plus).
				pass
			elif self._salonChange():
				self._relireApresChangement()
			elif (
				(self._champChange or time.monotonic() - getattr(self, "_derniereLecture", 0) > AGE_MAX_AVANT_TOUCHE)
				and not self._lectureContinue()
			):
				if self._relireSiBesoin(AGE_MAX_COMPLET_AVANT_TOUCHE):
					braille.handler.handleUpdate(self)
		except Exception:
			avertir("discordAppAccess : relecture impossible")

	# L'arbre de Phoenix dont vient la page ; None tant qu'aucune lecture n'a réussi.
	_racine = None

	def texteDuRapport(self):
		"""La page lue par NVDA et l'arbre de Phoenix d'où elle vient, relus à l'instant."""
		from ._discordCommun import masquer
		try:
			self._relire()
		except Exception:
			# Un rapport sert surtout quand quelque chose ne va pas : la page déjà lue (relecture du 27/12).
			log.debugWarning("discordAppAccess : page non relue pour le rapport", exc_info=True)
		if self._racine is None:
			# Aucune lecture n'a encore réussi : le rapport doit quand même s'écrire (audit 1.4.2).
			return "Page du mode navigation : pas encore lue.\n"
		# Textes de Discord masqués : rien de personnel dans un rapport (demande du joueur, 16/12). La place du curseur
		# est donnée par la ligne : le masquage change la longueur des textes.
		return "\n".join([
			"Page du mode navigation (curseur à la ligne %d) :" % bisect.bisect_right(
				self._page.debutsDeLigne, self._selection[0]),
			reperes.decrirePage(self._page, True, masquer),
			"",
			"Arbre de Phoenix vu par NVDA :",
		] + reperes.decrireArbre(self._racine, masque=masquer)) + "\n"

	def casesACocher(self):
		"""Les cases à cocher (micro, son) lues à l'instant."""
		if self._relire():
			braille.handler.handleUpdate(self)
		return reperes.casesACocher(self._page)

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

	def _ficheDe(self, obj):
		"""La fiche de l'élément lui-même dans la page lue, None s'il n'y est pas ou s'il n'y a rien écrit."""
		rid = ridDe(obj)
		fiche = self._page.parRid.get(rid) if rid else None
		return fiche if fiche is not None and fiche.fin > fiche.debut else None

	def _ficheAutour(self, obj):
		"""La fiche de l'élément qui contient obj, seulement si elle tient sur une ligne (bouton, lien, carte)."""
		for _ in range(NIVEAUX_AUTOUR):
			obj = getattr(obj, "parent", None)
			if obj is None or obj == self.rootNVDAObject:
				return None
			fiche = self._ficheDe(obj)
			if fiche is not None:
				return fiche if self._surUneLigne(fiche) else None
		return None

	def _decalagesDe(self, obj):
		"""La place d'un objet NVDA dans la page. LookupError s'il n'y est pas : NVDA dit alors l'objet seul, et le
		curseur ne bouge pas (event_gainFocus)."""
		if obj == self.rootNVDAObject:
			return 0, len(self._page.texte)
		fiche = self._ficheDe(obj)
		if fiche is None:
			# Élément apparu depuis la dernière lecture (salon ouvert, menu, fenêtre de profil) : relire d'abord,
			# chercher autour ensuite. Dans l'autre ordre, après Entrée sur un serveur, la zone pour écrire du
			# nouveau salon n'était pas dans l'ancienne page : NVDA prenait ce qui l'entoure, toute la fenêtre, et
			# lisait la page d'avant en entier (essai du 26/12 : 8671 caractères).
			if self._relireUtilePour(obj):
				self._relire("absent")
				fiche = self._ficheDe(obj)
			fiche = fiche or self._ficheAutour(obj)
		if fiche is None or (not self._surUneLigne(fiche) and (
				fiche.noeud.role in ROLES_DE_VOLET or fiche.noeud.role == Role.GROUPING and not fiche.noeud.nom)):
			raise LookupError
		return fiche.debut, fiche.fin

	def curseurSurLeFocus(self, obj):
		"""Page faite en cours de route (NVDA+alt+n) : le curseur sur cet élément, s'il est dans la page. Rien n'est lu.
		NVDA n'annonce l'entrée dans une page qu'en y arrivant ; ici on y est déjà. Sans cette marque, la page restait « jamais
		entrée » : la touche Applications relisait tout le message avant le menu, et un retour par Alt+Tab lançait une lecture
		continue (relecture du 27/12)."""
		self._hadFirstGainFocus = True
		fiche = self._ficheDe(obj)
		if fiche is not None:
			self._selection = (fiche.debut, fiche.debut)

	def _relireUtilePour(self, obj):
		"""Faux si relire toute la page (0,1 à 0,3 s) ne sert à rien pour cet élément absent : un volet, dont NVDA ne
		dit que le nom, ou un élément qu'une relecture vient de ne pas trouver. NVDA demande plusieurs fois la place
		de chaque focus, et Phoenix en met souvent sur un volet (26/12 : 20 en 5 minutes, Discord semblait ramer)."""
		if getattr(obj, "role", None) in ROLES_DE_VOLET | {Role.LANDMARK, Role.REGION}:
			return False
		rid, maintenant = ridDe(obj), time.monotonic()
		absent, depuis = getattr(self, "_absent", (None, 0))
		if rid is not None and rid == absent and maintenant - depuis < DUREE_ABSENT:
			return False
		self._absent = (rid, maintenant)
		return True

	def _surUneLigne(self, fiche):
		return self._page.ligneDe(fiche.debut) == self._page.ligneDe(fiche.fin - 1)

	def _allerEtLire(self, decalage):
		"""Curseur à ce décalage, et sa ligne lue comme après une flèche."""
		import speech
		self._selection = (decalage, decalage)
		info = self.makeTextInfo(textInfos.offsets.Offsets(decalage, decalage))
		info.expand(textInfos.UNIT_LINE)
		speech.speakTextInfo(info, unit=textInfos.UNIT_LINE, reason=controlTypes.OutputReason.CARET)
		braille.handler.handleUpdate(self)

	# Touches rapides et liste des éléments.

	def _iterNodesByType(self, nodeType, direction="next", pos=None):
		decalage = pos._startOffset if pos is not None else None
		for fiche in reperes.fichesDuType(self._page, nodeType, direction, decalage):
			yield ElementRapide(nodeType, self, fiche)

	def script_refreshBuffer(self, gesture):
		self._relire()
		braille.handler.handleUpdate(self)
		import ui
		# Translators: the Discord Phoenix page was read again.
		ui.message(_("Refreshed"))

	# Aide de saisie (audit 1.3.4 : NVDA+F5 sans description). Phrase et traduction de NVDA lui-même (le « _ »
	# de NVDA, pas celui de l'extension), comme sur une page web.
	# getattr : traductions.py --verifier ne la prend pas pour une phrase de l'extension à traduire.
	script_refreshBuffer.__doc__ = getattr(builtins, "_")("Refreshes the document content")

	__gestures = {
		"kb:NVDA+f5": "refreshBuffer",
		"kb:escape": "echap",
		"kb:control+end": "finDePage",
	}

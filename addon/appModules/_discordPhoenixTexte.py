# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : le texte de la page tel que NVDA le lit.

TextePhoenix fait de la page (_discordPhoenixPage.Page) un texte à décalages pour le mode navigation ;
ElementRapide sert aux touches rapides et à la liste des éléments (NVDA+F7).
"""

import addonHandler
import browseMode
import controlTypes
import textInfos
import textInfos.offsets

addonHandler.initTranslation()

# Cases et interrupteurs : leur texte est dans la page, pas dans leur nom.
ROLES_A_CASE = (controlTypes.Role.CHECKBOX, controlTypes.Role.SWITCH, controlTypes.Role.RADIOBUTTON)


class ChampArborescence(textInfos.ControlField):
	"""La liste des serveurs. NVDA redit le rôle d'une arborescence à chaque ligne, comme celui d'une case à cocher :
	« arborescence » avant chaque serveur (journal du 26/12). Ici comme une liste, en y entrant et en en sortant."""

	def getPresentationCategory(self, *args, **kwargs):
		return self.PRESCAT_CONTAINER


def champPourNVDA(valeurs):
	arborescence = valeurs.get("role") == controlTypes.Role.TREEVIEW
	return (ChampArborescence if arborescence else textInfos.ControlField)(valeurs)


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
		self.obj._survoler(offset)

	def _getSelectionOffsets(self):
		return self.obj._selection

	def _setSelectionOffsets(self, start, end):
		self.obj._selection = (start, end)
		self.obj._curseurPose(start)
		self.obj._survoler(start)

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
				sortie.append(textInfos.FieldCommand("controlStart", champPourNVDA(element[1])))
			else:
				sortie.append(textInfos.FieldCommand("controlEnd", None))
		return sortie


class ElementRapide(browseMode.TextInfoQuickNavItem):
	def __init__(self, itemType, document, fiche):
		self.fiche = fiche
		self._pageLue = document._page
		info = document.makeTextInfo(textInfos.offsets.Offsets(fiche.debut, fiche.fin))
		super().__init__(itemType, document, info)

	def _dansLaPage(self):
		"""Retrouve l'élément si la page a été relue depuis (NVDA+F7 resté ouvert, un message arrivé) : sa place a changé, et
		l'action partait sur un autre (audit 1.4.2). Faux s'il n'est plus dans la page."""
		page = self.document._page
		if page is self._pageLue:
			return True
		noeud, champ = self.fiche.noeud, self.fiche.champ or {}
		fiches = [f for f in page.fiches if f.noeud is noeud or (noeud.rid is not None and f.noeud.rid == noeud.rid)]
		if not fiches:
			return False
		# Un titre et le bouton qu'il contient ont le même élément de Discord : celui du même rôle d'abord.
		fiche = next((f for f in fiches if (f.champ or {}).get("role") == champ.get("role")), fiches[0])
		self.fiche, self._pageLue = fiche, page
		self.textInfo = self.document.makeTextInfo(textInfos.offsets.Offsets(fiche.debut, fiche.fin))
		return True

	_absenceDite = False

	def _direAbsent(self):
		"""Une seule fois : NVDA dit l'élément, puis y va."""
		if self._absenceDite:
			return
		self._absenceDite = True
		import ui
		# Translators: the item chosen in the elements list (NVDA+F7) disappeared from Discord meanwhile.
		ui.message(_("Element no longer in the page"))

	def report(self, readUnit=None):
		if not self._dansLaPage():
			self._direAbsent()
			return
		super().report(readUnit=readUnit)

	def activate(self):
		if not self._dansLaPage():
			self._direAbsent()
			return
		super().activate()

	@property
	def obj(self):
		# Jamais None : NVDA lit obj.role (F, Entrée). Le bouton des messages récents, ajouté par l'extension, n'a
		# pas d'élément dans Discord : la racine tient lieu d'objet (NVDA ne lui donne pas le focus).
		obj = self.document._objetDeFiche(self.fiche)
		return obj if obj is not None else self.document.rootNVDAObject

	def isChild(self, parent):
		if self.itemType == "heading":
			# Les titres se suivent sans se contenir : seul leur niveau les range, comme sur une page web (audit 1.4.2 : liste
			# plate dans NVDA+F7).
			niveau, niveauDuParent = ((element.fiche.champ or {}).get("level") for element in (self, parent))
			return bool(niveau and niveauDuParent and niveau > niveauDuParent)
		return super().isChild(parent)

	def moveTo(self):
		if not self._dansLaPage():
			self._direAbsent()
			return
		if self.document.passThrough and self.document._objetDeFiche(self.fiche) is None:
			# Bouton ajouté par l'extension, en mode formulaire : NVDA donnerait le focus à la racine (relecture du
			# 16/12). Retour au mode navigation, curseur sur le bouton.
			self.document.passThrough = False
			browseMode.reportPassThrough(self.document)
			info = self.textInfo.copy()
			info.collapse()
			self.document._set_selection(info, reason=controlTypes.OutputReason.QUICKNAV)
			return
		super().moveTo()

	@property
	def label(self):
		champ = self.fiche.champ or {}
		if self.itemType != "formField" or champ.get("name") or champ.get("role") not in ROLES_A_CASE:
			return self._getLabelForProperties(lambda propriete: champ.get(propriete))
		# Case ou interrupteur : son texte est dans la page, pas dans « name ». NVDA+F7 disait « Sans étiquette ;
		# interrupteur ; activé ; Rendre muet » (audit 1.3.4) : le texte sert de nom, sans être répété à la fin.
		contenu = self.textInfo.text.strip()
		label = self._getLabelForProperties(lambda propriete: contenu if propriete == "name" else champ.get(propriete))
		fin = "; " + contenu
		return label[:-len(fin)] if contenu and label.endswith(fin) else label


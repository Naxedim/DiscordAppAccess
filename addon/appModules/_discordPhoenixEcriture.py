# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : zone d'écriture, correcteur et clic droit.

Phoenix ne signale ni les fautes d'orthographe ni la sélection à temps : la zone d'écriture a sa classe
(ZoneDEcriturePhoenix) qui marque les fautes trouvées par le correcteur de Windows (_discordPhoenixCorrecteur)
et relit la sélection. Ici aussi : où faire le clic droit (curseur d'écriture, élément d'une liste).
"""

import importlib
import os

import addonHandler
import api
import controlTypes
import core
from logHandler import log
from NVDAObjects import NVDAObject

from appModules._discordCommun import CRANS_PAR_MESSAGE, PIXELS_PAR_CRAN, _lire, repond
from appModules._discordPhoenixObjets import estRacinePhoenix
from appModules._discordReglages import CLE_LANGUE, reglage

addonHandler.initTranslation()

Role = controlTypes.Role

# Clic droit sur un élément hors de la partie visible : essais, et pause (ms) entre deux (Phoenix défile en 200 ms).
ESSAIS_VISIBLE = 5
DELAI_APRES_DEFILEMENT = 250
# Types UIA des parties qui défilent : listes (messages, amis, membres) et arborescence des serveurs. Leur place à
# l'écran est celle de leur partie visible ; celle de leurs éléments peut être au-dessus ou en dessous.
TYPES_QUI_DEFILENT = (50008, 50023)
# Un clic droit au milieu de l'un d'eux tombe sur autre chose : ils n'ont pas de menu à eux.
ROLES_SANS_MENU = {Role.WINDOW, Role.DIALOG, Role.PANE, Role.DOCUMENT, Role.LIST, Role.TREEVIEW}


def sansMenu(obj, fenetre):
	"""Vrai si obj est la fenêtre de Discord, un volet, une liste, un groupe sans nom. C'est ce que NVDA rend pour un
	texte qui n'est dans aucun élément focalisable (titre du salon, date) : le clic droit tombait au milieu de la
	fenêtre et ouvrait le menu du message qui s'y trouvait (essai du 26/12)."""
	role = _lire(obj, "role")
	return obj == fenetre or role in ROLES_SANS_MENU or (
		role == Role.GROUPING and not (_lire(obj, "name") or "").strip())


def listeQuiContient(element, profondeur=12):
	"""La liste ou l'arborescence UIA qui contient l'élément (messages, amis, membres, serveurs), ou None."""
	import UIAHandler
	marcheur = UIAHandler.handler.clientObject.RawViewWalker
	parent = marcheur.GetParentElement(element)
	for _ in range(profondeur):
		# En haut de l'arbre : un pointeur nul, faux mais pas None (journal du 26/12 : « NULL COM pointer access »).
		if not parent:
			return None
		if parent.CurrentControlType in TYPES_QUI_DEFILENT:
			return parent
		parent = marcheur.GetParentElement(parent)
	return None


def cransVers(lieu, vue):
	"""Les crans de molette (positifs vers le haut) qui amènent l'élément au milieu de la partie visible."""
	distance = (vue[1] + vue[3] - lieu[1] - lieu[3]) // 2
	crans = max(1, min(CRANS_PAR_MESSAGE, abs(distance) // PIXELS_PAR_CRAN))
	return crans if distance > 0 else -crans


def centreDe(obj):
	"""Le milieu de l'élément à l'écran, ou None s'il n'est pas visible dans sa fenêtre."""
	lieu = _lire(obj, "location")
	if not lieu or lieu[2] <= 0 or lieu[3] <= 0:
		return None
	x, y = lieu[0] + lieu[2] // 2, lieu[1] + lieu[3] // 2
	racine = _lire(api.getForegroundObject(), "location")
	if racine and not (racine[0] <= x < racine[0] + racine[2] and racine[1] <= y < racine[1] + racine[3]):
		return None
	return x, y


def positionDuCurseurDEcriture(obj):
	"""Dans une zone d'édition : le milieu du caractère où se trouve le curseur d'écriture (celui d'avant s'il
	est en fin de mot), pour que le clic droit vise le mot du correcteur. None ailleurs ou si illisible."""
	if _lire(obj, "role") != Role.EDITABLETEXT:
		return None
	import textInfos
	try:
		info = obj.makeTextInfo(textInfos.POSITION_CARET)
		info.expand(textInfos.UNIT_CHARACTER)
		if not (info.text or "").strip():
			info = obj.makeTextInfo(textInfos.POSITION_CARET)
			if info.move(textInfos.UNIT_CHARACTER, -1):
				info.expand(textInfos.UNIT_CHARACTER)
		rects = list(info.boundingRects or ())
	except Exception:
		log.debugWarning("discordAppAccess : curseur d'écriture introuvable", exc_info=True)
		return None
	if not rects:
		return None
	gauche, haut, largeur, hauteur = rects[0][:4]
	return gauche + largeur // 2, haut + hauteur // 2


def moduleCorrecteur():
	return importlib.import_module("appModules._discordPhoenixCorrecteur")


_correcteurs = {}


def correcteur():
	"""Le correcteur de Windows dans la langue choisie dans les paramètres, sinon celle de NVDA, sinon celle de Windows.
	None si Windows n'a de dictionnaire pour aucune."""
	import languageHandler
	module = moduleCorrecteur()
	langues = tuple(module.langues(languageHandler.getLanguage(), module.langueDeWindows(), reglage(CLE_LANGUE)))
	if langues not in _correcteurs:
		try:
			_correcteurs[langues] = module.Correcteur(langues)
			log.info("discordAppAccess : correcteur de Windows, langue %s" % _correcteurs[langues].langue)
		except Exception:
			log.warning("discordAppAccess : correcteur de Windows indisponible pour %r" % (langues,), exc_info=True)
			_correcteurs[langues] = None
	return _correcteurs[langues]


def texteEtCurseur(obj):
	"""(texte de la zone d'écriture, position du curseur d'écriture), ou None."""
	if _lire(obj, "role") != Role.EDITABLETEXT:
		return None
	import textInfos
	try:
		texte = obj.makeTextInfo(textInfos.POSITION_ALL).text or ""
		avant = obj.makeTextInfo(textInfos.POSITION_ALL)
		avant.setEndPoint(obj.makeTextInfo(textInfos.POSITION_CARET), "endToStart")
		return texte, len(avant.text or "")
	except Exception:
		log.debugWarning("discordAppAccess : texte de la zone d'écriture illisible", exc_info=True)
		return None


def motFautif(obj, verificateur, avantLeCurseur=False):
	"""Le mot du curseur d'écriture s'il est faux : (texte, curseur, début, fin), sinon None.
	avantLeCurseur : le mot qui finit juste avant le caractère qu'on vient de taper.
	Rien dans une recherche : on y tape des noms et des filtres, pas des phrases."""
	if isinstance(obj, ChampDeRecherchePhoenix):
		return None
	lu = texteEtCurseur(obj)
	if lu is None:
		return None
	texte, curseur = lu
	bornes = moduleCorrecteur().motAutour(texte, curseur - 1 if avantLeCurseur else curseur)
	if bornes is None or not verificateur.fautes(texte[bornes[0]:bornes[1]]):
		return None
	return texte, curseur, bornes[0], bornes[1]


_fautesConnues = {}


def fautesDuTexte(verificateur, texte):
	"""Les fautes du texte entier, gardées pour le dernier texte lu (chaque lecture de NVDA en redemande)."""
	cle = (verificateur.langue, texte)
	if cle not in _fautesConnues:
		_fautesConnues.clear()
		_fautesConnues[cle] = verificateur.fautes(texte)
	return _fautesConnues[cle]


def marquerFautes(champs, debut, fautes):
	"""Marque les mots faux dans un texte lu par NVDA (getTextWithFields), comme le fait Chrome : un changement
	de format « invalid-spelling » avant le mot, l'ancien format après. NVDA dit alors chaque faute selon son
	réglage (son ou parole), à la relecture par mot, ligne, tout lire. debut : position du texte lu dans la zone ;
	fautes : (début, longueur) dans la zone."""
	import textInfos
	zones = [(d, d + longueur) for d, longueur in fautes]
	resultat = []
	position = debut
	format = textInfos.FormatField()
	for champ in champs:
		if isinstance(champ, textInfos.FieldCommand):
			if champ.command == "formatChange" and champ.field is not None:
				format = champ.field
			resultat.append(champ)
			continue
		if not isinstance(champ, str) or not champ:
			resultat.append(champ)
			continue
		fin = position + len(champ)
		coupes = sorted({position, fin} | {b for zone in zones for b in zone if position < b < fin})
		for a, b in zip(coupes, coupes[1:]):
			morceau = champ[a - position:b - position]
			if any(d <= a and b <= f for d, f in zones):
				marque = textInfos.FormatField(format)
				marque["invalid-spelling"] = True
				resultat.append(textInfos.FieldCommand("formatChange", marque))
				resultat.append(morceau)
				resultat.append(textInfos.FieldCommand("formatChange", textInfos.FormatField(format)))
			else:
				resultat.append(morceau)
		position = fin
	return resultat


class TexteAvecFautes:
	"""Texte de la zone d'écriture de Phoenix, avec les fautes du correcteur de Windows marquées."""

	def getTextWithFields(self, formatConfig=None):
		champs = super().getTextWithFields(formatConfig)
		try:
			verificateur = correcteur()
			if verificateur is None:
				return champs
			import textInfos
			tout = self.obj.makeTextInfo(textInfos.POSITION_ALL)
			fautes = fautesDuTexte(verificateur, tout.text or "")
			if not fautes:
				return champs
			tout.setEndPoint(self, "endToStart")
			return marquerFautes(champs, len(tout.text or ""), fautes)
		except Exception:
			log.debugWarning("discordAppAccess : fautes non marquées", exc_info=True)
			return champs


_textesAvecFautes = {}


def texteAvecFautes(base):
	if base not in _textesAvecFautes:
		_textesAvecFautes[base] = type("TexteAvecFautes" + base.__name__, (TexteAvecFautes, base), {})
	return _textesAvecFautes[base]


def noterLEnvoi(zone):
	"""Entrée va envoyer ce message : si les nouveaux messages sont lus d'eux-mêmes, celui-là ne le sera pas."""
	document = _lire(zone, "treeInterceptor")
	try:
		if document is None or not document.litLesNouveaux() or not repond(_lire(zone, "windowHandle")):
			return
		import textInfos
		document.messageEnvoye(zone.makeTextInfo(textInfos.POSITION_ALL).text)
	except Exception:
		log.debugWarning("discordAppAccess : message envoyé non noté", exc_info=True)


class ZoneDEcriturePhoenix(NVDAObject):
	"""Zone d'écriture de Phoenix : NVDA y lit les fautes d'orthographe (Phoenix ne les signale pas)."""

	def _get_TextInfo(self):
		return texteAvecFautes(super()._get_TextInfo())

	def script_envoyer(self, gesture):
		# Entrée envoie le message : NVDA garde en mémoire le mot en cours de frappe (« émoussé », fin du message
		# envoyé) car Phoenix ne lui signale ni la touche Entrée comme caractère ni le texte vidé ; le mot suivant était
		# dit « émousséMais » (journal du 15/12). La mémoire est vidée.
		# Commentaires, pas docstring : NVDA la montrerait dans l'aide de saisie (audit 1.3.4).
		noterLEnvoi(self)
		gesture.send()
		viderMotTape()

	def script_selection(self, gesture):
		# Maj (et Ctrl+Maj) avec les flèches, Début, Fin : NVDA relit la sélection aussitôt la touche partie ; juste
		# après avoir tapé ou effacé, Phoenix ne l'a pas encore appliquée, la sélection paraît inchangée et NVDA se
		# taisait (journal du 15/12 : muet après la frappe, lu quand la zone était calme). On attend qu'elle change.
		global _numeroDeSelection
		import textInfos
		# Discord figé (audit 1.4.2) : la touche part, rien n'est lu, et c'est dit (relecture du 27/12 : muet).
		fige = not repond(_lire(self, "windowHandle"))
		try:
			avant = None if fige else self.makeTextInfo(textInfos.POSITION_SELECTION)
		except Exception:
			avant = None
		gesture.send()
		viderMotTape()
		if fige:
			import ui
			ui.message(_("Discord is not responding"))
		if avant is None:
			return
		_numeroDeSelection += 1
		core.callLater(DELAI_SELECTION, self._annoncerSelection, avant, ESSAIS_SELECTION, _numeroDeSelection)

	def _annoncerSelection(self, avant, essais, numero):
		if numero != _numeroDeSelection:
			# Une autre touche de sélection est partie : c'est elle qui annoncera.
			return
		if not repond(_lire(self, "windowHandle")):
			# Figé un instant : la sélection sera dite quand il répondra (relecture du 27/12 : jamais dite).
			if essais > 0:
				core.callLater(DELAI_SELECTION_FIGE, self._annoncerSelection, avant, essais - ESSAIS_SELECTION // 5, numero)
			return
		import textInfos
		try:
			apres = self.makeTextInfo(textInfos.POSITION_SELECTION)
			inchangee = memePlace(avant, apres)
		except Exception:
			log.debugWarning("discordAppAccess : sélection illisible", exc_info=True)
			return
		if inchangee:
			if essais > 0:
				core.callLater(DELAI_SELECTION, self._annoncerSelection, avant, essais - 1, numero)
			return
		import speech
		speech.speakSelectionChange(avant, apres)

	__gestures = {
		"kb:enter": "envoyer",
		"kb:numpadEnter": "envoyer",
		"kb:shift+leftArrow": "selection",
		"kb:shift+rightArrow": "selection",
		"kb:shift+upArrow": "selection",
		"kb:shift+downArrow": "selection",
		"kb:shift+home": "selection",
		"kb:shift+end": "selection",
		"kb:control+shift+leftArrow": "selection",
		"kb:control+shift+rightArrow": "selection",
		"kb:control+shift+home": "selection",
		"kb:control+shift+end": "selection",
	}


class ChampDeRecherchePhoenix(ZoneDEcriturePhoenix):
	"""Champ de recherche (serveur, Ctrl+K, émojis) : « édition », comme un champ où l'on écrit. Phoenix en fait une liste
	déroulante (joueur, 26/12 : « liste déroulante, développé »). Ses fautes d'orthographe ne sont pas signalées."""

	def _get_role(self):
		return Role.EDITABLETEXT

	def _get_states(self):
		return super().states - {controlTypes.State.COLLAPSED, controlTypes.State.EXPANDED}

	def _get_TextInfo(self):
		return super(ZoneDEcriturePhoenix, self)._get_TextInfo()


def estUnChampDeRecherche(obj):
	"""Vrai pour une liste déroulante où l'on écrit. Une liste de choix (paramètres) ne donne aucun texte à NVDA."""
	return _lire(obj, "role") == Role.COMBOBOX and _lire(obj, "UIATextPattern") is not None


# Sélection dans la zone d'écriture : relue toutes les DELAI_SELECTION ms jusqu'à ce qu'elle change, au plus
# ESSAIS_SELECTION fois (Phoenix applique la touche avec retard quand on vient de taper).
DELAI_SELECTION = 30
ESSAIS_SELECTION = 20
# Discord figé entre-temps : au plus 5 essais, espacés, chacun attendant déjà sa réponse 150 ms.
DELAI_SELECTION_FIGE = 500
_numeroDeSelection = 0


def memePlace(un, autre):
	return un.compareEndPoints(autre, "startToStart") == 0 and un.compareEndPoints(autre, "endToEnd") == 0


def viderMotTape():
	try:
		import speech
		speech.clearTypedWordBuffer()
	except Exception:
		log.debugWarning("discordAppAccess : mot tapé non effacé", exc_info=True)


def jouerSonDeFaute():
	"""Le son des fautes d'orthographe de NVDA."""
	import globalVars
	import nvwave
	try:
		nvwave.playWaveFile(os.path.join(globalVars.appDir, "waves", "textError.wav"))
	except Exception:
		log.debugWarning("discordAppAccess : son de faute impossible", exc_info=True)


def echoSeulementEnEdition():
	"""Vrai si NVDA dit les caractères tapés dans les zones d'édition seulement (réglage du clavier)."""
	try:
		import config
		valeur = config.conf["keyboard"]["speakTypedCharacters"]
		# Avant NVDA 2024 : vrai ou faux (vrai = partout, NVDA les dit déjà).
		return not isinstance(valeur, bool) and int(valeur) == 1
	except Exception:
		return False


def dansUneRecherche(obj, niveaux=5):
	"""Vrai pour une liste déroulante de Phoenix ou pour un résultat d'une fenêtre qui contient une recherche (Ctrl+K : le
	focus passe au premier résultat pendant la frappe). Pas pour le champ de recherche lui-même : c'est une zone d'édition,
	NVDA y dit les caractères. Seulement la structure : aucun texte de Discord."""
	role = _lire(obj, "role")
	if role == Role.COMBOBOX:
		return True
	if role != Role.LISTITEM:
		return False
	courant = obj
	for _ in range(niveaux):
		courant = _lire(courant, "parent")
		if courant is None:
			return False
		# Fenêtre de Phoenix : DIALOG pour NVDA (FenetreDePhoenix).
		if _lire(courant, "role") in (Role.WINDOW, Role.DIALOG):
			if estRacinePhoenix(courant):
				return False
			return any(
				isinstance(enfant, ChampDeRecherchePhoenix) or _lire(enfant, "role") == Role.COMBOBOX
				for enfant in (_lire(courant, "children") or ()))
	return False



# -*- coding: utf-8 -*-
"""Discord App Access, partie de la NOUVELLE application Discord, écrite en Rust (« Phoenix »).

Phoenix n'est plus un navigateur Chromium : sa fenêtre est de classe « Zed::Window » et parle à NVDA
par UIAutomation (bibliothèque AccessKit), sans IA2 ni mode navigation. Cette partie ne touche qu'aux
éléments de cette fenêtre (la page du mode navigation est dans _discordPhoenixPage.py et
_discordPhoenixDocument.py) ; l'ancienne application est dans _discordAncien.py.
"""

import importlib
import os

import addonHandler
import api
import appModuleHandler
import controlTypes
import core
import ui
from logHandler import log
from NVDAObjects import NVDAObject
from scriptHandler import script

from appModules._discordCommun import _lire, estPhoenix, messageDeMolette, posterMessages, tracer

addonHandler.initTranslation()

Role = controlTypes.Role

ROLES_BOUTON = {Role.BUTTON, Role.TOGGLEBUTTON}
# Millisecondes après ctrl+maj+M ou D : Discord change la case, on relit (deux essais si rien n'a encore changé).
DELAIS_BASCULE = (300, 700)

# Correcteur d'orthographe (Phoenix ne signale pas les fautes à NVDA) : vérification du mot tapé après ce délai
# (ms, le temps que Phoenix ait le caractère), et remplacement après la fermeture du menu.
DELAI_VERIFICATION = 60
DELAI_APRES_MENU = 250
# Menu ouvert : attente avant de mettre le focus sur sa première option (que NVDA ait dit « menu »).
DELAI_PREMIERE_OPTION = 50
# NVDA+alt+p : la fenêtre des détails de la voix s'ouvre en moins d'une seconde (essai du 15/12).
DELAI_PING = 200
ESSAIS_PING = 10
ROLES_OPTION_DE_MENU = {Role.MENUITEM, Role.CHECKMENUITEM, Role.RADIOMENUITEM, Role.CHECKBOX}
# Caractères qui font partie d'un mot : taper autre chose vérifie le mot qui précède.
LETTRES_DE_MOT = "'’-"

PROFONDEUR_MAX = 8
ELEMENTS_MAX = 400


def etiquetteSuivante(obj):
	"""Le texte qui suit un bouton sans nom (caméra, partage d'écran, activité), ou None."""
	suivant = _lire(obj, "next")
	if suivant is None or _lire(suivant, "role") != Role.STATICTEXT:
		return None
	return (_lire(suivant, "name") or "").strip() or None


class BoutonSansNom(NVDAObject):
	"""Phoenix laisse ces boutons sans nom ; leur phrase est dans le texte d'à côté."""

	def _get_name(self):
		nom = super().name
		if nom:
			return nom
		try:
			return etiquetteSuivante(self) or nom
		except Exception:
			log.debugWarning("discordAppAccess : nom du bouton illisible", exc_info=True)
			return nom


class FenetreDePhoenix(NVDAObject):
	"""Fenêtre dans la fenêtre de Phoenix (profil d'une personne, boîte de réception, paramètres) : une boîte de
	dialogue dans l'ancien Discord, annoncée « Profil de …, dialogue » en y entrant. Phoenix en fait un élément
	Window, que NVDA ne dit pas (15/12 : seulement « Envoyer un MP, bouton »)."""

	def _get_role(self):
		return Role.DIALOG


class InterrupteurPhoenix(NVDAObject):
	"""Micro et son : role="switch" dans la page web de l'ancien Discord, « interrupteur activé » avec NVDA."""

	def _get_role(self):
		return Role.SWITCH

	def _get_states(self):
		etats = set(super().states)
		active = bool(etats & {controlTypes.State.PRESSED, controlTypes.State.CHECKED})
		etats -= {controlTypes.State.PRESSED, controlTypes.State.CHECKED, controlTypes.State.CHECKABLE}
		if active:
			etats.add(controlTypes.State.ON)
		return etats


def optionsDuMenu(menu):
	"""Les options focalisables d'un menu, dans l'ordre ; une option qui contient un curseur (volume de
	l'utilisateur) compte par son curseur, seul à prendre le focus."""
	options = []
	for enfant in _lire(menu, "children") or ():
		etats = _lire(enfant, "states") or ()
		if controlTypes.State.FOCUSABLE in etats:
			options.append(enfant)
			continue
		for petit in _lire(enfant, "children") or ():
			if controlTypes.State.FOCUSABLE in (_lire(petit, "states") or ()):
				options.append(petit)
				break
	return options


class CaseDeMenuPhoenix(NVDAObject):
	"""Case dans un menu de la touche Applications (« Rendre muet » sur une personne). Comme dans la page web,
	un élément de menu à cocher. Phoenix y bloque les flèches (le focus ne bouge plus, vu le 14/12) : haut et bas
	passent à l'option voisine en lui donnant le focus, ce que Phoenix suit."""

	def _get_role(self):
		return Role.CHECKMENUITEM

	def _voisine(self, pas):
		menu = _lire(self, "parent")
		options = optionsDuMenu(menu) if menu is not None else []
		for rang, option in enumerate(options):
			if option == self:
				return options[(rang + pas) % len(options)]
		return None

	def _aller(self, gesture, pas):
		try:
			voisine = self._voisine(pas)
		except Exception:
			log.debugWarning("discordAppAccess : menu illisible", exc_info=True)
			voisine = None
		if voisine is None:
			gesture.send()
			return
		voisine.setFocus()

	def script_suivante(self, gesture):
		self._aller(gesture, 1)

	def script_precedente(self, gesture):
		self._aller(gesture, -1)

	def script_retour(self, gesture):
		"""Dans un sous-menu (« Rôles ») : retour à l'option dépliée du menu qui l'a ouvert."""
		try:
			option = optionQuiOuvre(_lire(self, "parent"))
		except Exception:
			log.debugWarning("discordAppAccess : menu illisible", exc_info=True)
			option = None
		if option is None:
			gesture.send()
			return
		option.setFocus()

	__gestures = {"kb:downArrow": "suivante", "kb:upArrow": "precedente", "kb:leftArrow": "retour"}


def optionQuiOuvre(sousMenu):
	"""L'option dépliée, du même nom, d'un autre menu ouvert : celle qui a ouvert ce sous-menu, ou None."""
	nom = _lire(sousMenu, "name")
	fenetre = _lire(sousMenu, "parent")
	if not nom or fenetre is None:
		return None
	for menu in _lire(fenetre, "children") or ():
		if menu == sousMenu or _lire(menu, "role") != Role.POPUPMENU:
			continue
		for option in _lire(menu, "children") or ():
			if _lire(option, "name") == nom and controlTypes.State.EXPANDED in (_lire(option, "states") or ()):
				return option
	return None


# Clic droit sur un élément d'une liste hors de sa partie visible : défilement vers lui, essais et pause.
ESSAIS_VISIBLE = 8
CRANS_VERS_ELEMENT = 2
DELAI_APRES_DEFILEMENT = 250
TYPE_LISTE_UIA = 50008


def listeQuiContient(element, profondeur=12):
	"""La liste UIA (amis, membres, MP) qui contient l'élément, ou None."""
	import UIAHandler
	marcheur = UIAHandler.handler.clientObject.RawViewWalker
	parent = marcheur.GetParentElement(element)
	for _ in range(profondeur):
		if parent is None:
			return None
		if parent.CurrentControlType == TYPE_LISTE_UIA:
			return parent
		parent = marcheur.GetParentElement(parent)
	return None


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
	"""Le correcteur de Windows dans la langue de l'utilisateur : celle de NVDA, sinon celle de Windows.
	None si Windows n'a de dictionnaire pour aucune des deux."""
	import languageHandler
	module = moduleCorrecteur()
	langues = tuple(module.langues(languageHandler.getLanguage(), module.langueDeWindows()))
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
	avantLeCurseur : le mot qui finit juste avant le caractère qu'on vient de taper."""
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


class ZoneDEcriturePhoenix(NVDAObject):
	"""Zone d'écriture de Phoenix : NVDA y lit les fautes d'orthographe (Phoenix ne les signale pas)."""

	def _get_TextInfo(self):
		return texteAvecFautes(super()._get_TextInfo())

	def script_envoyer(self, gesture):
		"""Entrée envoie le message : NVDA garde en mémoire le mot en cours de frappe (« émoussé », fin du message
		envoyé) car Phoenix ne lui signale ni la touche Entrée comme caractère ni le texte vidé ; le mot suivant était
		dit « émousséMais » (journal du 15/12). La mémoire est vidée."""
		gesture.send()
		viderMotTape()

	def script_selection(self, gesture):
		"""Maj (et Ctrl+Maj) avec les flèches, Début, Fin : NVDA relit la sélection aussitôt la touche partie ; juste
		après avoir tapé ou effacé, Phoenix ne l'a pas encore appliquée, la sélection paraît inchangée et NVDA se
		taisait (journal du 15/12 : muet après la frappe, lu quand la zone était calme). On attend qu'elle change."""
		global _numeroDeSelection
		import textInfos
		try:
			avant = self.makeTextInfo(textInfos.POSITION_SELECTION)
		except Exception:
			avant = None
		gesture.send()
		viderMotTape()
		if avant is None:
			return
		_numeroDeSelection += 1
		core.callLater(DELAI_SELECTION, self._annoncerSelection, avant, ESSAIS_SELECTION, _numeroDeSelection)

	def _annoncerSelection(self, avant, essais, numero):
		if numero != _numeroDeSelection:
			# Une autre touche de sélection est partie : c'est elle qui annoncera.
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


# Sélection dans la zone d'écriture : relue toutes les DELAI_SELECTION ms jusqu'à ce qu'elle change, au plus
# ESSAIS_SELECTION fois (Phoenix applique la touche avec retard quand on vient de taper).
DELAI_SELECTION = 30
ESSAIS_SELECTION = 20
_numeroDeSelection = 0


def memePlace(un, autre):
	return un.compareEndPoints(autre, "startToStart") == 0 and un.compareEndPoints(autre, "endToEnd") == 0


def viderMotTape():
	try:
		import speech
		speech.clearTypedWordBuffer()
	except Exception:
		log.debugWarning("discordAppAccess : mot tapé non effacé", exc_info=True)


def _enfantsUIA(marcheur, element):
	enfant = marcheur.GetFirstChildElement(element)
	while enfant:
		yield enfant
		enfant = marcheur.GetNextSiblingElement(enfant)


def _fenetresUIA(marcheur, racine):
	import UIAHandler
	return [e for e in _enfantsUIA(marcheur, racine) if e.CurrentControlType == UIAHandler.UIA_WindowControlTypeId]


def boutonDesDetailsDeLaVoix(marcheur, racine, profondeur=PROFONDEUR_MAX):
	"""Le bouton « Détails de la voix » du panneau du bas, ou None si l'on n'est pas en vocal. Structure seulement
	(relevé du 15/12) : le panneau est le groupe qui contient des interrupteurs (micro, son) ; en vocal, il contient
	aussi le lien du salon, et son premier bouton ouvre la fenêtre des détails de la connexion."""
	import UIAHandler
	pile = [(racine, 0)]
	while pile:
		element, niveau = pile.pop()
		enfants = list(_enfantsUIA(marcheur, element))
		types = [e.CurrentControlType for e in enfants]
		# Au moins deux interrupteurs (micro et son) : pas un message avec une réaction (bouton bascule seul).
		if element.CurrentControlType == UIAHandler.UIA_GroupControlTypeId and sum(
			1 for e, t in zip(enfants, types) if t == UIAHandler.UIA_ButtonControlTypeId
			and e.GetCurrentPropertyValue(UIAHandler.UIA_IsTogglePatternAvailablePropertyId)
		) >= 2:
			if UIAHandler.UIA_HyperlinkControlTypeId not in types:
				return None
			return enfants[types.index(UIAHandler.UIA_ButtonControlTypeId)]
		if niveau < profondeur:
			pile.extend((e, niveau + 1) for e in reversed(enfants))
	return None


def lignesDuPing(marcheur, fenetre):
	"""Les lignes de la connexion dans la fenêtre des détails : les textes simples de son document, sauf le premier
	(nom du serveur de voix) et ceux qui contiennent un lien (conseil de dépannage) ; les lignes sans chiffre
	(« Chiffré de bout en bout ») non plus."""
	import UIAHandler
	client = UIAHandler.handler.clientObject
	# FindAll plutôt que le parcours enfant par enfant : dans NVDA, ce parcours ne rendait aucun texte du document
	# (journal du 15/12) alors que de l'extérieur il en trouve huit.
	trouves = fenetre.FindAll(
		UIAHandler.TreeScope_Descendants,
		client.CreatePropertyCondition(UIAHandler.UIA_ControlTypePropertyId, UIAHandler.UIA_TextControlTypeId),
	)
	textes = []
	for numero in range(trouves.Length if trouves else 0):
		element = trouves.GetElement(numero)
		avecEnfant = bool(element.FindFirst(UIAHandler.TreeScope_Children, client.CreateTrueCondition()))
		textes.append((element.CurrentName or "", avecEnfant))
	log.info("discordAppAccess : ping, textes de la fenêtre %r" % textes)
	textes = [nom for nom, avecEnfant in textes if not avecEnfant]
	return [t.replace("\xa0", " ") for t in textes[1:] if any(c.isdigit() for c in t)]


def lirePing(fenetre):
	"""NVDA+alt+p : Phoenix ne montre le ping que dans la fenêtre « Détails de la voix » (l'ancien Discord le
	montrait dans le panneau du bas). Ouverte par Invoke (sans toucher au focus), lue, refermée par Invoke si elle
	était fermée (essais de l'assistant, 15/12)."""
	import UIAHandler
	client = UIAHandler.handler.clientObject
	marcheur = client.RawViewWalker
	racine = client.ElementFromHandle(fenetre)
	bouton = boutonDesDetailsDeLaVoix(marcheur, racine)
	if bouton is None:
		# Translators: the ping command was used while not connected to a voice channel.
		ui.message(_("Not connected to a voice channel"))
		return
	avant = len(_fenetresUIA(marcheur, racine))
	log.info("discordAppAccess : ping, racine %r, bouton %r, fenêtres avant %d" % (
		racine.CurrentName, bouton.CurrentName, avant))
	invoquer = lambda: bouton.GetCurrentPattern(UIAHandler.UIA_InvokePatternId).QueryInterface(
		UIAHandler.IUIAutomationInvokePattern).Invoke()
	if avant == 0:
		invoquer()

	def lire(essai=0):
		try:
			fenetres = _fenetresUIA(marcheur, racine)
			lignes = lignesDuPing(marcheur, fenetres[-1]) if fenetres else []
			# Journal (joueur, 15/12 : « Ping unavailable » alors que la fenêtre s'ouvre) : ce qui est vu.
			log.info("discordAppAccess : ping, essai %d, %d fenêtre(s), enfants %r, lignes %r" % (
				essai, len(fenetres),
				[(e.CurrentControlType, e.CurrentName) for e in _enfantsUIA(marcheur, fenetres[-1])] if fenetres else None,
				lignes))
			if not lignes and essai < ESSAIS_PING:
				core.callLater(DELAI_PING, lire, essai + 1)
				return
			if lignes:
				ui.message(", ".join(lignes))
			else:
				ui.message(_("Ping unavailable"))
			if avant == 0 and fenetres:
				invoquer()
		except Exception:
			log.warning("discordAppAccess : ping illisible", exc_info=True)
			ui.message(_("Ping unavailable"))

	core.callLater(DELAI_PING, lire)


def ouvrirServeur(fenetre, rang):
	"""Ouvre l'élément de ce rang (0 = « Messages privés ») du premier niveau de la liste des serveurs de la fenêtre
	de Phoenix, par la sélection UIA (Phoenix ouvre le serveur sélectionné, essai du 15/12 ; pas de touche
	envoyée : Ctrl est encore tenu). Lu directement dans la fenêtre, pas dans la page du mode navigation, qui peut
	ne pas être prête. Rend le rang ouvert, ou None (écrit au journal)."""
	import UIAHandler
	client = UIAHandler.handler.clientObject
	racine = client.ElementFromHandle(fenetre)
	arbre = racine.FindFirst(
		UIAHandler.TreeScope_Descendants,
		client.CreatePropertyCondition(UIAHandler.UIA_ControlTypePropertyId, UIAHandler.UIA_TreeControlTypeId),
	)
	if not arbre:
		log.info("discordAppAccess : Ctrl+6, liste des serveurs introuvable")
		return None
	# Les serveurs ne sont pas enfants directs de la liste (groupes entre les deux : journal du 15/12, 3 enfants) :
	# tous les éléments de la liste, sauf ceux d'un dossier (un élément de liste parmi leurs parents).
	elements = arbre.FindAll(
		UIAHandler.TreeScope_Descendants,
		client.CreatePropertyCondition(UIAHandler.UIA_ControlTypePropertyId, UIAHandler.UIA_TreeItemControlTypeId),
	)
	marcheur = client.RawViewWalker
	premierNiveau = []
	for numero in range(elements.Length if elements else 0):
		element = elements.GetElement(numero)
		if not _dansUnDossier(client, marcheur, element, arbre, UIAHandler.UIA_TreeItemControlTypeId):
			premierNiveau.append(element)
			if len(premierNiveau) > rang:
				break
	if len(premierNiveau) <= rang:
		log.info("discordAppAccess : Ctrl+6, liste des serveurs trop courte (%d)" % len(premierNiveau))
		return None
	element = premierNiveau[rang]
	motif = element.GetCurrentPattern(UIAHandler.UIA_SelectionItemPatternId).QueryInterface(
		UIAHandler.IUIAutomationSelectionItemPattern)
	motif.Select()
	log.info("discordAppAccess : Ctrl+6, élément %d de la liste des serveurs ouvert" % (rang + 1))
	return rang


def _dansUnDossier(client, marcheur, element, arbre, typeElement):
	"""Vrai si un élément de liste se trouve entre cet élément et la liste (serveur rangé dans un dossier)."""
	parent = marcheur.GetParentElement(element)
	for _pas in range(PROFONDEUR_MAX):
		if not parent or client.CompareElements(parent, arbre):
			return False
		if parent.CurrentControlType == typeElement:
			return True
		parent = marcheur.GetParentElement(parent)
	return False


def caractereDeLaTouche(vk):
	"""Le caractère que donne la touche sans Maj dans la disposition du clavier actuelle (« - » pour 6 en AZERTY)."""
	import ctypes
	code = ctypes.windll.user32.MapVirtualKeyW(vk, 2) & 0xFFFF  # MAPVK_VK_TO_CHAR
	return chr(code) if code else ""


def jouerSonDeFaute():
	"""Le son des fautes d'orthographe de NVDA."""
	import globalVars
	import nvwave
	try:
		nvwave.playWaveFile(os.path.join(globalVars.appDir, "waves", "textError.wav"))
	except Exception:
		log.debugWarning("discordAppAccess : son de faute impossible", exc_info=True)


def sansNombres(texte):
	"""Le texte sans ses nombres ni le mot qui suit chacun (« 0 minute, 15 secondes » -> « #, # »)."""
	import re
	return re.sub(r"\d+(?:\s|\xa0)*\w*", "#", texte or "")


def premiereOptionDuMenu(menu):
	"""Menu de Phoenix ouvert : le focus est sur le menu lui-même, NVDA ne dit que « menu ». Dans l'ancien Discord
	(Chrome), le focus arrive sur la première option. Phoenix suit un focus UIA posé sur une option (essai du
	15/12 : focus sur la 3e, flèche haut donne la 2e)."""
	try:
		if api.getFocusObject() != menu:
			return
		enfant = _lire(menu, "firstChild")
		for _ in range(ELEMENTS_MAX):
			if enfant is None:
				return
			etats = _lire(enfant, "states") or ()
			if (
				_lire(enfant, "role") in ROLES_OPTION_DE_MENU and controlTypes.State.FOCUSABLE in etats
				and controlTypes.State.UNAVAILABLE not in etats
			):
				enfant.setFocus()
				return
			enfant = _lire(enfant, "next")
	except Exception:
		log.debugWarning("discordAppAccess : première option du menu non atteinte", exc_info=True)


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
	"""Vrai pour la liste déroulante d'une fenêtre de Phoenix (Ctrl+K) ou pour un résultat d'une fenêtre qui en
	contient une. Seulement la structure : aucun texte de Discord."""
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
			return any(_lire(enfant, "role") == Role.COMBOBOX for enfant in (_lire(courant, "children") or ()))
	return False


def estRacinePhoenix(obj):
	"""L'élément UIA de la fenêtre Phoenix elle-même : c'est lui qui porte la page du mode navigation."""
	return estPhoenix(obj) and bool(_lire(obj, "UIAIsWindowElement")) and _lire(obj, "UIAElement") is not None


def pagePhoenix():
	import importlib
	return importlib.import_module("appModules._discordPhoenixPage")


def documentPhoenixDuFocus():
	"""Le document du mode navigation de Phoenix qui contient le focus, ou None."""
	document = _lire(api.getFocusObject(), "treeInterceptor")
	return document if hasattr(document, "casesACocher") else None


class RacinePhoenix(NVDAObject):
	"""La fenêtre de Phoenix se lit comme une page web (mode navigation), comme l'ancien Discord."""

	def _get_treeInterceptorClass(self):
		import importlib
		return importlib.import_module("appModules._discordPhoenixDocument").DocumentPhoenix


def decrire(obj):
	"""Une ligne qui résume ce que NVDA et UIAutomation savent d'un élément."""
	role = _lire(obj, "role")
	morceaux = ["rôle=%s" % getattr(role, "name", role), "nom=%r" % _lire(obj, "name")]
	for attribut, titre in (
		("description", "description"),
		("value", "valeur"),
		("UIAClassName", "classe"),
		("UIAAutomationId", "id"),
	):
		valeur = _lire(obj, attribut)
		if valeur:
			morceaux.append("%s=%r" % (titre, valeur))
	etats = _lire(obj, "states") or set()
	if etats:
		morceaux.append("états=%s" % ",".join(sorted(str(getattr(e, "name", e)) for e in etats)))
	return " ; ".join(morceaux)


def arbre(obj, profondeur=0, compte=None):
	compte = [0] if compte is None else compte
	compte[0] += 1
	if compte[0] > ELEMENTS_MAX:
		return []
	lignes = ["  " * profondeur + decrire(obj)]
	if profondeur < PROFONDEUR_MAX:
		for enfant in _lire(obj, "children") or []:
			lignes.extend(arbre(enfant, profondeur + 1, compte))
	return lignes


def texteDuRapport(focus, ancetres):
	"""Le rapport de NVDA+alt+r dans Phoenix : l'élément, ses ancêtres, ce qui l'entoure, puis la page du mode
	navigation et l'arbre de Phoenix tels que NVDA les voit."""
	lignes = ["Élément en cours :", decrire(focus), "", "Ancêtres (du plus loin au plus proche) :"]
	lignes.extend(decrire(a) for a in ancetres)
	parent = _lire(focus, "parent")
	racine = _lire(parent, "parent") or parent or focus
	lignes.extend(["", "Contenu autour :"])
	lignes.extend(arbre(racine))
	texte = "\n".join(lignes) + "\n"
	document = documentPhoenixDuFocus()
	if document is not None:
		texte += "\n" + document.texteDuRapport()
	return texte


def fermerLesAnciennesPages():
	"""Après un rechargement des extensions (NVDA+ctrl+F3) ou une mise à jour, la page ouverte garde le code
	d'avant tant que la fenêtre de Phoenix existe : on la ferme, NVDA en refait une avec le nouveau code."""
	import treeInterceptorHandler
	actuelle = importlib.import_module("appModules._discordPhoenixDocument").DocumentPhoenix
	for page in list(treeInterceptorHandler.runningTable):
		if type(page).__name__ == "DocumentPhoenix" and type(page) is not actuelle:
			treeInterceptorHandler.killTreeInterceptor(page)


class PartiePhoenix(appModuleHandler.AppModule):
	"""Ce que l'extension fait dans la nouvelle application (fenêtres Zed::Window seulement)."""

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		try:
			fermerLesAnciennesPages()
		except Exception:
			log.debugWarning("discordAppAccess : anciennes pages non fermées", exc_info=True)

	def chooseNVDAObjectOverlayClasses(self, obj, clsList):
		suite = getattr(super(), "chooseNVDAObjectOverlayClasses", None)
		if suite is not None:
			suite(obj, clsList)
		if not estPhoenix(obj):
			return
		if estRacinePhoenix(obj):
			clsList.insert(0, RacinePhoenix)
		elif _lire(obj, "role") == Role.WINDOW and _lire(obj, "UIAElement") is not None and (_lire(obj, "name") or "").strip():
			clsList.insert(0, FenetreDePhoenix)
		role = _lire(obj, "role")
		if role in ROLES_BOUTON:
			clsList.insert(0, BoutonSansNom)
		if role == Role.EDITABLETEXT and hasattr(obj, "_get_TextInfo"):
			clsList.insert(0, ZoneDEcriturePhoenix)
		etats = _lire(obj, "states") or ()
		if (
			role == Role.TOGGLEBUTTON and (_lire(obj, "name") or "").strip()
			and controlTypes.State.COLLAPSED not in etats and controlTypes.State.EXPANDED not in etats
		):
			clsList.insert(0, InterrupteurPhoenix)
		if role == Role.CHECKBOX and _lire(_lire(obj, "parent"), "role") == Role.POPUPMENU:
			clsList.insert(0, CaseDeMenuPhoenix)

	def event_gainFocus(self, obj, nextHandler):
		if estPhoenix(obj):
			role = _lire(obj, "role")
			tracer("focus %s %r" % (getattr(role, "name", role), _lire(obj, "name")))
		suite = getattr(super(), "event_gainFocus", None)
		if suite is not None:
			suite(obj, nextHandler)
		else:
			nextHandler()
		if estPhoenix(obj):
			self._nomDuFocus = (obj, _lire(obj, "name") or "")
		if estPhoenix(obj) and _lire(obj, "role") == Role.POPUPMENU:
			core.callLater(DELAI_PREMIERE_OPTION, premiereOptionDuMenu, obj)

	def event_nameChange(self, obj, nextHandler):
		if estPhoenix(obj):
			# Relecture légère : un nom qui change (message, réaction, non lus) fait relire la page tout de suite.
			try:
				document = getattr(obj, "treeInterceptor", None)
				signaler = getattr(document, "changementSignale", None)
				if signaler is not None:
					signaler()
			except Exception:
				log.debugWarning("discordAppAccess : changement de nom non transmis à la page", exc_info=True)
		if estPhoenix(obj) and obj == api.getFocusObject():
			nom = _lire(obj, "name") or ""
			avant = getattr(self, "_nomDuFocus", None)
			self._nomDuFocus = (obj, nom)
			if avant is not None and avant[0] == obj and avant[1] != nom and sansNombres(avant[1]) == sansNombres(nom):
				# Salon vocal où l'on est : Phoenix change son nom toutes les 15 s (« durée de l'appel 0 minute,
				# 15 secondes ») et NVDA le relisait en coupant la lecture (essai de l'assistant, 15/12).
				return
		suite = getattr(super(), "event_nameChange", None)
		if suite is not None:
			suite(obj, nextHandler)
		else:
			nextHandler()

	def event_typedCharacter(self, obj, nextHandler, ch):
		suite = getattr(super(), "event_typedCharacter", None)
		if suite is not None:
			suite(obj, nextHandler, ch)
		else:
			nextHandler()
		# Fin d'un mot dans la zone d'écriture de Phoenix seulement (l'ancien Discord signale ses fautes à NVDA) :
		# le son des fautes de NVDA si le mot est faux.
		if ch and not ch.isalnum() and ch not in LETTRES_DE_MOT and estPhoenix(obj):
			if _lire(obj, "role") == Role.EDITABLETEXT:
				core.callLater(DELAI_VERIFICATION, self._verifierMotTape, obj)
		if ch and ch.isprintable() and estPhoenix(obj) and echoSeulementEnEdition() and dansUneRecherche(obj):
			# Ctrl+K : Phoenix en fait une liste déroulante puis met le focus sur le premier résultat ; NVDA, réglé
			# pour dire les caractères dans les zones d'édition, se taisait. Chrome les disait (comparaison 15/12).
			try:
				import speech
				speech.speakSpelling(ch)
			except Exception:
				log.debugWarning("discordAppAccess : caractère non dit", exc_info=True)

	def _verifierMotTape(self, obj):
		verificateur = correcteur()
		if verificateur is not None and motFautif(obj, verificateur, avantLeCurseur=True) is not None:
			jouerSonDeFaute()

	@script(
		# Translators: input help for the command that lists the spelling errors of the message field.
		description=_("Discord: list the spelling errors of the message field"),
		gesture="kb:NVDA+alt+f",
	)
	def script_fautes(self, gesture):
		lu = texteEtCurseur(api.getFocusObject())
		if lu is None:
			# Translators: the spelling command was used outside a text field.
			ui.message(_("Not in a text field"))
			return
		verificateur = correcteur()
		if verificateur is None:
			# Translators: Windows has no spelling dictionary for the user's language.
			ui.message(_("Windows spell checker unavailable"))
			return
		texte = lu[0]
		fautes = [texte[debut:debut + longueur] for debut, longueur in verificateur.fautes(texte)]
		if fautes:
			# Translators: the misspelled words of the message field; {words} is the list.
			ui.message(_("Spelling errors: {words}").format(words=", ".join(fautes)))
		else:
			# Translators: the message field has no misspelled word.
			ui.message(_("No spelling errors"))

	@script(
		# Translators: input help for the command that reports the voice connection ping in the new Discord app.
		description=_("Discord: report the voice connection ping"),
		gesture="kb:NVDA+alt+p",
	)
	def script_ping(self, gesture):
		focus = api.getFocusObject()
		if not estPhoenix(focus):
			gesture.send()
			return
		try:
			lirePing(_lire(focus, "windowHandle"))
		except Exception:
			log.warning("discordAppAccess : ping illisible", exc_info=True)
			# Translators: the voice connection ping could not be read.
			ui.message(_("Ping unavailable"))

	@script(gesture="kb:control+6")
	def script_sixiemeServeur(self, gesture):
		"""Ctrl+6 : sur un clavier où cette touche donne « - » (AZERTY), Phoenix ne fait rien (essai du 15/12, touche
		envoyée sans NVDA : Ctrl+5 et Ctrl+7 changent de serveur, pas Ctrl+6). L'extension ouvre alors elle-même le
		6e élément de la liste des serveurs, comme Phoenix pour les autres chiffres."""
		focus = api.getFocusObject()
		touche = caractereDeLaTouche(0x36)
		if not estPhoenix(focus) or touche != "-":
			log.info("discordAppAccess : Ctrl+6 laissé à Discord (Phoenix %s, touche %r)" % (estPhoenix(focus), touche))
			gesture.send()
			return
		try:
			rang = ouvrirServeur(_lire(focus, "windowHandle"), 5)
		except Exception:
			log.warning("discordAppAccess : Ctrl+6, serveur impossible à ouvrir", exc_info=True)
			rang = None
		if rang is None:
			gesture.send()

	@script(gestures=["kb:control+shift+m", "kb:control+shift+d"])
	def script_basculeDiscord(self, gesture):
		"""Raccourcis de Discord pour couper le micro et le son : la touche passe, puis NVDA dit ce qui a changé."""
		document = documentPhoenixDuFocus()
		if document is None:
			gesture.send()
			return
		try:
			avant = document.casesACocher()
		except Exception:
			log.debugWarning("discordAppAccess : cases illisibles", exc_info=True)
			gesture.send()
			return
		gesture.send()
		core.callLater(DELAIS_BASCULE[0], self._annoncerBascule, document, avant, 1)

	def _annoncerBascule(self, document, avant, essai):
		try:
			changees = pagePhoenix().casesChangees(avant, document.casesACocher())
		except Exception:
			log.debugWarning("discordAppAccess : cases illisibles", exc_info=True)
			return
		if not changees and essai < len(DELAIS_BASCULE):
			core.callLater(DELAIS_BASCULE[essai], self._annoncerBascule, document, avant, essai + 1)
			return
		for texte, active in changees:
			# Translators: a Discord switch (microphone, sound) changed; {name} is its label.
			ui.message((_("{name}, on") if active else _("{name}, off")).format(name=texte))

	@script(gestures=["kb:applications", "kb:shift+f10"])
	def script_menuContextuel(self, gesture):
		"""Phoenix ouvre le menu de l'élément sous la souris, pas celui du focus (vu le 14/12 : la touche donnait
		le menu du profil). Comme dans la page web, le menu doit être celui de l'élément en cours : le focus
		y va, puis un clic droit en son milieu."""
		focus = api.getFocusObject()
		if not estPhoenix(focus):
			# Ancien Discord (Chromium) : ce que fait le mode navigation de NVDA (script_passThrough), sinon le
			# menu s'ouvrirait sur le focus du système et pas sur l'élément lu.
			page = getattr(focus, "treeInterceptor", None)
			if page is not None and not page.passThrough and hasattr(page, "script_passThrough"):
				page.script_passThrough(gesture)
			else:
				gesture.send()
			return
		cible = focus
		document = documentPhoenixDuFocus()
		if document is not None and not document.passThrough:
			try:
				cible = document.currentFocusableNVDAObject or focus
			except Exception:
				log.debugWarning("discordAppAccess : élément du curseur introuvable", exc_info=True)
		# Zone d'écriture : le menu du mot sous le curseur d'écriture (correcteur), comme dans l'ancien Discord.
		position = (positionDuCurseurDEcriture(cible) if cible == focus else None) or centreDe(cible)
		if cible == focus and _lire(focus, "role") == Role.EDITABLETEXT:
			# Mot faux sous le curseur : le menu des corrections (Phoenix n'en a pas).
			verificateur = correcteur()
			faute = motFautif(focus, verificateur) if verificateur is not None else None
			if faute is not None:
				# Après la commande, jamais pendant : un menu ouvert dans un script bloque le cœur de NVDA
				# (journal du 14/12 : NVDA figé 9,5 s, watchdog). NVDA ouvre ses propres menus ainsi.
				import wx
				wx.CallAfter(self._menuCorrecteur, focus, verificateur, faute, position)
				return
		if position is None:
			gesture.send()
			return
		self._clicDroit(cible, focus, position)

	def _clicDroit(self, cible, focus, position):
		if cible != focus:
			try:
				cible.setFocus()
			except Exception:
				log.debugWarning("discordAppAccess : focus impossible", exc_info=True)
			# Élément lu en mode navigation dans une liste que Phoenix fait défiler (amis, membres) : il peut être
			# hors de la partie visible de la liste, et le clic tombait sur un autre (15/12 : menu et profil d'un
			# autre ami). Le rendre visible d'abord, puis cliquer à sa place du moment.
			if self._clicDroitVisible(cible, ESSAIS_VISIBLE):
				return
		import mouseHandler
		import winUser
		winUser.setCursorPos(*position)
		mouseHandler.doSecondaryClick()

	def _clicDroitVisible(self, cible, essais):
		"""Vrai si l'élément est dans une liste : le clic droit est alors fait ici (tout de suite s'il est visible
		dans la liste, sinon après un défilement vers lui). Faux s'il n'est dans aucune liste."""
		try:
			element = cible.UIAElement
			liste = listeQuiContient(element)
			if liste is None:
				return False
			lieu = element.CurrentBoundingRectangle
			vue = liste.CurrentBoundingRectangle
		except Exception:
			log.debugWarning("discordAppAccess : place de l'élément illisible", exc_info=True)
			return False
		x, y = (lieu.left + lieu.right) // 2, (lieu.top + lieu.bottom) // 2
		if vue.left <= x < vue.right and vue.top <= y < vue.bottom and lieu.bottom > lieu.top:
			import mouseHandler
			import winUser
			winUser.setCursorPos(x, y)
			mouseHandler.doSecondaryClick()
			return True
		if essais <= 0:
			log.info("discordAppAccess : élément pas rendu visible, clic droit abandonné")
			# Translators: the element under the browse cursor could not be scrolled into view for its menu.
			ui.message(_("Element not visible, menu not opened"))
			return True
		sens = 1 if y < vue.top else -1
		centre = ((vue.left + vue.right) // 2, (vue.top + vue.bottom) // 2)
		posterMessages(_lire(cible, "windowHandle"), [messageDeMolette(*centre, sens * CRANS_VERS_ELEMENT)])
		core.callLater(DELAI_APRES_DEFILEMENT, self._clicDroitVisible, cible, essais - 1)
		return True

	def _menuCorrecteur(self, obj, verificateur, faute, position):
		"""Menu des corrections du mot faux : un menu de NVDA, ouvert comme celui de NVDA+N."""
		import gui
		import wx
		texte, _curseur, debut, fin = faute
		mot = texte[debut:fin]
		menu = wx.Menu()
		choix = {}
		suggestions = verificateur.suggestions(mot)
		for suggestion in suggestions:
			choix[menu.Append(wx.ID_ANY, suggestion).GetId()] = ("remplacer", suggestion)
		if not suggestions:
			# Translators: spelling menu, the Windows spell checker has no suggestion for the word.
			menu.Append(wx.ID_ANY, _("No suggestions")).Enable(False)
		menu.AppendSeparator()
		# Translators: spelling menu item, ignore this word until Windows restarts.
		choix[menu.Append(wx.ID_ANY, _("&Ignore")).GetId()] = ("ignorer", None)
		# Translators: spelling menu item, add the word to the Windows dictionary.
		choix[menu.Append(wx.ID_ANY, _("&Add to dictionary")).GetId()] = ("ajouter", None)
		if position is not None:
			# Translators: spelling menu item, open Discord's own context menu instead.
			choix[menu.Append(wx.ID_ANY, _("&Discord menu")).GetId()] = ("discord", None)
		gui.mainFrame.prePopup()
		try:
			retenu = gui.mainFrame.GetPopupMenuSelectionFromUser(menu)
		finally:
			gui.mainFrame.postPopup()
			menu.Destroy()
		action = choix.get(retenu)
		if action is not None:
			core.callLater(DELAI_APRES_MENU, self._appliquerCorrection, obj, verificateur, mot, action, position)

	def _appliquerCorrection(self, obj, verificateur, mot, action, position, essai=0):
		import winUser
		genre, valeur = action
		if genre == "ignorer":
			verificateur.ignorer(mot)
			# Translators: the word is no longer reported as a spelling error.
			ui.message(_("Ignored: {word}").format(word=mot))
			return
		if genre == "ajouter":
			verificateur.ajouter(mot)
			# Translators: the word was added to the Windows dictionary.
			ui.message(_("Added to dictionary: {word}").format(word=mot))
			return
		fenetre = _lire(obj, "windowHandle")
		if fenetre and winUser.getForegroundWindow() != fenetre and essai == 0:
			# Le menu de NVDA est fermé : Discord doit être au premier plan avant les touches.
			winUser.setForegroundWindow(fenetre)
			core.callLater(DELAI_APRES_MENU, self._appliquerCorrection, obj, verificateur, mot, action, position, 1)
			return
		if genre == "discord":
			self._clicDroit(obj, obj, position)
			return
		module = moduleCorrecteur()
		lu = texteEtCurseur(obj)
		bornes = module.motAutour(lu[0], lu[1]) if lu else None
		if bornes is None or lu[0][bornes[0]:bornes[1]] != mot:
			# Le texte a changé pendant le menu : rien n'est remplacé.
			jouerSonDeFaute()
			return
		debut, fin = bornes
		# Messages postés à la fenêtre : tout part d'un seul coup, dans l'ordre (voir messagesDeRemplacement).
		messages = module.messagesDeRemplacement(fin - lu[1], fin - debut, valeur)
		postes = posterMessages(fenetre, messages) if fenetre else 0
		log.info("discordAppAccess : correction, %d messages sur %d postés" % (postes, len(messages)))

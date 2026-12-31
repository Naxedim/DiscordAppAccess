# -*- coding: utf-8 -*-
"""Discord App Access, partie de la NOUVELLE application Discord, écrite en Rust (« Phoenix »).

Phoenix n'est plus un navigateur Chromium : sa fenêtre est de classe « Zed::Window » et parle à NVDA
par UIAutomation (bibliothèque AccessKit), sans IA2 ni mode navigation. Cette partie ne touche qu'aux
éléments de cette fenêtre ; l'ancienne application est dans _discordAncien.py.

Ici : PartiePhoenix, la partie du module d'application (événements, touches, choix des classes d'objets).
Le reste est rangé par rôle :
- _discordPhoenixObjets : objets NVDA corrigés (boutons sans nom, fenêtres, interrupteurs, menus) ;
- _discordPhoenixEcriture : zone d'écriture, fautes d'orthographe, sélection, où faire le clic droit ;
- _discordPhoenixCorrecteur : le correcteur d'orthographe de Windows ;
- _discordPhoenixVoixEtServeurs : ping (NVDA+alt+p) et ouverture d'un serveur (Ctrl+6) ;
- _discordPhoenixAncres : ancres sur des salons et des serveurs (NVDA+alt+d, v, q, w), expérimental, désactivé par défaut ;
- _discordPhoenixRapport : texte du rapport NVDA+alt+r ;
- _discordPhoenixDocument et ses pièces : le mode navigation, et la conversation suivie sans bouger (voir ce module).
Les touches (@script) restent ici : NVDA ne les prend que sur la classe du module d'application.
"""

import importlib
import time

import addonHandler
import api
import appModuleHandler
import controlTypes
import core
import ui
from logHandler import log
from scriptHandler import getLastScriptRepeatCount, script

from appModules._discordCommun import (
	_lire, auPremierPlan, estPhoenix, masquer, messageDeMolette, milieuVisible, posterMessages, rectangle, repond, tracer,
)
from appModules._discordPhoenixEcriture import (
	DELAI_APRES_DEFILEMENT, ESSAIS_VISIBLE, ChampDeRecherchePhoenix, ZoneDEcriturePhoenix, centreDe, correcteur, cransVers,
	dansUneRecherche, echoSeulementEnEdition, estUnChampDeRecherche, jouerSonDeFaute, listeQuiContient, moduleCorrecteur,
	motFautif, positionDuCurseurDEcriture, sansMenu, texteEtCurseur,
)
from appModules._discordPhoenixObjets import (
	BoutonSansNom, CaseDeMenuPhoenix, ElementDePhoenix, FenetreDePhoenix, InterrupteurPhoenix, OptionDeSousMenu,
	RacinePhoenix, classeDuConteneur, documentPhoenixDuFocus, estRacinePhoenix, premiereOptionDuMenu, sansNombres,
)
from appModules._discordPhoenixRapport import texteDuRapport  # noqa: F401 (appelé par discord.py : phoenix.texteDuRapport)
from appModules._discordPhoenixVoixEtServeurs import caractereDeLaTouche, lirePing, ouvrirServeur
from appModules._discordReglages import CLE_ANCRES, CLE_NOUVEAUX, changerReglage, reglage

addonHandler.initTranslation()

Role = controlTypes.Role

ROLES_BOUTON = {Role.BUTTON, Role.TOGGLEBUTTON}
# Millisecondes après ctrl+maj+M ou D : Discord change la case, on relit (deux essais si rien n'a encore changé).
DELAIS_BASCULE = (300, 700)

# Correcteur d'orthographe (Phoenix ne signale pas les fautes à NVDA) : vérification du mot tapé après ce délai
# (ms, le temps que Phoenix ait le caractère), et remplacement après la fermeture du menu.
DELAI_VERIFICATION = 60
DELAI_APRES_MENU = 250
# Correction choisie : dès que Discord est revenu au premier plan et rend le mot, regardé toutes les DELAI_CORRECTION ms, au
# plus ATTENTE_CORRECTION secondes. Avant, 250 ms étaient toujours attendues, souvent deux fois (joueur, 31/12 : lent).
DELAI_CORRECTION = 15
ATTENTE_CORRECTION = 1.5
# Le mot est ensuite relu, toutes les DELAI_CONTROLE ms : le journal dit en combien de temps Discord l'a changé.
DELAI_CONTROLE = 40
# Menu ouvert : attente avant de mettre le focus sur sa première option (que NVDA ait dit « menu »).
DELAI_PREMIERE_OPTION = 50
# Caractères qui font partie d'un mot : taper autre chose vérifie le mot qui précède.
LETTRES_DE_MOT = "'’-"


def _clicDroitDansDiscord(cible, x, y):
	"""Clic droit réel, seulement si Discord est encore au premier plan (audit 1.3.4 : après Alt+Tab pendant les
	essais de défilement, le clic tombait dans une autre application). Vrai si le clic est fait. Le pointeur
	reste où il est : ramené ailleurs, il pourrait survoler le menu qui vient de s'ouvrir."""
	import mouseHandler
	import winUser
	if not auPremierPlan(_lire(cible, "windowHandle")):
		log.info("discordAppAccess : Discord n'est plus au premier plan, clic droit abandonné")
		# Dit, plus seulement écrit au journal : sans cela la touche Applications ne faisait rien, sans un mot.
		# Translators: the context menu was not opened because the Discord window is no longer in the foreground.
		ui.message(_("Discord is not in the foreground, menu not opened"))
		return False
	winUser.setCursorPos(x, y)
	mouseHandler.doSecondaryClick()
	return True


def _discordRepondOuLeDit(obj):
	"""Avant une commande qui lit Discord : s'il est figé, le dire au lieu d'attendre avec lui (audit 1.3.4)."""
	if repond(_lire(obj, "windowHandle")):
		return True
	# Translators: the new Discord app is frozen; the command could not read it.
	ui.message(_("Discord is not responding"))
	return False


def _conversationOuLeDit():
	"""La page qui suit la conversation, pour une commande ; None après avoir dit pourquoi elle n'est pas là."""
	focus = api.getFocusObject()
	if not estPhoenix(focus):
		# Translators: a command of the new Discord app was used in the older one.
		ui.message(_("This command is for the new Discord app"))
		return None
	document = documentPhoenixDuFocus()
	if document is None:
		# Translators: announced when browse mode is turned off in Discord: Discord's own keys are used.
		ui.message(_("Browse mode off in Discord, Discord keyboard navigation"))
		return None
	return document if _discordRepondOuLeDit(focus) else None


def _reperes():
	"""Les repères de la page, chargés seulement quand on s'en sert : la page et le mode navigation ne sont pas
	chargés avec le module d'application (Discord ancien, essais de l'ancienne partie)."""
	return importlib.import_module("appModules._discordPhoenixReperes")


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
		role = _lire(obj, "role")
		if _lire(obj, "UIAElement") is not None:
			clsList.insert(0, ElementDePhoenix)
			if role in (Role.GROUPING, Role.DOCUMENT):
				classe = classeDuConteneur(obj, role)
				if classe is not None:
					clsList.insert(0, classe)
		if estRacinePhoenix(obj):
			clsList.insert(0, RacinePhoenix)
		elif role == Role.WINDOW and _lire(obj, "UIAElement") is not None and (_lire(obj, "name") or "").strip():
			clsList.insert(0, FenetreDePhoenix)
		if role in ROLES_BOUTON:
			clsList.insert(0, BoutonSansNom)
		if hasattr(obj, "_get_TextInfo"):
			if role == Role.EDITABLETEXT:
				clsList.insert(0, ZoneDEcriturePhoenix)
			elif estUnChampDeRecherche(obj):
				clsList.insert(0, ChampDeRecherchePhoenix)
		etats = _lire(obj, "states") or ()
		if (
			role == Role.TOGGLEBUTTON and (_lire(obj, "name") or "").strip()
			and controlTypes.State.COLLAPSED not in etats and controlTypes.State.EXPANDED not in etats
		):
			clsList.insert(0, InterrupteurPhoenix)
		if role == Role.MENUITEM and (controlTypes.State.COLLAPSED in etats or controlTypes.State.EXPANDED in etats):
			clsList.insert(0, OptionDeSousMenu)
		if role == Role.CHECKBOX and _lire(_lire(obj, "parent"), "role") == Role.POPUPMENU:
			clsList.insert(0, CaseDeMenuPhoenix)

	def event_gainFocus(self, obj, nextHandler):
		if estPhoenix(obj):
			role = _lire(obj, "role")
			tracer("focus %s %r" % (getattr(role, "name", role), masquer(_lire(obj, "name"))))
		suite = getattr(super(), "event_gainFocus", None)
		if suite is not None:
			suite(obj, nextHandler)
		else:
			nextHandler()
		if estPhoenix(obj):
			self._nomDuFocus = (obj, _lire(obj, "name") or "")
			# Retour dans Discord : la page se remet à suivre la fenêtre sans attendre (voir Surveillance).
			reveiller = getattr(_lire(obj, "treeInterceptor"), "reveiller", None)
			if reveiller is not None:
				reveiller()
		if estPhoenix(obj) and _lire(obj, "role") == Role.POPUPMENU:
			core.callLater(DELAI_PREMIERE_OPTION, premiereOptionDuMenu, obj)

	def event_nameChange(self, obj, nextHandler):
		if estPhoenix(obj) and obj == api.getFocusObject():
			nom = _lire(obj, "name") or ""
			avant = getattr(self, "_nomDuFocus", None)
			self._nomDuFocus = (obj, nom)
			if avant is not None and avant[0] == obj and avant[1] != nom and sansNombres(avant[1]) == sansNombres(nom):
				# Salon vocal où l'on est : Phoenix change son nom toutes les 15 s (« durée de l'appel 0 minute,
				# 15 secondes ») et NVDA le relisait en coupant la lecture (essai de l'assistant, 15/12). Ignoré
				# avant le signal à la page : il faisait aussi relire tout l'arbre toutes les 15 s, pour rien.
				return
		if estPhoenix(obj):
			# Relecture légère : un nom qui change (message, réaction, non lus) fait relire la page tout de suite.
			try:
				document = getattr(obj, "treeInterceptor", None)
				signaler = getattr(document, "changementSignale", None)
				if signaler is not None:
					signaler(obj)
			except Exception:
				log.debugWarning("discordAppAccess : changement de nom non transmis à la page", exc_info=True)
		suite = getattr(super(), "event_nameChange", None)
		if suite is not None:
			suite(obj, nextHandler)
		else:
			nextHandler()

	def event_liveRegionChange(self, obj, nextHandler):
		"""Discord annonce un texte (aria-live) : NVDA le dirait en plus de l'extension (joueur, 28/12 : lu en double)."""
		if estPhoenix(obj):
			prendre = getattr(documentPhoenixDuFocus(), "annonceDeDiscord", None)
			try:
				if prendre is not None and prendre(obj):
					return
			except Exception:
				log.debugWarning("discordAppAccess : annonce de Discord laissée à NVDA", exc_info=True)
		suite = getattr(super(), "event_liveRegionChange", None)
		if suite is not None:
			suite(obj, nextHandler)
		else:
			nextHandler()

	def event_valueChange(self, obj, nextHandler):
		if estPhoenix(obj):
			# Le texte d'un champ a changé (lettre tapée, message envoyé) : la page le relira en mode navigation.
			signaler = getattr(_lire(obj, "treeInterceptor"), "champChange", None)
			if signaler is not None:
				signaler()
		suite = getattr(super(), "event_valueChange", None)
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
			# Ctrl+K : Phoenix met le focus sur le premier résultat ; NVDA, réglé pour dire les caractères dans les
			# zones d'édition, se taisait. Chrome les disait (comparaison 15/12).
			try:
				import speech
				speech.speakSpelling(ch)
			except Exception:
				log.debugWarning("discordAppAccess : caractère non dit", exc_info=True)

	def _verifierMotTape(self, obj):
		if not repond(_lire(obj, "windowHandle")):
			return
		verificateur = correcteur()
		if verificateur is not None and motFautif(obj, verificateur, avantLeCurseur=True) is not None:
			jouerSonDeFaute()

	@script(
		# Translators: input help for the command that lists the spelling errors of the message field.
		description=_("Discord: list the spelling errors of the message field"),
		category="Discord",
		gesture="kb:NVDA+alt+f",
	)
	def script_fautes(self, gesture):
		if not _discordRepondOuLeDit(api.getFocusObject()):
			return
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
		category="Discord",
		gesture="kb:NVDA+alt+p",
	)
	def script_ping(self, gesture):
		focus = api.getFocusObject()
		if not estPhoenix(focus):
			# L'ancien Discord montre le ping dans sa page. La touche NVDA ne lui est pas envoyée (audit 1.4.2).
			# Translators: a command of the new Discord app was used in the older one.
			ui.message(_("This command is for the new Discord app"))
			return
		if not _discordRepondOuLeDit(focus):
			return
		try:
			# Deux appuis : aussi le ping moyen et les paquets perdus, dans la fenêtre des détails.
			lirePing(_lire(focus, "windowHandle"), details=getLastScriptRepeatCount() > 0)
		except Exception:
			log.warning("discordAppAccess : ping illisible", exc_info=True)
			# Translators: the voice connection ping could not be read.
			ui.message(_("Ping unavailable"))

	@script(
		# Translators: input help for the command that turns the automatic reading of new messages on or off.
		description=_("Discord: turn the automatic reading of new messages on or off"),
		category="Discord",
		gesture="kb:NVDA+alt+a",
	)
	def script_lireLesNouveaux(self, gesture):
		# Demande du joueur (28/12) : entendre les messages qui arrivent sans quitter le champ pour écrire.
		if _conversationOuLeDit() is None:
			return
		actif = not reglage(CLE_NOUVEAUX)
		changerReglage(CLE_NOUVEAUX, actif)
		if actif:
			# Translators: the new messages of the open channel will be read as they arrive.
			ui.message(_("New messages are read automatically"))
		else:
			# Translators: the new messages of the open channel will not be read any more as they arrive.
			ui.message(_("New messages are not read automatically"))

	@script(
		# Translators: input help for the command that reads the last message, then the ones before it.
		description=_("Discord: read the last message, then the previous ones, without moving"),
		category="Discord",
		gesture="kb:NVDA+alt+i",
	)
	def script_messagePrecedent(self, gesture):
		# Demande du joueur (28/12) : relire les derniers messages sans quitter la phrase en cours. I et O, voisines sur tous
		# les claviers latins ; NVDA+alt+flèches déplacent la loupe de NVDA, NVDA+alt+l règle son défilement braille.
		document = _conversationOuLeDit()
		if document is not None:
			document.relireMessage(plusAncien=True)

	@script(
		# Translators: input help for the command that goes back towards the last message.
		description=_("Discord: read the next message, up to the last one, without moving"),
		category="Discord",
		gesture="kb:NVDA+alt+o",
	)
	def script_messageSuivant(self, gesture):
		document = _conversationOuLeDit()
		if document is not None:
			document.relireMessage(plusAncien=False)

	@script(
		# Translators: input help for the command that says who is writing a message in the open conversation.
		description=_("Discord: report who is typing"),
		category="Discord",
		gesture="kb:NVDA+alt+e",
	)
	def script_quiEcrit(self, gesture):
		document = _conversationOuLeDit()
		if document is not None:
			document.direQuiEcrit()

	def _ancres(self, commande, *arguments):
		"""Lance une commande des ancres (_discordPhoenixAncres) : expérimentales, chargées seulement si elles servent."""
		focus = api.getFocusObject()
		if not estPhoenix(focus):
			# Translators: a command of the new Discord app was used in the older one.
			ui.message(_("This command is for the new Discord app"))
			return
		if not reglage(CLE_ANCRES):
			# Translators: the experimental anchors on Discord channels and servers are not turned on.
			ui.message(_("Anchors are turned off, turn them on in the Discord App Access settings"))
			return
		if not _discordRepondOuLeDit(focus):
			return
		try:
			ancres = importlib.import_module("appModules._discordPhoenixAncres")
			getattr(ancres, commande)(_lire(focus, "windowHandle"), *arguments)
		except Exception:
			log.error("discordAppAccess : ancres, commande impossible", exc_info=True)
			# Translators: a command on the anchors put on Discord channels and servers failed.
			ui.message(_("Anchor command failed"))

	@script(
		# Translators: input help for the command that opens the list of anchors.
		description=_("Discord: list the anchors (experimental)"),
		category="Discord",
		gesture="kb:NVDA+alt+d",
	)
	def script_listeDesAncres(self, gesture):
		self._ancres("commandeListe")

	@script(
		# Translators: input help for the command that adds an anchor, or removes it if there is already one.
		description=_("Discord: add or remove an anchor on the current channel or server (experimental)"),
		category="Discord",
		gesture="kb:NVDA+alt+v",
	)
	def script_ancrer(self, gesture):
		self._ancres("commandeAncrer")

	@script(
		# Translators: input help for the command that moves the focus to the previous anchor.
		description=_("Discord: move to the previous anchor (experimental)"),
		category="Discord",
		gesture="kb:NVDA+alt+q",
	)
	def script_ancrePrecedente(self, gesture):
		self._ancres("commandeVoisine", -1)

	@script(
		# Translators: input help for the command that moves the focus to the next anchor.
		description=_("Discord: move to the next anchor (experimental)"),
		category="Discord",
		gesture="kb:NVDA+alt+w",
	)
	def script_ancreSuivante(self, gesture):
		self._ancres("commandeVoisine", 1)

	@script(
		# Translators: input help for Ctrl+6, which opens the sixth server in the new Discord app.
		description=_("Discord: open the sixth server"),
		category="Discord",
		gesture="kb:control+6",
	)
	def script_sixiemeServeur(self, gesture):
		# Ctrl+6 : sur un clavier où cette touche donne « - » (AZERTY), Phoenix ne fait rien (essai du 15/12, touche
		# envoyée sans NVDA : Ctrl+5 et Ctrl+7 changent de serveur, pas Ctrl+6). L'extension ouvre alors elle-même le
		# 6e élément de la liste des serveurs, comme Phoenix pour les autres chiffres.
		# Commentaire et pas docstring : NVDA montrerait une docstring dans l'aide de saisie (audit 1.3.4).
		focus = api.getFocusObject()
		touche = caractereDeLaTouche(0x36)
		if not estPhoenix(focus) or touche != "-":
			log.info("discordAppAccess : Ctrl+6 laissé à Discord (Phoenix %s, touche %r)" % (estPhoenix(focus), touche))
			noter = getattr(_lire(focus, "treeInterceptor"), "noterLaTouche", None)
			if noter is not None:
				# Ancien Discord : cette touche ne passe pas par son document (voir _discordAncienSalon).
				noter()
			gesture.send()
			return
		if not _discordRepondOuLeDit(focus):
			return
		if self._ouvrirServeurDeLaPage(5):
			return
		try:
			rang = ouvrirServeur(_lire(focus, "windowHandle"), 5)
		except Exception:
			log.warning("discordAppAccess : Ctrl+6, serveur impossible à ouvrir", exc_info=True)
			rang = None
		if rang is None:
			gesture.send()

	def _ouvrirServeurDeLaPage(self, rang):
		"""Ouvre le serveur de ce rang par l'arbre déjà relu de la page : immédiat (journal du 16/12 : 0,5 à 1 s pour
		le chercher dans la fenêtre). Faux si la page n'est pas là ou si la sélection échoue : la recherche dans
		la fenêtre prend le relais."""
		try:
			document = documentPhoenixDuFocus()
			racine = getattr(document, "_racine", None)
			if racine is None:
				return False
			serveurs = _reperes().serveursDuPremierNiveau(racine)
			if len(serveurs) <= rang or serveurs[rang].element is None:
				return False
			import UIAHandler
			serveurs[rang].element.GetCurrentPattern(UIAHandler.UIA_SelectionItemPatternId).QueryInterface(
				UIAHandler.IUIAutomationSelectionItemPattern).Select()
			log.info("discordAppAccess : Ctrl+6, élément %d de la liste des serveurs ouvert (page)" % (rang + 1))
			return True
		except Exception:
			log.debugWarning("discordAppAccess : Ctrl+6 par la page impossible", exc_info=True)
			return False

	@script(
		# Translators: input help for the Discord shortcuts that mute the microphone or the sound.
		description=_("Discord: mute or deafen, then report the new state"),
		category="Discord",
		gestures=["kb:control+shift+m", "kb:control+shift+d"],
	)
	def script_basculeDiscord(self, gesture):
		# Raccourcis de Discord pour couper le micro et le son : la touche passe, puis NVDA dit ce qui a changé.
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
			changees = _reperes().casesChangees(avant, document.casesACocher())
		except Exception:
			log.debugWarning("discordAppAccess : cases illisibles", exc_info=True)
			return
		if not changees and essai < len(DELAIS_BASCULE):
			core.callLater(DELAIS_BASCULE[essai], self._annoncerBascule, document, avant, essai + 1)
			return
		for texte, active in changees:
			# Translators: a Discord switch (microphone, sound) changed; {name} is its label.
			ui.message((_("{name}, on") if active else _("{name}, off")).format(name=texte))

	@script(
		# Translators: input help for the Applications key in the new Discord app.
		description=_("Discord: open the context menu of the current element"),
		category="Discord",
		gestures=["kb:applications", "kb:shift+f10"],
	)
	def script_menuContextuel(self, gesture):
		# Phoenix ouvre le menu de l'élément sous la souris, pas celui du focus (vu le 14/12 : la touche donnait
		# le menu du profil). Comme dans la page web, le menu doit être celui de l'élément en cours : le focus
		# y va, puis un clic droit en son milieu.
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
		if not _discordRepondOuLeDit(focus):
			return
		cible = focus
		document = documentPhoenixDuFocus()
		if document is not None and document.passThrough:
			document = None
		if document is not None:
			try:
				cible = document.currentFocusableNVDAObject or focus
			except Exception:
				log.debugWarning("discordAppAccess : élément du curseur introuvable", exc_info=True)
			if sansMenu(cible, document.rootNVDAObject):
				# Translators: the Applications key was pressed on a text that has no context menu in Discord.
				ui.message(_("No menu for this element"))
				return
			document.menuDemande(cible)
			if cible != focus or _lire(focus, "role") != Role.EDITABLETEXT:
				document.focusSansParler(cible)
				self._clicDroitVisible(cible, ESSAIS_VISIBLE, True)
				return
		# Zone d'écriture : le menu du mot sous le curseur d'écriture (correcteur), comme dans l'ancien Discord.
		position = positionDuCurseurDEcriture(focus) or centreDe(focus)
		if _lire(focus, "role") == Role.EDITABLETEXT:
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
		_clicDroitDansDiscord(focus, *position)

	def _clicDroitVisible(self, cible, essais, entier=False):
		"""Mode navigation : clic droit au milieu de la partie visible de l'élément du curseur, à sa place du moment.

		Hors de l'écran, Discord amène lui-même un message qui reçoit le focus ; pour le reste (serveurs, amis), la
		molette, de la distance qu'il faut (essais du 26/12). Avant, un message au-dessus de la vue ne donnait rien,
		sans un mot ; et un ami hors de la vue, le menu d'un autre (15/12).
		entier : visible en entier seulement ; le focus vient d'y aller, Discord le fait peut-être défiler."""
		if not _discordRepondOuLeDit(cible):
			# Discord figé (aussi entre deux défilements) : rien lu, c'est dit ; rien d'autre à faire.
			return
		lieu = vue = liste = None
		try:
			element = cible.UIAElement
			liste = listeQuiContient(element)
			lieu, vue = rectangle(element), rectangle(liste) if liste is not None else self._placeDeLaFenetre()
		except Exception:
			log.debugWarning("discordAppAccess : place de l'élément illisible", exc_info=True)
		if lieu is not None:
			point = milieuVisible(lieu, vue)
			if point is not None and not (entier and vue is not None and (lieu[1] < vue[1] or lieu[3] > vue[3])):
				_clicDroitDansDiscord(cible, *point)
				return
		if essais <= 0:
			log.info("discordAppAccess : élément pas rendu visible, clic droit abandonné")
			# Translators: the element under the browse cursor could not be scrolled into view for its menu.
			ui.message(_("Element not visible, menu not opened"))
			return
		if not entier and lieu is not None and liste is not None:
			centre = ((vue[0] + vue[2]) // 2, (vue[1] + vue[3]) // 2)
			posterMessages(_lire(cible, "windowHandle"), [messageDeMolette(*centre, cransVers(lieu, vue))])
		core.callLater(DELAI_APRES_DEFILEMENT, self._clicDroitVisible, cible, essais - 1)

	def _placeDeLaFenetre(self):
		"""(gauche, haut, droite, bas) de la fenêtre au premier plan, None si illisible."""
		lieu = _lire(api.getForegroundObject(), "location")
		return (lieu[0], lieu[1], lieu[0] + lieu[2], lieu[1] + lieu[3]) if lieu else None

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
			# Ignorer et ajouter ne font que parler : après ce que NVDA dit au retour dans Discord, qui le couperait.
			delai = DELAI_CORRECTION if action[0] in ("remplacer", "discord") else DELAI_APRES_MENU
			core.callLater(delai, self._appliquerCorrection, obj, verificateur, mot, action, position, time.monotonic())

	def _appliquerCorrection(self, obj, verificateur, mot, action, position, choisiA, essai=0):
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
		peutAttendre = time.monotonic() - choisiA < ATTENTE_CORRECTION

		def reessayer():
			core.callLater(
				DELAI_CORRECTION, self._appliquerCorrection, obj, verificateur, mot, action, position, choisiA, essai + 1)
		if fenetre and winUser.getForegroundWindow() != fenetre and peutAttendre:
			# Le menu de NVDA est fermé : Discord doit être au premier plan avant les touches.
			if essai == 0:
				winUser.setForegroundWindow(fenetre)
			reessayer()
			return
		if genre == "discord":
			_clicDroitDansDiscord(obj, *position)
			return
		if peutAttendre and not repond(fenetre):
			# Occupé à revenir au premier plan : figé seulement si cela dure.
			reessayer()
			return
		if not _discordRepondOuLeDit(obj):
			return
		module = moduleCorrecteur()
		lu = texteEtCurseur(obj)
		bornes = module.motAutour(lu[0], lu[1]) if lu else None
		if bornes is None or lu[0][bornes[0]:bornes[1]] != mot:
			if peutAttendre:
				# Discord revient à peine : le curseur d'écriture n'y est peut-être pas encore.
				reessayer()
				return
			# Le texte a changé pendant le menu : rien n'est remplacé.
			jouerSonDeFaute()
			return
		debut, fin = bornes
		# Messages postés à la fenêtre : tout part d'un seul coup, dans l'ordre (voir messagesDeRemplacement).
		# Seulement à partir de la première lettre qui change : moins de touches à traiter pour Discord.
		aEffacer, aTaper = module.partieAChanger(mot, valeur)
		messages = module.messagesDeRemplacement(fin - lu[1], aEffacer, aTaper)
		postes = posterMessages(fenetre, messages) if fenetre else 0
		posteA = time.monotonic()
		log.info("discordAppAccess : correction, %d messages sur %d postés, %d ms après le choix" % (
			postes, len(messages), (posteA - choisiA) * 1000))
		core.callLater(DELAI_CONTROLE, self._controlerCorrection, obj, lu[0], lu[0][:debut] + valeur, posteA)

	def _controlerCorrection(self, obj, avant, attendu, posteA):
		"""Au journal, le temps que Discord met à changer le mot. Pas changé au bout d'ATTENTE_CORRECTION : le son de faute."""
		lu = texteEtCurseur(obj) if repond(_lire(obj, "windowHandle")) else None
		ecoule = time.monotonic() - posteA
		if lu is not None and lu[0] != avant and lu[0].startswith(attendu):
			log.info("discordAppAccess : correction faite par Discord en %d ms" % (ecoule * 1000))
		elif ecoule < ATTENTE_CORRECTION:
			core.callLater(DELAI_CONTROLE, self._controlerCorrection, obj, avant, attendu, posteA)
		elif lu is not None and lu[0] == avant:
			log.warning("discordAppAccess : correction pas faite par Discord")
			jouerSonDeFaute()

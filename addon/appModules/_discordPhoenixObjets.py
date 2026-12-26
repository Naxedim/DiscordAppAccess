# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : objets NVDA corrigés.

Classes de recouvrement (régions, messages, boutons sans nom, fenêtres internes, interrupteurs, cases de menu, racine
qui porte le mode navigation) et ce qu'il faut pour les reconnaître. Choisies par
PartiePhoenix.chooseNVDAObjectOverlayClasses. C'est ce que NVDA dit au focus : en mode formulaire, et partout quand le
mode navigation est coupé (NVDA+alt+n).
"""

import re

import addonHandler
import api
import controlTypes
from logHandler import log
from NVDAObjects import NVDAObject

from appModules._discordCommun import _lire, estPhoenix
from appModules._discordPhoenixStructure import ROLES_REGION, estCourant
from appModules._discordReglages import modeNavigation

addonHandler.initTranslation()

Role = controlTypes.Role

ROLES_OPTION_DE_MENU = {Role.MENUITEM, Role.CHECKMENUITEM, Role.RADIOMENUITEM, Role.CHECKBOX}
# Au plus tant d'éléments parcourus dans un arbre (menu, rapport) : jamais de boucle sans fin.
ELEMENTS_MAX = 400
# Propriétés UIA (numéros fixes) où Phoenix met le rôle et les états qu'aurait l'élément dans une page web.
UIA_ARIA_ROLE = 30101
UIA_ARIA_PROPERTIES = 30102
# Ce qu'UIA ne sait pas dire (ce bouton ouvre un menu, ce lien est la page ouverte), Phoenix l'écrit dans la description
# avec les mots anglais de NVDA : NVDA les lisait tels quels, dans toutes les langues (relevés du 26/12).
MOTS_ANGLAIS = {
	"submenu", "opens dialog", "opens list", "opens grid", "opens tree", "current", "current page", "current step",
	"current location", "current date", "current time",
}


def proprieteWeb(obj, numero):
	"""Le texte d'une propriété web d'un élément (UIA_ARIA_ROLE, UIA_ARIA_PROPERTIES), ou None."""
	try:
		return obj._getUIACacheablePropertyValue(numero) or None
	except Exception:
		return None


def descriptionUtile(nom, description):
	"""Ce que la description d'un élément ajoute à son nom, ou None : rien si tous ses mots y sont déjà (« Envoyer un MP »
	pour « Envoyer un MP Personne »), la suite si elle le répète (« Retour », puis « Retour Alt Flèche vers la gauche »)."""
	texte, nom = (" ".join((t or "").split()) for t in (description, nom))
	if texte.lower() in MOTS_ANGLAIS or set(re.findall(r"\w+", texte.lower())) <= set(re.findall(r"\w+", nom.lower())):
		return None
	return texte[len(nom):].strip() if nom and texte.startswith(nom + " ") else texte


class ElementDePhoenix(NVDAObject):
	"""Tout élément de Phoenix : sa description sans mots anglais ni répétition, « page courante » sur le salon ouvert."""

	def _get_description(self):
		return descriptionUtile(self.name, super().description)

	def _get_isCurrent(self):
		if self.role == Role.LINK and estCourant(proprieteWeb(self, UIA_ARIA_PROPERTIES)):
			return controlTypes.IsCurrent.PAGE
		return super().isCurrent


class RegionDePhoenix(NVDAObject):
	"""Partie de la fenêtre que Phoenix marque comme une région : « Encadré des serveurs, navigation région » en y
	entrant, comme dans l'ancien Discord. NVDA disait « groupe » (journal du 26/12)."""

	def _get_role(self):
		return Role.REGION if proprieteWeb(self, UIA_ARIA_ROLE) == "region" else Role.LANDMARK

	def _get_landmark(self):
		region = proprieteWeb(self, UIA_ARIA_ROLE)
		return region if region != "region" else None


class MessageDePhoenix(NVDAObject):
	"""Un message : « article », comme dans l'ancien Discord. NVDA disait « groupe »."""

	def _get_role(self):
		return Role.ARTICLE


class ConteneurSansNom(NVDAObject):
	"""Le document et le groupe sans nom autour de la liste des messages : rien à en dire. NVDA disait « document », puis
	« groupe » : F6 pose le focus sur ce groupe un instant, avant le message."""

	def _get_presentationType(self):
		return self.presType_layout

	def reportFocus(self):
		pass


def classeDuConteneur(obj, role):
	"""La classe d'un groupe ou d'un document de Phoenix (région, message, sans nom), ou None."""
	if not (_lire(obj, "name") or "").strip():
		# Une région sans nom (les catégories d'émojis) se dit quand même, sauf « region », que NVDA tait aussi.
		if role == Role.GROUPING and proprieteWeb(obj, UIA_ARIA_ROLE) in ROLES_REGION - {"region"}:
			return RegionDePhoenix
		return ConteneurSansNom
	web = proprieteWeb(obj, UIA_ARIA_ROLE) if role == Role.GROUPING else None
	return MessageDePhoenix if web == "article" else RegionDePhoenix if web in ROLES_REGION else None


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


class OptionDeSousMenu(NVDAObject):
	"""Option de menu qui en ouvre un autre (« Rôles », « Inviter sur un serveur ») : « sous-menu », comme dans l'ancien
	Discord. Phoenix la donne réduite, puis développée : NVDA disait « Rôles réduit » (relevé du 26/12)."""

	def _get_sousMenuOuvert(self):
		return controlTypes.State.EXPANDED in super().states

	def _get_states(self):
		etats = set(super().states) - {controlTypes.State.EXPANDED, controlTypes.State.COLLAPSED}
		return etats | {controlTypes.State.HASPOPUP}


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
		# Dans un sous-menu (« Rôles ») : retour à l'option dépliée du menu qui l'a ouvert. Commentaire, pas
		# docstring : NVDA la montrerait dans l'aide de saisie (audit 1.3.4).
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
			if _lire(option, "name") == nom and _lire(option, "sousMenuOuvert"):
				return option
	return None


def sansNombres(texte):
	"""Le texte sans ses nombres ni le mot qui suit chacun (« 0 minute, 15 secondes » -> « #, # »)."""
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



def estRacinePhoenix(obj):
	"""L'élément UIA de la fenêtre Phoenix elle-même : c'est lui qui porte la page du mode navigation."""
	return estPhoenix(obj) and bool(_lire(obj, "UIAIsWindowElement")) and _lire(obj, "UIAElement") is not None


def documentPhoenixDuFocus():
	"""Le document du mode navigation de Phoenix qui contient le focus, ou None."""
	document = _lire(api.getFocusObject(), "treeInterceptor")
	return document if hasattr(document, "casesACocher") else None


class RacinePhoenix(NVDAObject):
	"""La fenêtre de Phoenix se lit comme une page web (mode navigation), comme l'ancien Discord."""

	def _get_shouldCreateTreeInterceptor(self):
		# Mode navigation désactivé dans les réglages de l'extension : pas de page, la navigation de Discord.
		return modeNavigation()

	def _get_treeInterceptorClass(self):
		if not modeNavigation():
			# NVDA+espace crée la page de force dès qu'un objet en a une (update(obj, force=True)), sans regarder
			# shouldCreateTreeInterceptor (joueur, 16/12 : la page revenait). Pas de classe, pas de page.
			raise NotImplementedError
		import importlib
		return importlib.import_module("appModules._discordPhoenixDocument").DocumentPhoenix


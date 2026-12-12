# -*- coding: utf-8 -*-
"""Discord : complète les menus et écrit un rapport de ce que NVDA voit (NVDA+alt+r)."""

import os
import time

import api
import appModuleHandler
import browseMode
import controlTypes
import globalVars
import inputCore
import ui
from logHandler import log
from NVDAObjects import NVDAObject
from scriptHandler import script

Role = controlTypes.Role

ROLES_A_COMPLETER = {
	Role.MENUITEM,
	Role.CHECKMENUITEM,
	Role.RADIOMENUITEM,
	Role.SLIDER,
}
ROLES_MENU = {Role.MENU, Role.POPUPMENU}
# Éléments où les flèches doivent aller à Discord, pas au curseur virtuel de NVDA.
ROLES_MODE_FORMULAIRE = ROLES_MENU | {Role.MENUITEM, Role.CHECKMENUITEM, Role.RADIOMENUITEM}

# Limites pour ne jamais bloquer NVDA sur un arbre énorme.
PROFONDEUR_MAX = 8
ELEMENTS_MAX = 400
# Délai minimal entre deux retours automatiques dans le menu, pour ne jamais tourner en rond.
DELAI_RETOUR = 1.0
# Seules touches notées dans la trace, et seulement dans un menu : jamais de texte tapé.
TOUCHES_NOTEES = {"upArrow", "downArrow", "leftArrow", "rightArrow", "escape", "enter", "space", "tab"}
# Au-delà, la trace repart de zéro.
TRACE_MAX = 200000
ROLES_OPTION = {Role.MENUITEM, Role.CHECKMENUITEM, Role.RADIOMENUITEM, Role.SLIDER}


def _lire(obj, attribut):
	try:
		return getattr(obj, attribut)
	except Exception:
		return None


def textesInternes(obj, profondeur=0, compte=None):
	"""Les textes contenus dans l'élément, dans l'ordre où ils apparaissent."""
	compte = [0] if compte is None else compte
	textes = []
	if profondeur >= PROFONDEUR_MAX:
		return textes
	for enfant in _lire(obj, "children") or []:
		compte[0] += 1
		if compte[0] > ELEMENTS_MAX:
			break
		nom = (_lire(enfant, "name") or "").strip()
		if nom:
			textes.append(nom)
		else:
			textes.extend(textesInternes(enfant, profondeur + 1, compte))
	return textes


def completer(nom, textes):
	"""Ajoute au nom les textes internes qu'il ne contient pas encore."""
	resultat = (nom or "").strip()
	for texte in textes:
		if texte.casefold() not in resultat.casefold():
			resultat = "%s, %s" % (resultat, texte) if resultat else texte
	return resultat


class ElementDeMenu(NVDAObject):
	def _get_name(self):
		nom = super().name
		try:
			return completer(nom, textesInternes(self))
		except Exception:
			log.debugWarning("discordAccess : lecture des textes du menu impossible", exc_info=True)
			return nom


def tracer(texte):
	"""Note ce qui arrive au focus, pour comprendre un blocage après coup."""
	try:
		dossier = os.path.join(globalVars.appArgs.configPath, "discordAccess-rapports")
		os.makedirs(dossier, exist_ok=True)
		chemin = os.path.join(dossier, "trace.txt")
		grand = os.path.isfile(chemin) and os.path.getsize(chemin) > TRACE_MAX
		with open(chemin, "w" if grand else "a", encoding="utf-8") as f:
			f.write("%s %s\n" % (time.strftime("%d %H:%M:%S"), texte))
	except Exception:
		log.debug("discordAccess : trace impossible", exc_info=True)


def optionsDuMenu(menu, profondeur=0, compte=None):
	"""Les options d'un menu, dans l'ordre affiché."""
	compte = [0] if compte is None else compte
	options = []
	if profondeur >= PROFONDEUR_MAX:
		return options
	for enfant in _lire(menu, "children") or []:
		compte[0] += 1
		if compte[0] > ELEMENTS_MAX:
			break
		if _lire(enfant, "role") in ROLES_OPTION:
			options.append(enfant)
		else:
			options.extend(optionsDuMenu(enfant, profondeur + 1, compte))
	return options


def rangDe(element, options):
	"""La position de l'élément parmi les options, ou None.

	NVDA ne juge pas égaux deux objets du même élément s'ils n'ont pas les mêmes surcouches :
	on compare donc aussi l'identifiant donné par Discord, puis le rôle et le nom.
	"""
	for rang, option in enumerate(options):
		if option == element:
			return rang
	identifiant = _lire(element, "IA2UniqueID")
	if identifiant is not None:
		for rang, option in enumerate(options):
			if _lire(option, "IA2UniqueID") == identifiant:
				return rang
	pareils = [
		rang
		for rang, option in enumerate(options)
		if _lire(option, "role") == _lire(element, "role") and _lire(option, "name") == _lire(element, "name")
	]
	return pareils[0] if len(pareils) == 1 else None


def voisineDuVolume(curseur, options, pas, avant):
	"""L'option à atteindre depuis le volume avec Flèche haut (pas=-1) ou bas (pas=1), ou None."""
	rang = rangDe(curseur, options)
	if rang is None:
		curseurs = [r for r, o in enumerate(options) if _lire(o, "role") == Role.SLIDER]
		rang = curseurs[0] if len(curseurs) == 1 else None
	# Le volume est parfois rangé dans un élément qui est lui-même l'option du menu.
	parent = _lire(curseur, "parent")
	for _ in range(PROFONDEUR_MAX):
		if rang is not None or parent is None or _lire(parent, "role") in ROLES_MENU:
			break
		rang = rangDe(parent, options)
		parent = _lire(parent, "parent")
	if rang is not None:
		return options[(rang + pas) % len(options)] if len(options) > 1 else None
	# Volume absent de la liste : on se repère sur l'option lue juste avant, située au-dessus.
	rang = rangDe(avant, options) if avant is not None else None
	if rang is None:
		return None
	return options[(rang + (1 if pas > 0 else 0)) % len(options)]


def detailDuMenu(curseur, options):
	"""Ce qu'il faut savoir quand le volume n'est pas retrouvé."""
	lignes = []
	for titre, obj in [("volume", curseur), ("parent", _lire(curseur, "parent"))] + [("option", o) for o in options]:
		role = _lire(obj, "role")
		lignes.append("  %s %s %r id=%r" % (titre, getattr(role, "name", role), _lire(obj, "name"), _lire(obj, "IA2UniqueID")))
	return "\n".join(lignes)


def menuParent():
	for ancetre in reversed(api.getFocusAncestors()):
		if _lire(ancetre, "role") in ROLES_MENU:
			return ancetre
	return None


class CurseurDeMenu(NVDAObject):
	"""Le volume dans un menu : gauche et droite le règlent, haut et bas changent d'option."""

	def _allerAOption(self, pas, gesture):
		menu = menuParent()
		if menu is None:
			gesture.send()
			return
		options = optionsDuMenu(menu)
		if rangDe(self, options) is None:
			tracer("volume absent de la liste :\n" + detailDuMenu(self, options))
		avant = getattr(_lire(self, "appModule"), "avantVolume", None)
		voisine = voisineDuVolume(self, options, pas, avant)
		if voisine is None:
			tracer("volume : option voisine introuvable parmi %d" % len(options))
			ui.message("Option voisine introuvable")
			return
		tracer("volume : passage à %r" % _lire(voisine, "name"))
		voisine.setFocus()

	@script(gesture="kb:upArrow")
	def script_optionPrecedente(self, gesture):
		self._allerAOption(-1, gesture)

	@script(gesture="kb:downArrow")
	def script_optionSuivante(self, gesture):
		self._allerAOption(1, gesture)


def decrire(obj):
	"""Une ligne qui résume ce que NVDA sait d'un élément."""
	role = _lire(obj, "role")
	etats = _lire(obj, "states") or set()
	morceaux = [
		"rôle=%s" % getattr(role, "name", role),
		"nom=%r" % _lire(obj, "name"),
	]
	for attribut, titre in (("description", "description"), ("value", "valeur")):
		valeur = _lire(obj, attribut)
		if valeur:
			morceaux.append("%s=%r" % (titre, valeur))
	if etats:
		morceaux.append("états=%s" % ",".join(sorted(str(getattr(e, "name", e)) for e in etats)))
	ia2 = _lire(obj, "IA2Attributes")
	if ia2:
		morceaux.append("ia2=%r" % ia2)
	return " ; ".join(morceaux)


def arbre(obj, profondeur=0, compte=None):
	"""Les lignes décrivant un élément et tout ce qu'il contient."""
	compte = [0] if compte is None else compte
	compte[0] += 1
	if compte[0] > ELEMENTS_MAX:
		return []
	lignes = ["  " * profondeur + decrire(obj)]
	if profondeur < PROFONDEUR_MAX:
		for enfant in _lire(obj, "children") or []:
			lignes.extend(arbre(enfant, profondeur + 1, compte))
	return lignes


def encoreAffiche(obj):
	"""Vrai si l'élément existe toujours à l'écran (menu pas refermé)."""
	place = _lire(obj, "location")
	if not place or not place[2] or not place[3]:
		return False
	return not any(getattr(e, "name", "") in ("DEFUNCT", "INVISIBLE") for e in _lire(obj, "states") or ())


def modeDe(obj):
	document = _lire(obj, "treeInterceptor")
	if not document:
		return "sans document virtuel"
	return "formulaire" if _lire(document, "passThrough") else "navigation"


def racineDuRapport(focus, ancetres):
	"""Le menu ouvert qui contient le focus, sinon le grand-parent du focus."""
	for obj in [focus] + list(reversed(ancetres)):
		if _lire(obj, "role") in ROLES_MENU:
			return obj
	parent = _lire(focus, "parent")
	return _lire(parent, "parent") or parent or focus


def texteDuRapport(focus, ancetres):
	lignes = ["Mode de NVDA : %s" % modeDe(focus), "", "Élément en cours :", decrire(focus), "", "Ancêtres (du plus loin au plus proche) :"]
	lignes.extend(decrire(a) for a in ancetres)
	lignes.extend(["", "Contenu :"])
	lignes.extend(arbre(racineDuRapport(focus, ancetres)))
	return "\n".join(lignes) + "\n"


class AppModule(appModuleHandler.AppModule):
	def chooseNVDAObjectOverlayClasses(self, obj, clsList):
		if _lire(obj, "role") in ROLES_A_COMPLETER:
			clsList.insert(0, ElementDeMenu)
		if _lire(obj, "role") == Role.SLIDER:
			clsList.insert(0, CurseurDeMenu)

	# Dernière option de menu lue, tant que le focus n'est pas parti ailleurs que dans le document.
	dernierElement = None
	# Option lue avant d'arriver sur le volume.
	avantVolume = None
	dernierRetour = 0.0
	# Nom et heure de l'option lue juste avant, pour les sous-menus.
	optionPrecedente = (None, 0.0)

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		inputCore.decide_executeGesture.register(self.noterTouche)

	def terminate(self):
		inputCore.decide_executeGesture.unregister(self.noterTouche)
		super().terminate()

	def noterTouche(self, gesture):
		"""Ne bloque jamais la touche : la note seulement."""
		try:
			touche = getattr(gesture, "mainKeyName", None)
			if touche in TOUCHES_NOTEES:
				focus = api.getFocusObject()
				if _lire(focus, "appModule") is self and _lire(focus, "role") in ROLES_OPTION | ROLES_MENU:
					tracer("touche %s sur %r" % (touche, _lire(focus, "name")))
		except Exception:
			log.debug("discordAccess : touche non notée", exc_info=True)
		return True

	def event_gainFocus(self, obj, nextHandler):
		role = _lire(obj, "role")
		tracer("focus %s %r" % (getattr(role, "name", role), _lire(obj, "name")))
		if role in ROLES_MODE_FORMULAIRE or (role == Role.SLIDER and self._dansUnMenu()):
			document = _lire(obj, "treeInterceptor")
			if document and not document.passThrough:
				document.passThrough = True
				browseMode.reportPassThrough(document)
		nom, quand = self.optionPrecedente
		self.optionPrecedente = (None, 0.0)
		if role in ROLES_MENU and nom and not _lire(obj, "name") and time.monotonic() - quand < DELAI_RETOUR:
			# Discord passe le focus au sous-menu sans nom : NVDA couperait le nom de l'option.
			ui.message("%s, sous-menu" % nom)
			return
		if role in ROLES_MODE_FORMULAIRE - ROLES_MENU:
			self.optionPrecedente = (_lire(obj, "name"), time.monotonic())
		nextHandler()
		if role in ROLES_MODE_FORMULAIRE - ROLES_MENU or (role == Role.SLIDER and self._dansUnMenu()):
			if role == Role.SLIDER:
				if _lire(self.dernierElement, "role") != Role.SLIDER:
					self.avantVolume = self.dernierElement
			self.dernierElement = obj
		elif role == Role.DOCUMENT:
			# Discord lâche parfois le focus sur la page alors que le menu est resté ouvert.
			if time.monotonic() - self.dernierRetour >= DELAI_RETOUR:
				self.retourDansLeMenu()

	def _dansUnMenu(self):
		return any(_lire(a, "role") in ROLES_MENU for a in api.getFocusAncestors())

	def retourDansLeMenu(self):
		element = self.dernierElement
		if element is None or not encoreAffiche(element):
			tracer("retour : aucune option encore affichée")
			return False
		self.dernierRetour = time.monotonic()
		tracer("retour vers %r" % _lire(element, "name"))
		try:
			element.setFocus()
		except Exception:
			log.debugWarning("discordAccess : retour dans le menu impossible", exc_info=True)
			return False
		return True

	@script(
		description="Discord : revenir sur la dernière option du menu",
		category="Discord",
		gesture="kb:NVDA+alt+m",
	)
	def script_retourMenu(self, gesture):
		if not self.retourDansLeMenu():
			ui.message("Aucun menu à retrouver")

	@script(
		description="Discord : écrire un rapport sur l'élément et le menu en cours",
		category="Discord",
		gesture="kb:NVDA+alt+r",
	)
	def script_rapport(self, gesture):
		try:
			dossier = os.path.join(globalVars.appArgs.configPath, "discordAccess-rapports")
			os.makedirs(dossier, exist_ok=True)
			chemin = os.path.join(dossier, "rapport-%s.txt" % time.strftime("%Y%m%d-%H%M%S"))
			texte = texteDuRapport(api.getFocusObject(), api.getFocusAncestors())
			with open(chemin, "w", encoding="utf-8") as f:
				f.write(texte)
		except Exception:
			log.error("discordAccess : rapport impossible", exc_info=True)
			ui.message("Rapport Discord impossible")
			return
		ui.message("Rapport Discord enregistré")

# -*- coding: utf-8 -*-
"""Discord : complète les menus et écrit un rapport de ce que NVDA voit (NVDA+alt+r)."""

import os
import time

import api
import appModuleHandler
import browseMode
import controlTypes
import globalVars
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

	# Dernière option de menu lue, tant que le focus n'est pas parti ailleurs que dans le document.
	dernierElement = None
	dernierRetour = 0.0

	def event_gainFocus(self, obj, nextHandler):
		role = _lire(obj, "role")
		if role in ROLES_MODE_FORMULAIRE:
			document = _lire(obj, "treeInterceptor")
			if document and not document.passThrough:
				document.passThrough = True
				browseMode.reportPassThrough(document)
		nextHandler()
		if role in ROLES_MODE_FORMULAIRE - ROLES_MENU or (role == Role.SLIDER and self._dansUnMenu()):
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
			return False
		self.dernierRetour = time.monotonic()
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

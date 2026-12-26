# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : lecture de la fenêtre par UIAutomation.

Tout ce qui interroge Phoenix pour la page du mode navigation est ici : lecture complète de l'arbre (une requête de
cache), sonde légère (enfants d'un élément seulement) et bilan des lectures au journal. Le document
(_discordPhoenixDocument) décide quand lire ; la page (_discordPhoenixPage) décide quoi écrire.
"""

import time

import controlTypes
from logHandler import log

from . import _discordPhoenixReperes as reperes
from . import _discordPhoenixStructure as structure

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
UIA_TEXTE_MODIFIABLE = 30040
UIA_VALUE = 30045
UIA_EXPAND_COLLAPSE = 30070
UIA_IS_SELECTED = 30079
UIA_TOGGLE = 30086
UIA_ARIA_ROLE = 30101
UIA_ARIA_PROPERTIES = 30102
UIA_HEADING_LEVEL = 30173
PROPRIETES = (
	UIA_RUNTIME_ID, UIA_CONTROL_TYPE, UIA_NAME, UIA_IS_KEYBOARD_FOCUSABLE, UIA_IS_ENABLED, UIA_CLASS_NAME,
	UIA_IS_PASSWORD, UIA_VALUE, UIA_EXPAND_COLLAPSE, UIA_IS_SELECTED, UIA_TOGGLE, UIA_ARIA_ROLE, UIA_ARIA_PROPERTIES,
	UIA_HEADING_LEVEL,
)
UIA_TYPE_INFOBULLE = 50022
TREE_SCOPE_SUBTREE = 7
TREE_SCOPE_ELEMENT_ET_ENFANTS = 3
# UIA_HeadingLevel1 vaut 80051, ... jusqu'à 80059.
NIVEAU_TITRE_1 = 80051
PROFONDEUR_MAX = 60
# Bilan au journal (niveau info) : nombre et durée des lectures, toutes les BILAN_TOUTES_LES secondes.
BILAN_TOUTES_LES = 60.0
# Lecture plus longue : une ligne au journal, pour la comparer aux blocages que Discord note lui-même
# (« foreground hang » de discord-desktop.log ; outil comparer_blocages.py). Le texte de la ligne est lu par
# cet outil : le changer des deux côtés.
SEUIL_LECTURE_LENTE = 0.5


def noterSiLente(quoi, duree):
	"""Au journal (info) si la lecture a duré au moins SEUIL_LECTURE_LENTE s ; la ligne est datée de sa fin."""
	if duree >= SEUIL_LECTURE_LENTE:
		log.info("discordAppAccess : lecture lente, %s, %d ms" % (quoi, duree * 1000))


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


def aUnTexte(element):
	"""Vrai si l'élément donne un texte où l'on écrit (motif Text d'UIA). Demandé en direct, pas dans la requête de cache :
	utile seulement aux listes déroulantes, une ou deux par page."""
	try:
		return element.GetCurrentPropertyValueEx(UIA_TEXTE_MODIFIABLE, True) is True
	except Exception:
		log.debugWarning("discordAppAccess : liste déroulante illisible", exc_info=True)
		return False


def _rolesPropres():
	"""Pour chaque propriété lue seulement sur certains rôles (rôle UIA d'origine, avant la bascule), ces rôles.
	Chaque propriété lue coûte un appel COM : sur ~950 éléments, surtout des textes et des groupes, lire les
	toutes les propriétés partout prenait l'essentiel des 230 ms d'une relecture (journal du 16/12). La page ne se
	sert de chacune que pour ces rôles (voir _discordPhoenixStructure.roleEtEtatsDeBascule et la page)."""
	return {
		UIA_TOGGLE: {Role.BUTTON, Role.CHECKBOX, Role.MENUITEM, Role.CHECKMENUITEM, Role.RADIOMENUITEM, Role.SPLITBUTTON},
		UIA_EXPAND_COLLAPSE: {Role.BUTTON, Role.COMBOBOX, Role.TREEVIEWITEM, Role.MENUITEM, Role.SPLITBUTTON},
		UIA_IS_SELECTED: {Role.TREEVIEWITEM, Role.LISTITEM, Role.TAB, Role.RADIOBUTTON, Role.DATAITEM},
		UIA_IS_PASSWORD: {Role.EDITABLETEXT},
		UIA_VALUE: {Role.EDITABLETEXT, Role.COMBOBOX, Role.SLIDER, Role.SPINBUTTON, Role.PROGRESSBAR},
		UIA_ARIA_ROLE: {Role.GROUPING},
		UIA_ARIA_PROPERTIES: {Role.LINK},
		UIA_HEADING_LEVEL: {Role.STATICTEXT},
	}


# Rôles sans état « indisponible » utile (on ne les active pas) : IsEnabled n'y est pas lu.
ROLES_SANS_ETAT = {"STATICTEXT", "GRAPHIC", "GROUPING", "LIST", "PANE", "WINDOW", "SEPARATOR"}
_ROLES_PROPRES = None


def noeudDe(element, profondeur=0):
	"""Un Noeud (avec ses enfants) d'après un élément UIA lu avec la requête de cache. Seules les propriétés
	utiles au rôle de l'élément sont lues (_rolesPropres)."""
	global _ROLES_PROPRES
	if _ROLES_PROPRES is None:
		_ROLES_PROPRES = _rolesPropres()
	propres = _ROLES_PROPRES
	roleBrut = roleUIA(_valeur(element, UIA_CONTROL_TYPE, int))
	if roleBrut == Role.COMBOBOX and aUnTexte(element):
		# Recherche (serveur, Ctrl+K, émojis) : une zone d'édition, comme au focus (ChampDeRecherchePhoenix).
		roleBrut = Role.EDITABLETEXT

	def lire(propriete, type_):
		return _valeur(element, propriete, type_) if roleBrut in propres[propriete] else None

	nom = _valeur(element, UIA_NAME, str) or ""
	focalisable = roleBrut != Role.STATICTEXT and bool(_valeur(element, UIA_IS_KEYBOARD_FOCUSABLE, bool))
	role, etats = structure.roleEtEtatsDeBascule(
		roleBrut, lire(UIA_TOGGLE, int), lire(UIA_EXPAND_COLLAPSE, int), bool(nom.strip())
	)
	if (focalisable or roleBrut.name not in ROLES_SANS_ETAT) and _valeur(element, UIA_IS_ENABLED, bool) is False:
		etats.add(State.UNAVAILABLE)
	if lire(UIA_IS_PASSWORD, bool):
		etats.add(State.PROTECTED)
	if lire(UIA_IS_SELECTED, bool):
		etats.add(structure.etatChoisi(role))
	niveau = lire(UIA_HEADING_LEVEL, int)
	if niveau and NIVEAU_TITRE_1 <= niveau <= NIVEAU_TITRE_1 + 8:
		# Le rôle reste celui de Phoenix (texte) : c'est la page qui en fait un titre (niveauDeTitre).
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
	return structure.Noeud(
		role,
		nom=nom,
		classe=_valeur(element, UIA_CLASS_NAME, str) or "",
		focalisable=focalisable,
		etats=etats,
		valeur=lire(UIA_VALUE, str) or None,
		enfants=enfants,
		element=element,
		rid=tuple(rid) if rid else None,
		niveau=niveau,
		roleWeb=lire(UIA_ARIA_ROLE, str) or None,
		courant=structure.estCourant(lire(UIA_ARIA_PROPERTIES, str)),
	)


def requeteDeCache():
	"""Toutes les propriétés de PROPRIETES, pour tout l'arbre sous l'élément."""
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


def requeteDeSonde():
	"""Identifiant, type et nom de l'élément et de ses enfants seulement."""
	import UIAHandler
	requete = UIAHandler.handler.clientObject.CreateCacheRequest()
	requete.AddProperty(UIA_RUNTIME_ID)
	requete.AddProperty(UIA_CONTROL_TYPE)
	requete.AddProperty(UIA_NAME)
	requete.TreeScope = TREE_SCOPE_ELEMENT_ET_ENFANTS
	requete.TreeFilter = UIAHandler.handler.clientObject.RawViewCondition
	return requete


def enfantsUIA(element):
	"""[(rid, nom, élément)] des enfants d'un élément lu avec la requête de sonde, dans l'ordre."""
	tableau = element.GetCachedChildren()
	enfants = []
	for rang in range(tableau.Length if tableau else 0):
		enfant = tableau.GetElement(rang)
		rid = _valeur(enfant, UIA_RUNTIME_ID, tuple)
		enfants.append((tuple(rid) if rid else None, _valeur(enfant, UIA_NAME, str) or "", enfant))
	return enfants


def signatureUIA(element):
	"""La signature (reperes.signatureDesEnfants) des enfants d'un élément lu avec la requête de sonde.

	Seuls le nombre, le premier et le dernier enfant comptent : eux seuls sont lus (la sonde tourne deux fois
	par seconde, la liste a souvent 50 messages ou plus). L'infobulle affichée, dernier enfant de la fenêtre, ne compte
	pas (reperes.signature non plus) : elle n'est pas dans la page, et faisait relire tout l'arbre à chaque bouton sous
	la souris, à l'arrivée et au départ (26/12)."""
	try:
		tableau = element.GetCachedChildren()
		nombre = tableau.Length if tableau else 0
		while nombre and _valeur(tableau.GetElement(nombre - 1), UIA_CONTROL_TYPE, int) == UIA_TYPE_INFOBULLE:
			nombre -= 1
	except Exception:
		nombre = 0
	if not nombre:
		return reperes.signatureDesEnfants([])

	def lire(rang):
		enfant = tableau.GetElement(rang)
		rid = _valeur(enfant, UIA_RUNTIME_ID, tuple)
		return (tuple(rid) if rid else None, _valeur(enfant, UIA_NAME, str) or "")

	premier = lire(0)
	return reperes.signatureDesBouts(nombre, premier, lire(nombre - 1) if nombre > 1 else premier)


def ridDe(obj):
	try:
		return tuple(obj.UIAElement.GetRuntimeId())
	except Exception:
		return None


class Bilan:
	"""Nombre et durée des lectures (complètes, sondes) et raisons des lectures complètes ; une ligne au journal
	toutes les BILAN_TOUTES_LES secondes, pour vérifier dans le journal du joueur ce que coûte la page."""

	def __init__(self):
		self._remettreAZero()

	def _remettreAZero(self):
		self.debut = time.monotonic()
		self.compteurs = {}
		self.raisons = {}

	def compter(self, quoi, duree, raison=None):
		nombre, total = self.compteurs.get(quoi, (0, 0.0))
		self.compteurs[quoi] = (nombre + 1, total + duree)
		if raison is not None:
			self.raisons[raison] = self.raisons.get(raison, 0) + 1

	def ligne(self):
		"""La ligne du bilan, ou None si BILAN_TOUTES_LES secondes ne sont pas passées. Remet à zéro."""
		duree = time.monotonic() - self.debut
		if duree < BILAN_TOUTES_LES:
			return None
		completes, dureeCompletes = self.compteurs.get("complete", (0, 0.0))
		sondes, dureeSondes = self.compteurs.get("sonde", (0, 0.0))
		zones, dureeZones = self.compteurs.get("zone", (0, 0.0))
		raisons = ", ".join("%s %d" % (raison, nombre) for raison, nombre in sorted(self.raisons.items()))
		etapes = ", ".join(
			"%s %d ms" % (etape, self._moyenne(etape) * 1000) for etape in ("uia", "noeuds", "page") if etape in self.compteurs
		)
		# Curseur dont l'élément a disparu pendant une relecture (Surveillance._retrouver) : seulement s'il y en a.
		curseur = ", ".join(
			"%s %d" % (mot, self.compteurs[quoi][0])
			for quoi, mot in (("parent", "replacé dans son parent"), ("perdu", "perdu")) if quoi in self.compteurs
		)
		self._remettreAZero()
		if not completes and not sondes and not zones:
			# Discord pas au premier plan : rien à dire (le journal du 16/12 avait une ligne vide par minute).
			return None
		return (
			"discordAppAccess : relecture légère, %d s : %d complètes (%d ms en moyenne%s ; %s), %d sondes (%.1f ms en moyenne)"
			% (
				duree, completes, dureeCompletes * 1000 / completes if completes else 0,
				" : " + etapes if etapes else "", raisons or "aucune", sondes, dureeSondes * 1000 / sondes if sondes else 0,
			)
			+ (", %d par zone (%.1f ms en moyenne)" % (zones, dureeZones * 1000 / zones) if zones else "")
			+ (" ; curseur " + curseur if curseur else "")
		)

	def _moyenne(self, quoi):
		nombre, total = self.compteurs.get(quoi, (0, 0.0))
		return total / nombre if nombre else 0.0

	def ecrire(self):
		ligne = self.ligne()
		if ligne is not None:
			log.info(ligne)

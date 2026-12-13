# -*- coding: utf-8 -*-
"""Discord App Access : complète les menus et écrit un rapport de ce que NVDA voit (NVDA+alt+r)."""

import os
import time

import addonHandler
import api
import appModuleHandler
import browseMode
import controlTypes
import core
import globalVars
import textInfos
import ui
from logHandler import log
from NVDAObjects import NVDAObject
from scriptHandler import script

addonHandler.initTranslation()

Role = controlTypes.Role

ROLES_A_COMPLETER = {
	Role.MENUITEM,
	Role.CHECKMENUITEM,
	Role.RADIOMENUITEM,
	Role.SLIDER,
}
ROLES_MENU = {Role.MENU, Role.POPUPMENU}
ROLES_OPTION_DE_MENU = {Role.MENUITEM, Role.CHECKMENUITEM, Role.RADIOMENUITEM}
# Éléments où les flèches doivent aller à Discord, pas au curseur virtuel de NVDA.
ROLES_MODE_FORMULAIRE = ROLES_MENU | ROLES_OPTION_DE_MENU

ROLES_BOUTON = {Role.BUTTON, Role.TOGGLEBUTTON}
# Classe du texte invisible que Discord place juste après un bouton sans nom (caméra, partage d'écran, activité).
CLASSE_ETIQUETTE = "hiddenVisually"
# Liste des serveurs : classe de chaque entrée, et nombre de parents remontés pour trouver l'arborescence.
CLASSE_ENTREE = "listItem_"
PROFONDEUR_LISTE = 15

# Dossier des rapports et de la trace, dans la configuration de NVDA.
DOSSIER_RAPPORTS = "discordAppAccess-reports"

# Limites pour ne jamais bloquer NVDA sur un arbre énorme.
PROFONDEUR_MAX = 8
ELEMENTS_MAX = 400
# Délai minimal entre deux retours automatiques dans le menu, pour ne jamais tourner en rond.
DELAI_RETOUR = 1.0
# Millisecondes : le temps que Discord reprenne le menu avant de recevoir la flèche, puis de répondre.
DELAI_TOUCHE = 100
DELAI_VERIFICATION = 700
# Au-delà, la trace repart de zéro.
TRACE_MAX = 200000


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


def elementSuivant(obj):
	suivant = _lire(obj, "next")
	if suivant is not None:
		return suivant
	freres = _lire(_lire(obj, "parent"), "children") or []
	for rang, frere in enumerate(freres[:-1]):
		if frere == obj:
			return freres[rang + 1]
	return None


def etiquetteCachee(obj):
	"""La phrase invisible qui suit un bouton sans nom, sinon None."""
	suivant = elementSuivant(obj)
	classe = (_lire(suivant, "IA2Attributes") or {}).get("class", "")
	if CLASSE_ETIQUETTE not in classe:
		return None
	return ", ".join(textesInternes(suivant)) or (_lire(suivant, "name") or "").strip() or None


class BoutonSansNom(NVDAObject):
	"""Au focus : le bouton prend pour nom la phrase placée sous lui."""

	def _get_name(self):
		nom = super().name
		if (nom or "").strip():
			return nom
		try:
			return etiquetteCachee(self) or nom
		except Exception:
			log.debugWarning("discordAppAccess : phrase du bouton illisible", exc_info=True)
			return nom


def nommerBoutons(champs, chercher):
	"""En lecture aux flèches : écrit la phrase à l'intérieur de chaque bouton vide.

	champs : le résultat de getTextWithFields. chercher(champ) rend la phrase du bouton, ou None.
	"""
	resultat = list(champs)
	rang = 0
	while rang < len(resultat):
		commande = resultat[rang]
		rang += 1
		if not isinstance(commande, textInfos.FieldCommand) or commande.command != "controlStart":
			continue
		champ = commande.field
		if champ.get("role") not in ROLES_BOUTON or (champ.get("name") or "").strip():
			continue
		niveau, fin = 1, rang
		while fin < len(resultat):
			autre = resultat[fin]
			if isinstance(autre, textInfos.FieldCommand):
				niveau += {"controlStart": 1, "controlEnd": -1}.get(autre.command, 0)
				if not niveau:
					break
			fin += 1
		dedans = resultat[rang:fin]
		if any(isinstance(m, str) and m.strip() for m in dedans):
			continue
		phrase = chercher(champ)
		if phrase:
			resultat[rang:fin] = [m for m in dedans if not isinstance(m, str)] + [phrase]
	return resultat


class TexteAvecBoutonsNommes:
	def getTextWithFields(self, formatConfig=None):
		champs = super().getTextWithFields(formatConfig)

		def chercher(champ):
			try:
				obj = self.obj.getNVDAObjectFromIdentifier(
					int(champ["controlIdentifier_docHandle"]), int(champ["controlIdentifier_ID"]))
				return etiquetteCachee(obj)
			except Exception:
				log.debugWarning("discordAppAccess : phrase du bouton illisible", exc_info=True)
				return None

		return nommerBoutons(champs, chercher)


def _classe(obj):
	return (_lire(obj, "IA2Attributes") or {}).get("class", "")


def listeServeurs(obj):
	"""L'arborescence des serveurs qui contient l'élément (ou qui est l'élément), sinon None."""
	for _ in range(PROFONDEUR_LISTE):
		if obj is None:
			return None
		if _lire(obj, "role") == Role.TREEVIEW:
			return obj
		obj = _lire(obj, "parent")
	return None


def premierFocalisable(obj, compte=None):
	"""Le premier élément de l'entrée qui accepte le focus, hors infobulle cachée."""
	compte = [0] if compte is None else compte
	for enfant in _lire(obj, "children") or []:
		compte[0] += 1
		if compte[0] > ELEMENTS_MAX:
			return None
		if CLASSE_ETIQUETTE in _classe(enfant):
			continue
		etats = _lire(enfant, "states") or ()
		if any(getattr(e, "name", "") == "FOCUSABLE" for e in etats):
			return enfant
		trouve = premierFocalisable(enfant, compte)
		if trouve is not None:
			return trouve
	return None


def elementServeur(obj, liste):
	"""Le serveur sur la ligne duquel se trouve le curseur, sinon le premier de la liste."""
	courant = obj
	for _ in range(PROFONDEUR_LISTE):
		if courant is None or courant == liste or CLASSE_ENTREE in _classe(courant):
			break
		courant = _lire(courant, "parent")
	return premierFocalisable(liste if courant is None else courant)


def lectureContinue():
	try:
		from speech.sayAll import SayAllHandler
		return SayAllHandler.isRunning()
	except Exception:
		return False


def suivreLeCurseur(tampon, info):
	"""Quand le curseur de NVDA arrive dans la liste des serveurs : mode formulaire sur le serveur."""
	try:
		obj = info.NVDAObjectAtStart
		liste = listeServeurs(obj)
		avant, tampon.dansLesServeurs = tampon.dansLesServeurs, liste is not None
		# Au chargement (None), en restant dans la liste ou en lecture continue : ne rien faire.
		if liste is None or avant is not False or tampon.passThrough or lectureContinue():
			return
		element = elementServeur(obj, liste)
		if element is None:
			tracer("serveurs : aucune entrée où poser le focus")
			return
		tracer("serveurs : mode formulaire sur %r" % _lire(element, "name"))
		element.setFocus()
		if not tampon.passThrough:
			tampon.passThrough = True
			browseMode.reportPassThrough(tampon)
	except Exception:
		log.debugWarning("discordAppAccess : liste des serveurs illisible", exc_info=True)


def completerTampon(base, texte):
	class TamponDiscord(base):
		TextInfo = texte
		dansLesServeurs = None

		def shouldPassThrough(self, obj, reason=None):
			if reason == controlTypes.OutputReason.FOCUS and listeServeurs(obj) is not None:
				self.dansLesServeurs = True
				return True
			return super().shouldPassThrough(obj, reason=reason)

		def _get_selection(self):
			return super()._get_selection()

		def _set_selection(self, info, *args, **kwargs):
			super()._set_selection(info, *args, **kwargs)
			suivreLeCurseur(self, info)

	return TamponDiscord


_tampons = {}


def tamponDiscord(base):
	"""La classe du document virtuel de NVDA : boutons nommés, mode formulaire sur les serveurs."""
	if base not in _tampons:
		texte = type("TexteDiscord", (TexteAvecBoutonsNommes, base.TextInfo), {})
		_tampons[base] = completerTampon(base, texte)
	return _tampons[base]


class DocumentDiscord(NVDAObject):
	def _get_treeInterceptorClass(self):
		base = super().treeInterceptorClass
		if not getattr(base, "TextInfo", None):
			return base
		return tamponDiscord(base)


class ElementDeMenu(NVDAObject):
	def _get_name(self):
		nom = super().name
		try:
			return completer(nom, textesInternes(self))
		except Exception:
			log.debugWarning("discordAppAccess : lecture des textes du menu impossible", exc_info=True)
			return nom


def tracer(texte):
	"""Note ce qui arrive au focus, pour comprendre un blocage après coup."""
	try:
		dossier = os.path.join(globalVars.appArgs.configPath, DOSSIER_RAPPORTS)
		os.makedirs(dossier, exist_ok=True)
		chemin = os.path.join(dossier, "trace.txt")
		grand = os.path.isfile(chemin) and os.path.getsize(chemin) > TRACE_MAX
		with open(chemin, "w" if grand else "a", encoding="utf-8") as f:
			f.write("%s %s\n" % (time.strftime("%d %H:%M:%S"), texte))
	except Exception:
		log.debug("discordAppAccess : trace impossible", exc_info=True)


def menuParent():
	for ancetre in reversed(api.getFocusAncestors()):
		if _lire(ancetre, "role") in ROLES_MENU:
			return ancetre
	return None


def aUnSousMenu(obj):
	return any(getattr(e, "name", "") == "HASPOPUP" for e in _lire(obj, "states") or ())


class CurseurDeMenu(NVDAObject):
	"""Le volume dans un menu : gauche et droite le règlent, haut et bas changent d'option.

	Discord ignore haut et bas tant que le potentiomètre a le focus. On rend le focus au menu,
	puis on envoie la flèche : c'est Discord qui choisit l'option et il ne perd pas sa place.
	"""

	def _flecheAuMenu(self, gesture):
		menu = menuParent()
		if menu is None:
			gesture.send()
			return
		tracer("volume : flèche rendue au menu")
		module = _lire(self, "appModule")
		if module is not None:
			module.menuSilencieux = time.monotonic()
		menu.setFocus()

		def verifier():
			if _lire(api.getFocusObject(), "role") in ROLES_MENU:
				tracer("volume : Discord est resté sur le menu")
				# Translators: Discord stayed on the menu after the arrow key; the user must press it again.
				ui.message(_("Menu, press the arrow again"))

		def envoyer():
			gesture.send()
			core.callLater(DELAI_VERIFICATION, verifier)

		core.callLater(DELAI_TOUCHE, envoyer)

	@script(gesture="kb:upArrow")
	def script_optionPrecedente(self, gesture):
		self._flecheAuMenu(gesture)

	@script(gesture="kb:downArrow")
	def script_optionSuivante(self, gesture):
		self._flecheAuMenu(gesture)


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


def moduleDUneAutreExtension(chemins, nosDossiers, charger):
	"""Le module discord.py d'une autre extension, s'il y en a un, chargé à part.

	NVDA ne charge qu'un module par application : celui du premier dossier de appModules.__path__.
	Pour que l'autre extension (Discord Message Hotkeys par exemple) continue de marcher, notre
	AppModule hérite du sien. chemins : appModules.__path__ ; nosDossiers : nos chemins à écarter ;
	charger(chemin) rend le module chargé.
	"""
	ecartes = {os.path.normcase(os.path.abspath(d)) for d in nosDossiers}
	for dossier in chemins:
		if os.path.normcase(os.path.abspath(dossier)) in ecartes:
			continue
		chemin = os.path.join(dossier, "discord.py")
		if not os.path.isfile(chemin):
			continue
		try:
			module = charger(chemin)
		except Exception:
			log.error("discordAppAccess : module Discord de %s illisible" % dossier, exc_info=True)
			continue
		if isinstance(getattr(module, "AppModule", None), type):
			log.info("discordAppAccess : fonctionne avec le module Discord de %s" % dossier)
			return module
	return None


def _chargerFichier(chemin):
	import importlib.util
	nom = "appModules._discordAppAccess_autre_%d" % (abs(hash(chemin)) % 100000)
	spec = importlib.util.spec_from_file_location(nom, chemin)
	module = importlib.util.module_from_spec(spec)
	spec.loader.exec_module(module)
	return module


def _baseDuModule():
	try:
		import appModules
		autre = moduleDUneAutreExtension(list(appModules.__path__), [os.path.dirname(os.path.abspath(__file__))], _chargerFichier)
	except Exception:
		log.error("discordAppAccess : recherche d'un autre module Discord impossible", exc_info=True)
		autre = None
	return autre.AppModule if autre is not None else appModuleHandler.AppModule


class AppModule(_baseDuModule()):
	def chooseNVDAObjectOverlayClasses(self, obj, clsList):
		suite = getattr(super(), "chooseNVDAObjectOverlayClasses", None)
		if suite is not None:
			suite(obj, clsList)
		if _lire(obj, "role") in ROLES_A_COMPLETER:
			clsList.insert(0, ElementDeMenu)
		if _lire(obj, "role") == Role.SLIDER:
			clsList.insert(0, CurseurDeMenu)
		if _lire(obj, "role") in ROLES_BOUTON:
			clsList.insert(0, BoutonSansNom)
		if _lire(obj, "role") == Role.DOCUMENT:
			clsList.insert(0, DocumentDiscord)

	# Dernière option de menu lue, tant que le focus n'est pas parti ailleurs que dans le document.
	dernierElement = None
	dernierRetour = 0.0
	# Option lue avant un menu sans nom : (nom, elle ouvre un sous-menu).
	optionPrecedente = (None, False)
	# Heure où l'extension a elle-même rendu le focus au menu : rien à annoncer.
	menuSilencieux = 0.0

	def event_gainFocus(self, obj, nextHandler):
		role = _lire(obj, "role")
		tracer("focus %s %r" % (getattr(role, "name", role), _lire(obj, "name")))
		if role in ROLES_MODE_FORMULAIRE or (role == Role.SLIDER and self._dansUnMenu()):
			document = _lire(obj, "treeInterceptor")
			if document and not document.passThrough:
				document.passThrough = True
				browseMode.reportPassThrough(document)
		if role in ROLES_MENU:
			if time.monotonic() - self.menuSilencieux < DELAI_RETOUR:
				self.menuSilencieux = 0.0
				return
			nom, sousMenu = self.optionPrecedente
			if nom and not _lire(obj, "name"):
				# Discord passe le focus à un menu sans nom : NVDA couperait le nom de l'option.
				# Translators: a menu option that opens a submenu; {name} is the option.
				ui.message(_("{name}, submenu").format(name=nom) if sousMenu else nom)
				return
		elif role in ROLES_OPTION_DE_MENU:
			self.optionPrecedente = (_lire(obj, "name"), aUnSousMenu(obj))
		else:
			self.optionPrecedente = (None, False)
		suite = getattr(super(), "event_gainFocus", None)
		if suite is not None:
			suite(obj, nextHandler)
		else:
			nextHandler()
		if role in ROLES_OPTION_DE_MENU or (role == Role.SLIDER and self._dansUnMenu()):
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
			log.debugWarning("discordAppAccess : retour dans le menu impossible", exc_info=True)
			return False
		return True

	@script(
		# Translators: input gesture description.
		description=_("Discord: return to the last menu option"),
		category="Discord",
		gesture="kb:NVDA+alt+m",
	)
	def script_retourMenu(self, gesture):
		if not self.retourDansLeMenu():
			# Translators: no Discord menu is open to return to.
			ui.message(_("No menu to return to"))

	@script(
		# Translators: input gesture description.
		description=_("Discord: write a report about the current element and menu"),
		category="Discord",
		gesture="kb:NVDA+alt+r",
	)
	def script_rapport(self, gesture):
		try:
			dossier = os.path.join(globalVars.appArgs.configPath, DOSSIER_RAPPORTS)
			os.makedirs(dossier, exist_ok=True)
			chemin = os.path.join(dossier, "rapport-%s.txt" % time.strftime("%Y%m%d-%H%M%S"))
			texte = texteDuRapport(api.getFocusObject(), api.getFocusAncestors())
			with open(chemin, "w", encoding="utf-8") as f:
				f.write(texte)
		except Exception:
			log.error("discordAppAccess : rapport impossible", exc_info=True)
			# Translators: the report file could not be written.
			ui.message(_("Discord report failed"))
			return
		# Translators: the report file was written.
		ui.message(_("Discord report saved"))

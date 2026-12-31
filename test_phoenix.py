# -*- coding: utf-8 -*-
"""Essais de la partie de Discord App Access pour la nouvelle application Discord (Phoenix), avec de faux modules NVDA."""

import builtins
import enum
import importlib.util
import os
import re
import sys
import tempfile
import time
import types
import unittest
import unittest.mock

ICI = os.path.dirname(os.path.abspath(__file__))
EXTENSION = os.path.join(ICI, "addon")
sys.path.insert(0, ICI)
# page_phoenix installe un faux controlTypes complet et charge la fabrique de page de l'extension.
import page_phoenix  # noqa: E402

Role = page_phoenix.Role
State = page_phoenix.State
pagePhoenix = page_phoenix.pagePhoenix
reperes = page_phoenix.reperes
structure = page_phoenix.structure
Noeud = pagePhoenix.Noeud


def _module(nom, **contenu):
	module = types.ModuleType(nom)
	module.__dict__.update(contenu)
	sys.modules[nom] = module
	return module


class _Base:
	pass


builtins._ = lambda texte: texte
_module("addonHandler", initTranslation=lambda: None, getCodeAddon=lambda: None)
_module("api", getFocusObject=lambda: None, getFocusAncestors=lambda: [])
_module("appModuleHandler", AppModule=_Base)
_module("globalVars", appArgs=types.SimpleNamespace(configPath=tempfile.gettempdir()))
_module("globalPluginHandler", GlobalPlugin=_Base)
_module("config", conf=types.SimpleNamespace(spec={}))
_module("ui", message=lambda texte: None)
_module("core", callLater=lambda delai, fonction, *args: None)
_journal = types.SimpleNamespace(info=lambda *a, **k: None, warning=lambda *a, **k: None, error=lambda *a, **k: None,
	debug=lambda *a, **k: None, debugWarning=lambda *a, **k: None)
_module("logHandler", log=_journal)
_module("NVDAObjects", NVDAObject=_Base)
_module("scriptHandler", getLastScriptRepeatCount=lambda: 0, script=lambda **k: (lambda f: f))
_module("appModules").__path__ = [os.path.join(EXTENSION, "appModules")]


def _charger(nom, chemin):
	spec = importlib.util.spec_from_file_location(nom, chemin)
	module = importlib.util.module_from_spec(spec)
	spec.loader.exec_module(module)
	return module


phoenix = _charger("phoenix_discord", os.path.join(EXTENSION, "appModules", "_discordPhoenix.py"))
# Pièces du module principal, chargées par lui (même objet que celui qu'il utilise).
objets = sys.modules["appModules._discordPhoenixObjets"]
ecriture = sys.modules["appModules._discordPhoenixEcriture"]


class Objet:
	def __init__(self, role=None, name="", windowClassName="Zed::Window", next=None):
		self.role, self.name, self.windowClassName, self.next = role, name, windowClassName, next


class Essais(unittest.TestCase):
	def test_bouton_sans_nom_prend_le_texte_suivant(self):
		texte = Objet(Role.STATICTEXT, "Caméra non disponible")
		self.assertEqual(objets.etiquetteSuivante(Objet(Role.BUTTON, next=texte)), "Caméra non disponible")

	def test_pas_de_nom_si_le_suivant_n_est_pas_un_texte(self):
		self.assertIsNone(objets.etiquetteSuivante(Objet(Role.BUTTON, next=Objet(Role.BUTTON, "Soundboard"))))
		self.assertIsNone(objets.etiquetteSuivante(Objet(Role.BUTTON)))

	def test_seulement_la_fenetre_phoenix(self):
		self.assertTrue(phoenix.estPhoenix(Objet()))
		self.assertFalse(phoenix.estPhoenix(Objet(windowClassName="Chrome_RenderWidgetHostHWND")))

	def test_overlay_seulement_dans_phoenix(self):
		app = phoenix.PartiePhoenix()
		liste = []
		app.chooseNVDAObjectOverlayClasses(Objet(Role.BUTTON), liste)
		self.assertEqual(liste, [phoenix.BoutonSansNom])
		liste = []
		app.chooseNVDAObjectOverlayClasses(Objet(Role.BUTTON, windowClassName="Chrome_WidgetWin_1"), liste)
		self.assertEqual(liste, [])

	def test_texte_d_un_champ_change(self):
		faits = []
		page = types.SimpleNamespace(champChange=lambda: faits.append("page"))
		for fenetre, attendu in (("Zed::Window", ["page", "suite"]), ("Chrome_WidgetWin_1", ["suite"])):
			faits.clear()
			obj = types.SimpleNamespace(windowClassName=fenetre, treeInterceptor=page)
			phoenix.PartiePhoenix().event_valueChange(obj, lambda: faits.append("suite"))
			self.assertEqual(faits, attendu)
		# Sans page (mode navigation désactivé) : NVDA suit quand même.
		faits.clear()
		obj.windowClassName, obj.treeInterceptor = "Zed::Window", None
		phoenix.PartiePhoenix().event_valueChange(obj, lambda: faits.append("suite"))
		self.assertEqual(faits, ["suite"])


class SansModeNavigation(unittest.TestCase):
	"""Ce que NVDA dit au focus : en mode formulaire, et partout quand le mode navigation est coupé (NVDA+alt+n)."""

	class Element:
		"""Un élément UIA de Phoenix ; web : ses propriétés web (rôle, puis propriétés)."""
		windowClassName, UIAElement, states, next, isCurrent = "Zed::Window", object(), frozenset(), None, "aucun"
		presType_layout, description = "disposition", "subMenu"

		def __init__(self, role=None, name="", web=()):
			self.role, self.name = role, name
			self.web = dict(zip((30101, 30102), web))

		def _getUIACacheablePropertyValue(self, numero):
			return self.web.get(numero, "")

	def _classes(self, *element, **web):
		liste = []
		phoenix.PartiePhoenix().chooseNVDAObjectOverlayClasses(self.Element(*element, **web), liste)
		self.assertIs(liste.pop(), objets.ElementDePhoenix)
		return liste

	def test_region_dite_comme_dans_l_ancien_discord(self):
		# Journal du 26/12 : « Encadré des serveurs, groupe » au lieu de « navigation région ».
		for web, role, landmark in (("navigation", Role.LANDMARK, "navigation"), ("main", Role.LANDMARK, "main"),
				("region", Role.REGION, None)):
			self.assertEqual(self._classes(Role.GROUPING, "Serveurs", web=(web,)), [objets.RegionDePhoenix])
			region = types.SimpleNamespace(_getUIACacheablePropertyValue=lambda numero, web=web: web)
			self.assertIs(objets.RegionDePhoenix._get_role(region), role)
			self.assertEqual(objets.RegionDePhoenix._get_landmark(region), landmark)
		self.assertEqual(self._classes(Role.GROUPING, "", web=("navigation",)), [objets.RegionDePhoenix])
		self.assertEqual(self._classes(Role.GROUPING, "Personne", web=("group",)), [])

	def test_message_dit_article(self):
		self.assertEqual(self._classes(Role.GROUPING, "Auteur , bonjour , 10:07", web=("article",)), [objets.MessageDePhoenix])
		self.assertIs(objets.MessageDePhoenix._get_role(None), Role.ARTICLE)

	def test_document_et_groupe_sans_nom_muets(self):
		for role, web in ((Role.DOCUMENT, "document"), (Role.GROUPING, "group"), (Role.GROUPING, "region")):
			self.assertEqual(self._classes(role, "", web=(web,)), [objets.ConteneurSansNom])
		self.assertEqual(self._classes(Role.DOCUMENT, "Aide"), [])
		self.assertEqual(objets.ConteneurSansNom._get_presentationType(self.Element()), "disposition")
		self.assertIsNone(objets.ConteneurSansNom.reportFocus(self.Element()))

	def test_description_sans_mots_anglais_ni_repetition(self):
		for nom, description, attendu in (
			("Plus", "subMenu", None), ("salon-1", "current page", None), ("Boîte", "opens dialog", None),
			("Envoyer un MP Personne", "Envoyer un MP", None), ("Retour", "Retour Alt Flèche vers la gauche", "Alt Flèche vers la gauche"),
			("Zoom", "Ajuste la taille.", "Ajuste la taille."), ("Personne", None, None), ("", "En ligne", "En ligne"),
		):
			self.assertEqual(objets.descriptionUtile(nom, description), attendu, nom)
		recouvert = type("Recouvert", (objets.ElementDePhoenix, self.Element), {})
		self.assertIsNone(recouvert(Role.BUTTON, "Plus")._get_description())

	def test_salon_ouvert_page_courante_au_focus(self):
		recouvert = type("Recouvert", (objets.ElementDePhoenix, self.Element), {})
		courante = page_phoenix.IsCurrent.PAGE
		self.assertIs(recouvert(Role.LINK, "salon-1", web=("link", "current=page"))._get_isCurrent(), courante)
		self.assertEqual(recouvert(Role.LINK, "salon-2", web=("link", "level=2"))._get_isCurrent(), "aucun")
		# Onglet des paramètres : « sélectionné » le dit déjà.
		self.assertEqual(recouvert(Role.TAB, "Voix", web=("tab", "current=page"))._get_isCurrent(), "aucun")


class CurseurDEcriture(unittest.TestCase):
	"""Touche Applications dans la zone d'écriture : clic droit sur le mot du curseur (menu du correcteur)."""

	class Info:
		def __init__(self, textes, rangs, rang):
			self.textes, self.rangs, self.rang = textes, rangs, rang

		def expand(self, unite):
			pass

		def move(self, unite, pas):
			self.rang += pas
			return pas

		@property
		def text(self):
			return self.textes[self.rang] if 0 <= self.rang < len(self.textes) else ""

		@property
		def boundingRects(self):
			return [self.rangs[self.rang]] if 0 <= self.rang < len(self.rangs) else []

	def _edition(self, rang):
		sys.modules.setdefault("textInfos", types.ModuleType("textInfos"))
		sys.modules["textInfos"].POSITION_CARET = "caret"
		sys.modules["textInfos"].UNIT_CHARACTER = "character"
		textes, rangs = ["b", "o", "n"], [(100, 10, 8, 20), (108, 10, 8, 20), (116, 10, 8, 20)]
		edition = types.SimpleNamespace(role=Role.EDITABLETEXT)
		edition.makeTextInfo = lambda position: self.Info(textes, rangs, rang)
		return edition

	def test_milieu_du_caractere_du_curseur(self):
		self.assertEqual(phoenix.positionDuCurseurDEcriture(self._edition(1)), (112, 20))

	def test_fin_de_mot_prend_le_caractere_d_avant(self):
		self.assertEqual(phoenix.positionDuCurseurDEcriture(self._edition(3)), (120, 20))

	def test_rien_hors_d_une_zone_d_edition(self):
		self.assertIsNone(phoenix.positionDuCurseurDEcriture(types.SimpleNamespace(role=Role.BUTTON)))


def _texte(nom):
	return Noeud(Role.STATICTEXT, nom)


def _fenetre():
	"""Une petite fenêtre Phoenix : serveurs, salon avec deux messages, boutons sans nom, zone d'édition."""
	entete = Noeud(Role.STATICTEXT, "Auteur 12:00", enfants=[
		Noeud(Role.BUTTON, "Auteur", focalisable=True, etats={State.COLLAPSED}),
		_texte("12:00"), _texte("lundi 14 décembre 2026 12:00"),
	])
	message = Noeud(Role.LISTITEM, "", enfants=[
		Noeud(Role.SEPARATOR, "14 décembre 2026", focalisable=True),
		Noeud(Role.GROUPING, "Auteur , bonjour 🙂 , 12:00", focalisable=True, rid=(9, 1), enfants=[
			entete,
			Noeud(Role.GROUPING, "bonjour 🙂\net la suite", enfants=[_texte("bonjour"), Noeud(Role.BUTTON, "🙂", focalisable=True)]),
		]),
	])
	return Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.PANE, "Discord", enfants=[
		Noeud(Role.GROUPING, "Serveurs", enfants=[Noeud(Role.TREEVIEW, "", enfants=[
			Noeud(Role.TREEVIEWITEM, "3 mentions, Serveur", focalisable=True, rid=(9, 2)),
			Noeud(Role.STATICTEXT, "Serveur", classe="mana-tooltip-text"),
			_texte("3"),
		])]),
		Noeud(Role.GROUPING, "Salon", enfants=[
			Noeud(Role.LIST, "Messages", enfants=[message]),
			Noeud(Role.EDITABLETEXT, "Envoyer un message", focalisable=True, rid=(9, 3)),
			Noeud(Role.BUTTON, "", focalisable=True), _texte("Caméra non disponible"),
		]),
	])])


correcteurModule = importlib.import_module("appModules._discordPhoenixCorrecteur")
communModule = importlib.import_module("appModules._discordCommun")


class FauxVerificateur:
	"""Correcteur sans Windows : les mots de FAUX sont des fautes."""
	FAUX = {"fautte", "avc"}

	def fautes(self, texte):
		resultat, rang = [], 0
		for mot in texte.split(" "):
			if mot in self.FAUX:
				resultat.append((rang, len(mot)))
			rang += len(mot) + 1
		return resultat


class ZoneDEcriture:
	"""Zone d'écriture : texte et curseur, lus par makeTextInfo comme dans NVDA."""

	class Info:
		def __init__(self, zone, debut, fin):
			self.zone, self.debut, self.fin = zone, debut, fin

		@property
		def text(self):
			return self.zone.texte[self.debut:self.fin]

		def setEndPoint(self, autre, quoi):
			self.fin = autre.debut

	def __init__(self, texte, curseur, fenetre="Zed::Window"):
		self.texte, self.curseur = texte, curseur
		self.role, self.windowClassName = Role.EDITABLETEXT, fenetre

	def makeTextInfo(self, position):
		if position == "caret":
			return self.Info(self, self.curseur, self.curseur)
		return self.Info(self, 0, len(self.texte))


class Correcteur(unittest.TestCase):
	def setUp(self):
		sys.modules.setdefault("textInfos", types.ModuleType("textInfos"))
		sys.modules["textInfos"].POSITION_ALL = "all"
		sys.modules["textInfos"].POSITION_CARET = "caret"

	def test_mot_autour_du_curseur(self):
		texte = "un test avc dé"
		self.assertEqual(correcteurModule.motAutour(texte, 9), (8, 11))
		self.assertEqual(correcteurModule.motAutour(texte, 11), (8, 11))  # juste après le mot
		self.assertIsNone(correcteurModule.motAutour("a  b", 2))
		# Caractère tapé au début d'une zone vide : position -1, aucun mot (erreur du 15/12).
		self.assertIsNone(correcteurModule.motAutour("", -1))
		self.assertIsNone(correcteurModule.motAutour("mot", -1))
		self.assertEqual(correcteurModule.motAutour("l'avion", 3), (0, 7))

	def test_langue_de_l_utilisateur_d_abord(self):
		self.assertEqual(correcteurModule.langues("de_DE", "fr-FR"), ["de-DE", "de", "fr-FR", "fr"])
		self.assertEqual(correcteurModule.langues("en", None), ["en"])
		# Langue choisie dans les paramètres : avant les autres, qui servent si Windows ne l'a plus.
		self.assertEqual(correcteurModule.langues("fr", "fr-FR", "en-US"), ["en-US", "en", "fr", "fr-FR"])

	def test_positions_avec_un_emoji(self):
		texte = "\U0001F600 avc"
		self.assertEqual(correcteurModule._enCaracteresPython(texte, [(3, 3)]), [(2, 3)])

	def test_messages_de_remplacement(self):
		c = correcteurModule
		messages = c.messagesDeRemplacement(2, 3, "é")
		self.assertEqual(messages[:4], [(c.WM_KEYDOWN, c.VK_DROITE, c.APPUI), (c.WM_KEYUP, c.VK_DROITE, c.RELACHE)] * 2)
		self.assertEqual([m[1] for m in messages[4:10]], [c.VK_RETOUR_ARRIERE] * 6)
		self.assertEqual(messages[10:], [(c.WM_CHAR, 0xE9, c.APPUI)])
		# Un émoji : ses deux unités UTF-16, une par WM_CHAR.
		self.assertEqual([m[1] for m in c.messagesDeRemplacement(0, 0, "\U0001F600")], [0xD83D, 0xDE00])

	def test_seule_la_fin_qui_change_est_refaite(self):
		c = correcteurModule
		self.assertEqual(c.partieAChanger("fautte", "faute"), (2, "e"))
		self.assertEqual(c.partieAChanger("bonjou", "bonjour"), (0, "r"))
		self.assertEqual(c.partieAChanger("faut", "fau"), (1, ""))
		self.assertEqual(c.partieAChanger("avc", "Avec"), (3, "Avec"))
		# « é » en deux caractères : la lettre et son accent sont refaits ensemble.
		self.assertEqual(c.partieAChanger("ete", "e\u0301te"), (3, "e\u0301te"))

	def test_message_de_molette(self):
		message, wParam, lParam = communModule.messageDeMolette(300, 500, 20)
		self.assertEqual((message, wParam >> 16, lParam & 0xFFFF, lParam >> 16), (0x020A, 2400, 300, 500))
		# Vers le bas : delta négatif sur 16 bits.
		self.assertEqual(communModule.messageDeMolette(300, 500, -5)[1] >> 16, (-600) & 0xFFFF)

	def test_mot_faux_au_curseur(self):
		zone = ZoneDEcriture("un test avc dé", 9)
		self.assertEqual(phoenix.motFautif(zone, FauxVerificateur()), ("un test avc dé", 9, 8, 11))
		self.assertIsNone(phoenix.motFautif(ZoneDEcriture("un test avc dé", 4), FauxVerificateur()))

	def test_mot_tape_verifie_a_l_espace(self):
		zone = ZoneDEcriture("un fautte ", 10)
		self.assertIsNotNone(phoenix.motFautif(zone, FauxVerificateur(), avantLeCurseur=True))

	def _taper(self, zone, ch):
		appels = []
		sys.modules["core"].callLater = lambda delai, fonction, *args: appels.append(fonction)
		try:
			phoenix.PartiePhoenix().event_typedCharacter(zone, lambda: appels.append("suite"), ch)
		finally:
			sys.modules["core"].callLater = lambda delai, fonction, *args: None
		return appels

	def test_frappe_verifiee_seulement_dans_phoenix(self):
		self.assertEqual(len(self._taper(ZoneDEcriture("fautte ", 7), " ")), 2)
		# Ancien Discord (Chromium) : rien de plus que NVDA, il signale ses fautes lui-même.
		self.assertEqual(self._taper(ZoneDEcriture("fautte ", 7, "Chrome_RenderWidgetHostHWND"), " "), ["suite"])
		self.assertEqual(self._taper(ZoneDEcriture("faut", 4), "t"), ["suite"])

	def _fauxTextInfos(self):
		module = sys.modules["textInfos"]

		class FormatField(dict):
			pass

		class FieldCommand:
			def __init__(self, command, field):
				self.command, self.field = command, field

		module.FormatField, module.FieldCommand = FormatField, FieldCommand
		return module

	def _lu(self, champs):
		"""Le texte lu, avec [faute] autour des mots marqués."""
		texte, faux = "", False
		for champ in champs:
			if isinstance(champ, str):
				texte += champ
			elif champ.command == "formatChange":
				nouveau = bool(champ.field.get("invalid-spelling"))
				if nouveau != faux:
					texte += "[" if nouveau else "]"
				faux = nouveau
		return texte

	def test_relecture_marque_chaque_faute(self):
		ti = self._fauxTextInfos()
		texte = "juse un test avc dé"
		fautes = [(0, 4), (13, 3)]
		self.assertEqual(self._lu(ecriture.marquerFautes([texte], 0, fautes)), "[juse] un test [avc] dé")
		# Une ligne lue à partir du milieu, avec un format de Phoenix gardé autour de la faute.
		gras = ti.FieldCommand("formatChange", ti.FormatField(bold=True))
		champs = ecriture.marquerFautes([gras, "st avc", "dé"], 10, fautes)
		self.assertEqual(self._lu(champs), "st [avc]dé")
		self.assertTrue(all(c.field.get("bold") for c in champs if not isinstance(c, str)))

	def test_faute_coupee_par_la_lecture(self):
		self._fauxTextInfos()
		# Lecture lettre par lettre : la lettre d'un mot faux est dans la faute, comme dans Chrome.
		self.assertEqual(self._lu(ecriture.marquerFautes(["v"], 14, [(13, 3)])), "[v]")
		self.assertEqual(self._lu(ecriture.marquerFautes(["un"], 5, [(13, 3)])), "un")

	def test_remplacement_poste_tout_d_un_coup(self):
		envois, plus_tard = [], []
		sys.modules["winUser"] = types.SimpleNamespace(getForegroundWindow=lambda: 7, setForegroundWindow=lambda h: None)
		module = phoenix.moduleCorrecteur()
		ancien = phoenix.posterMessages
		phoenix.posterMessages = lambda fenetre, messages: envois.append((fenetre, messages)) or len(messages)
		sys.modules["core"].callLater = lambda delai, fonction, *args: plus_tard.append((delai, fonction, args))
		try:
			zone = ZoneDEcriture("un fautte dé", 4)
			zone.windowHandle = 7
			with unittest.mock.patch.object(phoenix, "repond", lambda fenetre: True):
				phoenix.PartiePhoenix()._appliquerCorrection(
					zone, FauxVerificateur(), "fautte", ("remplacer", "faute"), None, time.monotonic())
		finally:
			phoenix.posterMessages = ancien
			sys.modules["core"].callLater = lambda delai, fonction, *args: None
		self.assertEqual(envois, [(7, module.messagesDeRemplacement(5, 2, "e"))])
		# Rien d'attendu avant l'envoi ; ensuite, seulement le contrôle.
		self.assertEqual([(delai, f.__name__) for delai, f, _a in plus_tard], [(phoenix.DELAI_CONTROLE, "_controlerCorrection")])

	def _corriger(self, zone, devant, repond=lambda fenetre: True, avantChaque=None):
		"""Choisit « faute » pour « fautte », horloge et réveils simulés. Rend (touches parties à, sons de faute, fenêtre mise devant)."""
		horloge, file, envois, sons, misesDevant = [100.0], [], [], [], []
		sys.modules["winUser"] = types.SimpleNamespace(
			getForegroundWindow=lambda: 7 if horloge[0] - 100 >= devant else 1, setForegroundWindow=misesDevant.append)

		def poster(fenetre, messages):
			envois.append(round((horloge[0] - 100) * 1000))
			return len(messages)
		zone.windowHandle = 7
		with unittest.mock.patch.object(phoenix, "repond", repond), \
			unittest.mock.patch.object(phoenix, "posterMessages", poster), \
			unittest.mock.patch.object(phoenix, "jouerSonDeFaute", lambda: sons.append(1)), \
			unittest.mock.patch.object(phoenix.time, "monotonic", lambda: horloge[0]), \
			unittest.mock.patch.object(sys.modules["core"], "callLater", lambda delai, f, *a: file.append((delai, f, a))):
			phoenix.PartiePhoenix()._appliquerCorrection(zone, FauxVerificateur(), "fautte", ("remplacer", "faute"), None, 100.0)
			while file:
				delai, fonction, args = file.pop(0)
				horloge[0] += delai / 1000
				if avantChaque is not None:
					avantChaque(horloge[0] - 100, envois)
				fonction(*args)
		return envois, len(sons), misesDevant

	def test_correction_des_que_discord_est_devant(self):
		# Joueur, 31/12 : remplacement parfois lent. Il attendait 250 ms, puis encore 250.
		zone = ZoneDEcriture("un fautte dé", 4)

		def discordCorrige(_temps, envois):
			if envois:
				zone.texte = "un faute dé"
		envois, sons, misesDevant = self._corriger(zone, 0.03, avantChaque=discordCorrige)
		self.assertEqual((len(envois), sons, misesDevant), (1, 0, [7]))
		self.assertLess(envois[0], 60)

	def test_correction_attend_le_curseur_d_ecriture(self):
		zone = ZoneDEcriture("un fautte dé", 0)

		def curseurRevient(temps, envois):
			if temps > 0.1:
				zone.curseur = 4
			if envois:
				zone.texte = "un faute dé"
		envois, sons, _misesDevant = self._corriger(zone, 0, avantChaque=curseurRevient)
		self.assertEqual((len(envois), sons), (1, 0))

	def test_correction_impossible_signalee(self):
		# Texte changé pendant le menu : rien n'est remplacé. Discord qui ne fait rien des touches : jamais renvoyées.
		self.assertEqual(self._corriger(ZoneDEcriture("autre chose", 4), 0)[:2], ([], 1))
		envois, sons, _misesDevant = self._corriger(ZoneDEcriture("un fautte dé", 4), 0)
		self.assertEqual((len(envois), sons), (1, 1))

	def test_zone_d_ecriture_seulement_dans_phoenix(self):
		class Uia:
			role = Role.EDITABLETEXT

			def __init__(self, fenetre):
				self.windowClassName = fenetre

			def _get_TextInfo(self):
				return object

		for fenetre, attendu in (("Zed::Window", True), ("Chrome_RenderWidgetHostHWND", False)):
			classes = []
			phoenix.PartiePhoenix().chooseNVDAObjectOverlayClasses(Uia(fenetre), classes)
			self.assertEqual(phoenix.ZoneDEcriturePhoenix in classes, attendu)

	def test_recherche_en_zone_d_edition(self):
		# Joueur, 26/12 : « pour rechercher dans le serveur, cela serait mieux un champ d'édition ». Une liste de choix des
		# paramètres n'a pas de texte (relevé du 26/12) : elle reste une liste déroulante.
		class Uia:
			role, windowClassName, UIATextPattern, TextInfo = Role.COMBOBOX, "Zed::Window", None, None

			def _get_TextInfo(self):
				return "texte de NVDA"

		class Champ(Uia):
			UIATextPattern = object()
			states = frozenset({State.FOCUSABLE, State.EXPANDED})

		for objet, attendu in ((Champ(), [phoenix.ChampDeRecherchePhoenix]), (Uia(), [])):
			classes = []
			phoenix.PartiePhoenix().chooseNVDAObjectOverlayClasses(objet, classes)
			self.assertEqual(classes, attendu)
		recherche = type("Recherche", (phoenix.ChampDeRecherchePhoenix, Champ), {})()
		self.assertIs(recherche._get_role(), Role.EDITABLETEXT)
		self.assertEqual(recherche._get_states(), {State.FOCUSABLE})
		# Pas de fautes d'orthographe : ni à la relecture, ni à la frappe.
		self.assertEqual(recherche._get_TextInfo(), "texte de NVDA")
		self.assertIsNone(phoenix.motFautif(recherche, None))
		# NVDA dit déjà les caractères d'une zone d'édition : pas deux fois. Sur un résultat, l'extension les dit.
		recherche.role = Role.EDITABLETEXT
		self.assertFalse(phoenix.dansUneRecherche(recherche))
		fenetre = types.SimpleNamespace(role=Role.DIALOG, children=[recherche], windowClassName="Zed::Window")
		self.assertTrue(phoenix.dansUneRecherche(types.SimpleNamespace(role=Role.LISTITEM, parent=fenetre)))

	def test_recherche_en_zone_d_edition_dans_la_page(self):
		lecture = importlib.import_module("appModules._discordPhoenixLecture")

		class Element:
			def __init__(self, texte):
				self.texte = texte

			def GetCachedPropertyValueEx(self, propriete, ignorer):
				return {lecture.UIA_CONTROL_TYPE: 50003, lecture.UIA_NAME: "Rechercher", lecture.UIA_EXPAND_COLLAPSE: 1,
					lecture.UIA_IS_KEYBOARD_FOCUSABLE: True}.get(propriete)

			def GetCurrentPropertyValueEx(self, propriete, ignorer):
				if self.texte is None:
					raise OSError("élément disparu")
				return self.texte

			def GetCachedChildren(self):
				return None

		ancien = lecture.roleUIA
		lecture.roleUIA = lambda type_: Role.COMBOBOX
		try:
			for texte, role, etats in ((True, Role.EDITABLETEXT, set()), (False, Role.COMBOBOX, {State.EXPANDED}),
					(None, Role.COMBOBOX, {State.EXPANDED})):
				noeud = lecture.noeudDe(Element(texte))
				self.assertIs(noeud.role, role)
				self.assertEqual(noeud.etats & {State.EXPANDED, State.COLLAPSED}, etats)
		finally:
			lecture.roleUIA = ancien

	def test_entree_vide_le_mot_tape(self):
		# Après l'envoi, NVDA collait le dernier mot du message envoyé au premier mot du suivant.
		appels = []
		ancien = sys.modules.get("speech")
		sys.modules["speech"] = types.SimpleNamespace(clearTypedWordBuffer=lambda: appels.append("vidé"))
		try:
			zone = object.__new__(phoenix.ZoneDEcriturePhoenix)
			zone.script_envoyer(types.SimpleNamespace(send=lambda: appels.append("Entrée")))
		finally:
			if ancien is None:
				del sys.modules["speech"]
			else:
				sys.modules["speech"] = ancien
		self.assertEqual(appels, ["Entrée", "vidé"])
		self.assertEqual(phoenix.ZoneDEcriturePhoenix._ZoneDEcriturePhoenix__gestures["kb:enter"], "envoyer")

	def test_selection_lue_quand_phoenix_l_a_appliquee(self):
		# Juste après la frappe, Phoenix applique Ctrl+Maj+gauche en retard : la sélection est relue jusqu'à ce
		# qu'elle change, puis dite une fois.
		class Place:
			def __init__(self, debut, fin):
				self.debut, self.fin = debut, fin

			def compareEndPoints(self, autre, quoi):
				return (self.debut - autre.debut) if quoi == "startToStart" else (self.fin - autre.fin)

		lectures = [Place(14, 14), Place(14, 14), Place(14, 14), Place(10, 14)]
		dits, attentes = [], []
		anciens = {nom: sys.modules.get(nom) for nom in ("speech", "textInfos")}
		sys.modules["speech"] = types.SimpleNamespace(clearTypedWordBuffer=lambda: None,
			speakSelectionChange=lambda avant, apres: dits.append((avant.debut, apres.debut, apres.fin)))
		sys.modules["textInfos"] = types.SimpleNamespace(POSITION_SELECTION="selection")
		sys.modules["core"].callLater = lambda delai, fonction, *args: attentes.append(delai) or fonction(*args)
		try:
			zone = object.__new__(phoenix.ZoneDEcriturePhoenix)
			zone.makeTextInfo = lambda position: lectures.pop(0)
			zone.script_selection(types.SimpleNamespace(send=lambda: None))
		finally:
			sys.modules["core"].callLater = lambda delai, fonction, *args: None
			for nom, module in anciens.items():
				if module is None:
					sys.modules.pop(nom, None)
				else:
					sys.modules[nom] = module
		self.assertEqual(dits, [(14, 10, 14)])
		self.assertEqual(len(attentes), 3)

	def test_selection_pas_lue_si_discord_est_fige(self):
		envois, attentes, dits = [], [], []
		zone = object.__new__(phoenix.ZoneDEcriturePhoenix)
		zone.makeTextInfo = lambda position: self.fail("lecture de Discord figé")
		with unittest.mock.patch.object(ecriture, "repond", lambda fenetre: False), \
				unittest.mock.patch.dict(sys.modules, speech=types.SimpleNamespace(clearTypedWordBuffer=lambda: None),
					textInfos=types.SimpleNamespace(POSITION_SELECTION="selection"), ui=types.SimpleNamespace(message=dits.append)), \
				unittest.mock.patch.object(ecriture.core, "callLater", lambda *a: attentes.append(a)):
			zone.script_selection(types.SimpleNamespace(send=lambda: envois.append(1)))
			self.assertEqual((envois, attentes, len(dits)), ([1], [], 1))
			# Figé après la touche : quelques essais espacés, puis plus rien.
			ecriture._numeroDeSelection = 3
			essais = ecriture.ESSAIS_SELECTION
			while essais is not None:
				del attentes[:]
				zone._annoncerSelection(None, essais, 3)
				essais = attentes[0][3] if attentes else None
				envois.append(1)
		self.assertEqual((len(envois), len(dits)), (1 + 5 + 1, 1))

	@unittest.skipUnless(sys.platform == "win32", "correcteur de Windows")
	def test_vrai_correcteur_de_windows(self):
		import ctypes
		ctypes.windll.ole32.CoInitialize(None)
		try:
			verificateur = correcteurModule.Correcteur(["fr-FR", "fr", "en-US", "en"])
		except OSError:
			self.skipTest("aucun dictionnaire")
		texte = "un test avc dé fautte" if verificateur.langue.startswith("fr") else "a tset"
		self.assertTrue(verificateur.fautes(texte))
		if verificateur.langue.startswith("fr"):
			self.assertIn("faute", verificateur.suggestions("fautte"))


class Page(unittest.TestCase):
	def setUp(self):
		self.page = pagePhoenix.construirePage(_fenetre())
		self.lignes = page_phoenix.montrer(self.page).split("\n")

	def test_lignes_comme_une_page(self):
		self.assertEqual(self.lignes, [
			"[navigation « Serveurs »] [treeview] [treeviewitem] 3 mentions, Serveur",
			"[main « Salon »] [list de 1 readonly] [separator] 14 décembre 2026",
			"[listitem] [article] [heading 3] Auteur 12:00",
			"bonjour [button] 🙂",
			"et la suite",
			"[editabletext « Envoyer un message »]",
			"[button] Caméra non disponible",
		])

	def test_page_remplacee_liberee_tout_de_suite(self):
		"""Une page abandonnée ne doit pas attendre le ramasse-miettes : elle tient un élément UIA par noeud, et elle est
		refaite plusieurs fois par minute (26/12 : tout restait en mémoire)."""
		import gc
		import weakref
		racine = _fenetre()
		noeuds, pile = [], [racine]
		while pile:
			noeud = pile.pop()
			noeuds.append(weakref.ref(noeud))
			pile.extend(noeud.enfants)
		del noeud
		gc.collect()
		actif = gc.isenabled()
		gc.disable()
		try:
			page = pagePhoenix.construirePage(racine)
			self.assertIn("bonjour", page.texte)
			del page, racine
			self.assertEqual([n() for n in noeuds if n() is not None], [])
		finally:
			if actif:
				gc.enable()

	def test_lignes_couvrent_le_texte(self):
		for numero, debut in enumerate(self.page.debutsDeLigne):
			fin = self.page.ligneDe(debut)[1]
			self.assertTrue(self.page.texte[debut:fin].endswith("\n"), numero)
			self.assertEqual(self.page.ligneDe(fin - 1), (debut, fin))

	def test_rapport_sans_rien_de_personnel(self):
		"""Le rapport NVDA+alt+r entier, tel qu'il est écrit (joueur, 16 et 26/12) : aucun mot venu de Discord."""
		module, _envois = _documentPhoenix()
		rapport = sys.modules["appModules._discordPhoenixRapport"]
		racine = _fenetre()
		mots, pile = set(), [racine]
		while pile:
			noeud = pile.pop()
			mots.update(re.findall(r"\w{3,}", "%s %s" % (noeud.brut or "", noeud.valeur or "")))
			pile.extend(noeud.enfants)
		document = module.DocumentPhoenix.__new__(module.DocumentPhoenix)
		document._relire = lambda: None
		document._racine, document._page = racine, self.page
		document._selection = (self.page.texte.index("bonjour"),) * 2
		focus = Objet(Role.BUTTON, "xX_Personne.Une-42_Xx 🦊")
		focus.description, focus.value, focus.UIAAutomationId = "Joue à Partie secrète", "personne@exemple.fr", "user-123456789012"
		focus.UIAClassName, focus.children = "Zed::Button", [Objet(Role.STATICTEXT, "Serveur caché\nsalon-1")]
		mots.update(re.findall(r"\w{3,}", "xX_Personne.Une-42_Xx Joue Partie secrète personne@exemple.fr user-123456789012 "
			"Serveur caché salon-1 salon-2"))
		ancien, rapport.documentPhoenixDuFocus = rapport.documentPhoenixDuFocus, lambda: document
		try:
			texte = phoenix.texteDuRapport(focus, [Objet(Role.WINDOW, "#salon-2 | Serveur caché - Discord")])
		finally:
			rapport.documentPhoenixDuFocus = ancien
		self.assertGreater(len(mots), 20)
		self.assertEqual([mot for mot in mots if re.search(r"\b%s\b" % re.escape(mot), texte)], [])
		# Chaque nom ne contient que ce que le masquage écrit (la classe vient du programme).
		for nom in re.findall(r"'([^']*)'", re.sub("classe='.*?'", "", texte)) + re.findall(r"« (.*?) »", texte):
			self.assertRegex(nom, r"^(m\d+[,:]?|0([:./]0)*[,:]?|[*…,: ]|\\n)*$")
		# Ce qui sert à comprendre le problème reste.
		for attendu in ("classe='Zed::Button'", "[heading 3]", "(curseur à la ligne 4)", "Arbre de Phoenix vu par NVDA :"):
			self.assertIn(attendu, texte)

	def test_rapport_de_discord_fige(self):
		# Audit 1.4.2 : jusqu'à 400 éléments demandés à Discord figé. Seulement la page déjà lue.
		rapport = importlib.import_module("appModules._discordPhoenixRapport")
		focus = types.SimpleNamespace(windowHandle=5)
		document = types.SimpleNamespace(texteDuRapport=lambda: "page déjà lue\n")
		repond = [False]
		with unittest.mock.patch.object(rapport, "repond", lambda fenetre: repond[0]), \
				unittest.mock.patch.object(rapport, "documentPhoenixDuFocus", lambda: document), \
				unittest.mock.patch.object(rapport, "decrire", lambda obj: self.fail("lecture de Discord figé")):
			texte = rapport.texteDuRapport(focus, [focus])
		self.assertEqual(texte.count("\n"), 3)
		self.assertIn("page déjà lue", texte)
		# Figé en route : l'arbre s'arrête au test suivant.
		lus = []
		racine = types.SimpleNamespace(children=[types.SimpleNamespace(children=[], n=n) for n in range(100)], n=-1)
		with unittest.mock.patch.object(rapport, "repond", lambda fenetre: False), \
				unittest.mock.patch.object(rapport, "decrire", lambda obj: lus.append(1) or "élément"):
			lignes = rapport.arbre(racine)
		self.assertEqual((len(lus), len(lignes)), (rapport.ELEMENTS_ENTRE_DEUX_TESTS - 1, rapport.ELEMENTS_ENTRE_DEUX_TESTS))

	def test_texte_sur_plusieurs_lignes(self):
		# Audit 1.3.4 : un « \n » dans un texte n'était pas compté, NVDA lisait deux lignes comme une.
		zone = Noeud(Role.EDITABLETEXT, "Envoyer un message", valeur="ligne un\nligne deux", focalisable=True)
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[zone]))
		debut = page.texte.index("ligne un")
		self.assertEqual(page.texte[slice(*page.ligneDe(debut))], "ligne un\n")
		suite = page.texte.index("ligne deux")
		self.assertEqual(page.texte[slice(*page.ligneDe(suite))], "ligne deux\n")
		for numero, depart in enumerate(page.debutsDeLigne):
			self.assertTrue(page.texte[depart:page.ligneDe(depart)[1]].endswith("\n"), numero)
		# La zone d'édition couvre ses deux lignes.
		champ = [f for f in page.fiches if f.champ and f.champ.get("role") == Role.EDITABLETEXT][0]
		self.assertLessEqual(champ.debut, debut)
		self.assertGreater(champ.fin, suite)

	def test_messages_voisins_distincts_pour_nvda(self):
		# Audit 1.3.4 : deux messages aux champs identiques, NVDA ne disait pas « article » de l'un à l'autre.
		messages = [Noeud(Role.LISTITEM, "", rid=(1, n), enfants=[Noeud(Role.GROUPING, "Auteur , message , 12:00",
			focalisable=True, rid=(2, n), enfants=[_texte("message")])]) for n in range(2)]
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Messages",
			enfants=messages)]))
		articles = [f.champ for f in page.fiches if f.champ and f.champ.get("role") == Role.ARTICLE]
		self.assertEqual(len(articles), 2)
		self.assertNotEqual(articles[0]["uniqueID"], articles[1]["uniqueID"])

	def test_message_modifie_pas_un_titre(self):
		# Joueur, 16/12 (Phoenix 2.0.101652) : le texte d'un message modifié, dans un groupe du même nom avec
		# « (modifié) », était un titre 2 ; l'ancien Discord n'en fait pas un titre.
		texte = Noeud(Role.GROUPING, "Texte du message", enfants=[_texte("Texte du message"),
			Noeud(Role.STATICTEXT, "Modifié : date", enfants=[_texte("(modifié)")])])
		message = Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.GROUPING, "Auteur , Texte du message , 12:00",
			focalisable=True, enfants=[texte])])
		# Dans la partie principale (le salon), où la règle « texte au début d'une partie du même nom » joue.
		salon = Noeud(Role.GROUPING, "Salon", enfants=[Noeud(Role.LIST, "Messages", enfants=[message]),
			Noeud(Role.EDITABLETEXT, "Envoyer un message", focalisable=True)])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.GROUPING, "",
			enfants=[salon])]))
		roles = [f.champ.get("role") for f in page.fiches if f.champ]
		self.assertIn(Role.ARTICLE, roles)
		self.assertIn("main", [f.champ.get("landmark") for f in page.fiches if f.champ])
		self.assertNotIn(Role.HEADING, roles)
		self.assertIn("Texte du message", page.texte)

	def test_chaque_champ_a_des_etats(self):
		# NVDA+F7 fait states.copy() : un champ sans « states » le faisait planter (audit 1.3.4).
		for fiche in self.page.fiches:
			if fiche.champ is not None:
				self.assertIsInstance(fiche.champ.get("states"), set, fiche.champ)

	def test_champs_bien_imbriques(self):
		profondeur = 0
		for element in self.page.champsEntre(0, len(self.page.texte)):
			if isinstance(element, tuple):
				profondeur += 1 if element[0] == "start" else -1
				self.assertGreaterEqual(profondeur, 0)
		self.assertEqual(profondeur, 0)

	def test_morceau_de_ligne_garde_ses_conteneurs(self):
		debut, fin = self.page.ligneDe(self.page.texte.index("bonjour"))
		champs = [e[1] for e in self.page.champsEntre(debut, fin) if isinstance(e, tuple) and e[0] == "start"]
		self.assertEqual(champs[0]["name"], "Salon")
		self.assertFalse(champs[0]["_startOfNode"])

	def test_retrouver_un_element_par_son_identifiant(self):
		fiche = self.page.parRid[(9, 3)]
		self.assertEqual(fiche.champ["role"], Role.EDITABLETEXT)
		self.assertTrue(fiche.champ["alwaysReportName"])
		message = self.page.parRid[(9, 1)]
		self.assertIn("bonjour", self.page.texte[message.debut:message.fin])

	def test_touches_rapides(self):
		titres = reperes.fichesDuType(self.page, "heading", "next", None)
		self.assertEqual(len(titres), 1)
		regions = reperes.fichesDuType(self.page, "landmark", "next", None)
		self.assertEqual([f.champ["name"] for f in regions], ["Serveurs", "Salon"])
		boutons = reperes.fichesDuType(self.page, "button", "previous", len(self.page.texte))
		self.assertEqual(self.page.texte[boutons[0].debut:boutons[0].fin], "Caméra non disponible")
		for type_ in ("table", "visitedLink", "blockQuote"):
			for direction in ("next", "previous", "up"):
				self.assertEqual(reperes.fichesDuType(self.page, type_, direction, 3), [])
		self.assertEqual(reperes.fichesDuType(self.page, "unvisitedLink", "next", None),
			reperes.fichesDuType(self.page, "link", "next", None))

	def test_touche_rapide_sur_l_element_pas_sur_l_espace(self):
		# Audit 1.4.2 : au milieu d'une ligne, K, B et F mettaient le curseur sur l'espace d'avant.
		message = Noeud(Role.GROUPING, "", roleWeb="paragraph", enfants=[Noeud(Role.STATICTEXT, "Voir "),
			Noeud(Role.LINK, "le site", focalisable=True, rid=(4, 1)), Noeud(Role.STATICTEXT, " et "),
			Noeud(Role.LINK, "la page", focalisable=True, rid=(4, 2)), Noeud(Role.STATICTEXT, ".")])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[
			Noeud(Role.LIST, "Messages", enfants=[Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.GROUPING, "Auteur , message",
				focalisable=True, roleWeb="article", enfants=[message])])])]))
		self.assertIn("Voir le site et la page", page.texte)
		self.assertNotIn("  ", page.texte)
		liens = reperes.fichesDuType(page, "link", "next", None)
		self.assertEqual([page.texte[f.debut:f.fin] for f in liens], ["le site", "la page"])
		# Le lien ne contient pas l'espace : NVDA ne le dit pas avant d'y être.
		champs = page.champsEntre(*page.ligneDe(liens[0].debut))
		rang = next(n for n, e in enumerate(champs) if isinstance(e, tuple) and e[1].get("role") == Role.LINK)
		self.assertEqual((champs[rang - 1][-1], champs[rang + 1]), (" ", "le site"))

	def test_conteneur_autour_du_curseur(self):
		# Audit 1.3.4 : virgule et Maj+virgule ne connaissaient que les régions.
		decalage = self.page.texte.index("bonjour")
		autour = reperes.fichesDuType(self.page, "container", "up", decalage)
		self.assertEqual([f.champ["role"] for f in autour], [Role.ARTICLE, Role.LIST])

	def test_element_focalisable_autour_du_curseur(self):
		decalage = self.page.texte.index("bonjour")
		autour = reperes.fichesDuType(self.page, "focusable", "up", decalage)
		self.assertEqual(autour[0].noeud.rid, (9, 1))

	def test_page_vide(self):
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, ""))
		self.assertEqual(page.texte, "\n")
		self.assertEqual(page.ligneDe(0), (0, 1))
		self.assertEqual(page.champsEntre(0, 1), ["\n"])

	def test_haut_de_la_liste_des_messages(self):
		# Phoenix charge les anciens messages quand on fait défiler : repérer le curseur sur le premier message.
		page = pagePhoenix.construirePage(_fenetre())
		article = [f for f in page.fiches if f.champ and f.champ.get("role") == Role.ARTICLE][0]
		self.assertEqual(reperes.listeEnHaut(page, article.debut).noeud.nom, "Messages")
		self.assertIsNotNone(reperes.listeEnHaut(page, article.debut - 1))
		edition = [f for f in page.fiches if f.noeud.role == Role.EDITABLETEXT][0].debut
		self.assertIsNone(reperes.listeEnHaut(page, edition))
		self.assertIsNone(reperes.listeEnHaut(page, 0))

	def test_chargement_des_les_premiers_messages(self):
		messages = [Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.GROUPING, "Auteur , message %d , 12:0%d" % (n, n),
			focalisable=True, enfants=[_texte("message %d" % n)])]) for n in range(1, 6)]
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.PANE, "Discord", enfants=[
			Noeud(Role.GROUPING, "Salon", enfants=[Noeud(Role.LIST, "Messages", enfants=messages)])])]))
		articles = [f for f in page.fiches if f.champ and f.champ.get("role") == Role.ARTICLE]
		self.assertEqual(len(articles), 5)
		self.assertEqual([reperes.listeEnHaut(page, a.debut) is not None for a in articles],
			[True, True, True, False, False])
		# Revenir aux messages récents : les 3 derniers.
		self.assertEqual([reperes.listeEnBas(page, a.debut) is not None for a in articles],
			[False, False, True, True, True])

	def _salonEtMembres(self, bouton=False):
		messages = [Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.GROUPING, "Auteur , message %d , 12:0%d" % (n, n),
			focalisable=True, enfants=[_texte("message %d" % n)])]) for n in range(1, 4)]
		membres = Noeud(Role.LIST, "Membres", enfants=[Noeud(Role.LISTITEM, "Personne %d" % n, focalisable=True,
			enfants=[_texte("Personne %d" % n)]) for n in range(1, 4)])
		racine = Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.PANE, "Discord", enfants=[
			Noeud(Role.GROUPING, "Salon", enfants=[Noeud(Role.LIST, "Messages", enfants=messages),
				Noeud(Role.EDITABLETEXT, "Écrire", focalisable=True)]), membres])])
		if bouton:
			self.assertTrue(reperes.ajouterBoutonRecents(racine, "Aller aux messages récents"))
		return pagePhoenix.construirePage(racine)

	def test_bouton_des_messages_recents(self):
		# Phoenix n'a pas de bouton pour revenir aux récents : la page en met un juste après les messages.
		page = self._salonEtMembres(bouton=True)
		bouton = reperes.boutonRecents(page)
		self.assertEqual(page.texte[bouton.debut:bouton.fin].strip(), "Aller aux messages récents")
		self.assertEqual(bouton.champ["role"], Role.BUTTON)
		dernier = reperes.dernierMessage(page)
		self.assertIn("message 3", page.texte[dernier.debut:dernier.fin])
		self.assertLessEqual(dernier.fin, bouton.debut)
		edition = [f for f in page.fiches if f.noeud.role == Role.EDITABLETEXT][0]
		self.assertLessEqual(bouton.fin, edition.debut)
		self.assertIsNone(reperes.boutonRecents(self._salonEtMembres()))

	def test_dans_la_liste_des_messages(self):
		# Ctrl+Fin ne ramène aux récents que depuis les messages (ou le bouton), jamais depuis les membres.
		page = self._salonEtMembres(bouton=True)
		self.assertEqual(reperes.listeDesMessages(page).noeud.nom, "Messages")
		self.assertTrue(reperes.dansLaListeDesMessages(page, page.texte.index("message 2")))
		self.assertTrue(reperes.dansLaListeDesMessages(page, reperes.boutonRecents(page).debut))
		self.assertFalse(reperes.dansLaListeDesMessages(page, page.texte.index("Personne 2")))
		edition = [f for f in page.fiches if f.noeud.role == Role.EDITABLETEXT][0]
		self.assertFalse(reperes.dansLaListeDesMessages(page, edition.debut))

	def test_haut_d_une_liste_sans_message(self):
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Salons", enfants=[
			Noeud(Role.LISTITEM, "salon-1", focalisable=True), Noeud(Role.LISTITEM, "salon-2", focalisable=True)])]))
		self.assertIsNone(reperes.listeEnHaut(page, page.texte.index("salon-1")))

	def test_bords_d_une_liste_d_amis(self):
		# Liste coupée par Phoenix : défiler vers le bas sur les 3 derniers, vers le haut sur les 3 premiers.
		amis = [Noeud(Role.LISTITEM, enfants=[Noeud(Role.BUTTON, "Personne %d" % n, focalisable=True)]) for n in range(1, 11)]
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Amis", enfants=amis)]))
		sens = [reperes.bordDeListe(page, page.texte.index("Personne %d\n" % n))[1] for n in range(1, 11)]
		self.assertEqual(sens, [1, 1, 1, 0, 0, 0, 0, -1, -1, -1])
		# Liste courte (salons) ou liste de messages : rien.
		courte = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Salons", enfants=amis[:4])]))
		self.assertEqual(reperes.bordDeListe(courte, courte.texte.index("Personne 4"))[1], 0)
		messages = pagePhoenix.construirePage(_fenetre())
		article = [f for f in messages.fiches if f.champ and f.champ.get("role") == Role.ARTICLE][0]
		self.assertEqual(reperes.bordDeListe(messages, article.debut)[1], 0)

	def test_panneau_du_bas_avec_nom_et_statut(self):
		# Nom, pseudo et statut dans le bouton du profil ; micro coupé : infobulle « Ne plus … » non lue.
		profil = Noeud(Role.BUTTON, "Profil et statut", focalisable=True, etats={State.COLLAPSED},
			enfants=[Noeud(Role.STATICTEXT, "Personne"), Noeud(Role.STATICTEXT, "En ligne")])
		panneau = Noeud(Role.GROUPING, "Panneau", enfants=[
			profil, Noeud(Role.SWITCH, "Rendre muet", focalisable=True), Noeud(Role.STATICTEXT, "Ne plus rendre muet"),
			Noeud(Role.BUTTON, "Options", focalisable=True)])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[panneau]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		self.assertEqual([l for l in lignes if l], ["Profil et statut", "Personne", "En ligne", "Rendre muet", "Options"])

	def test_profil_titres_et_badges(self):
		# Profil (fenêtre de Phoenix) : « Membre depuis » titre 2 puis la date ; badges un par ligne.
		profil = Noeud(Role.WINDOW, "Profil de Personne", focalisable=True, enfants=[
			_texte("Profil de Personne"),
			Noeud(Role.GROUPING, "Badges", enfants=[
				Noeud(Role.LINK, "Badge un", focalisable=True), _texte("Badge un. 7 ans"),
				Noeud(Role.LINK, "Badge deux", focalisable=True), _texte("Badge deux. 3 jeux")]),
			Noeud(Role.GROUPING, "Membre depuis", enfants=[_texte("Membre depuis"), _texte("15 oct. 2019")]),
		])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.PANE, "Discord"), profil]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		self.assertEqual([l for l in lignes if l][-6:],
			["Badge un", "Badge un. 7 ans", "Badge deux", "Badge deux. 3 jeux", "Membre depuis", "15 oct. 2019"])
		titre = [f for f in page.fiches if f.champ and f.champ.get("role") == Role.HEADING and f.noeud.nom == "Membre depuis"]
		self.assertEqual(titre[0].champ.get("level"), 2)

	def test_bouton_a_menu_dans_une_fenetre_pas_un_titre(self):
		# « Ton statut » dans la fenêtre du profil : un bouton, pas un titre 3 comme une catégorie de salons.
		statut = Noeud(Role.BUTTON, "Statut: En ligne", focalisable=True, etats={State.COLLAPSED},
			enfants=[_texte("NOUVEAU")])
		fenetre = Noeud(Role.WINDOW, "Profil", focalisable=True, enfants=[
			Noeud(Role.LIST, "", enfants=[Noeud(Role.LISTITEM, "", enfants=[statut]), Noeud(Role.LISTITEM, "", enfants=[
				Noeud(Role.BUTTON, "Autre", focalisable=True)])])])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.PANE, "Discord"), fenetre]))
		self.assertFalse([f for f in page.fiches if f.champ and f.champ.get("role") == Role.HEADING])
		statut.nom = "Orbs NOUVEAU"
		statut.enfants = [_texte("nouveau")]
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.PANE, "Discord"), fenetre]))
		self.assertNotIn("\nnouveau", page.texte)

	def test_boutons_du_meme_nom_une_fois(self):
		# Carte d'un jeu : quatre boutons « Voir le profil du jeu » dans la carte, un seul écrit.
		carte = Noeud(Role.BUTTON, "Personne Jeu", focalisable=True, etats={State.COLLAPSED}, enfants=[
			_texte("Personne")] + [Noeud(Role.BUTTON, "Voir le jeu", focalisable=True) for _ in range(4)])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[carte]))
		self.assertEqual(page.texte.count("Voir le jeu"), 1)

	def _lignes(self, *enfants):
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=list(enfants)))
		return [ligne for ligne in page_phoenix.montrer(page).split("\n") if ligne]

	def test_activite_et_tag_d_un_ami(self):
		# Relevé du 26/12 : « Jeu » seul au lieu de « Joue à Jeu », et le tag de serveur (une icône sans nom) nulle part.
		def activite():
			return Noeud(Role.GROUPING, "Joue à Jeu", enfants=[_texte("Jeu"), _texte("Jeu")])
		ami = Noeud(Role.LISTITEM, "", enfants=[
			_texte("Personne"), Noeud(Role.STATICTEXT, "Tag du serveur : XX", enfants=[Noeud(Role.GRAPHIC, "")]), activite()])
		vocal = Noeud(Role.LISTITEM, "", enfants=[_texte("Ami"), Noeud(Role.GROUPING, "Dans un salon vocal (salon)", enfants=[
			_texte("Dans un salon vocal"), _texte("salon")])])
		amis = Noeud(Role.STATICTEXT, "Amis", niveau=1)
		self.assertEqual([l.replace("[listitem] ", "") for l in self._lignes(amis, ami, vocal)], [
			"[heading 1] Amis", "Personne", "Tag du serveur : XX", "Joue à Jeu", "Ami", "Dans un salon vocal (salon)"])
		# Dans la liste des conversations : à la suite du lien, sans le tag.
		prive = Noeud(Role.LINK, "Personne (message privé), En ligne", focalisable=True, enfants=[
			Noeud(Role.GRAPHIC, "pseudo, En ligne"), _texte("Personne"), activite()])
		self.assertEqual(self._lignes(prive), ["[link] Personne (message privé), En ligne Joue à Jeu"])
		# Une partie titrée (« Membre depuis », la date) garde ses deux textes.
		self.assertEqual(self._lignes(Noeud(Role.GROUPING, "Membre depuis", enfants=[_texte("Membre depuis"), _texte("hier")])),
			["[région « Membre depuis »] [heading 2] Membre depuis", "hier"])

	def test_titre_du_jeu_dans_un_bouton_de_la_carte(self):
		# Colonne « En cours » : le titre n'était que dans l'un des boutons « Voir le jeu », dont le nom ne le dit pas.
		def voir(*textes):
			return Noeud(Role.BUTTON, "Voir le jeu", focalisable=True, enfants=[_texte(t) for t in textes])
		carte = Noeud(Role.BUTTON, "Personne Joue sur Console", focalisable=True, etats={State.COLLAPSED}, enfants=[
			_texte("Personne"), voir("Joue sur Console"), voir(), voir("Titre du jeu"), _texte("2 h")])
		self.assertEqual(self._lignes(carte), [
			"[button collapsed] Personne Joue sur Console", "Titre du jeu", "2 h [button] Voir le jeu"])

	def test_carte_de_lien_des_parametres(self):
		# Un lien qui contient un titre et du texte, avec ses propres liens : le titre, puis le reste sur sa ligne.
		def titre(texte):
			return Noeud(Role.STATICTEXT, texte, niveau=2)
		self.assertEqual(self._lignes(Noeud(Role.LINK, "Appareils", focalisable=True, enfants=[titre("Appareils"), _texte("5 appareils connectés")])),
			["[heading 2] [link] Appareils", "5 appareils connectés"])
		carte = Noeud(Role.LINK, "Statut", focalisable=True, enfants=[
			titre("Statut"), _texte("Respecte les "), Noeud(Role.LINK, "Conditions", focalisable=True), _texte(" et la "),
			Noeud(Role.LINK, "Charte", focalisable=True), _texte(".")])
		self.assertEqual(self._lignes(carte), ["[heading 2] [link] Statut", "Respecte les [link] Conditions et la [link] Charte ."])

	def test_resultats_de_la_navigation_rapide(self):
		# Ctrl+K : les résultats sont dans un groupe de la liste, sans rien dedans.
		def resultat(nom, choisi=False):
			return Noeud(Role.LISTITEM, nom, etats={State.SELECTED} if choisi else ())
		liste = Noeud(Role.LIST, "Résultats", enfants=[Noeud(Role.PANE, "Résultats", focalisable=True, enfants=[
			_texte("Récents"), resultat("salon-1, Serveur", True), resultat("salon-2, Serveur")])])
		self.assertEqual(self._lignes(liste), ["[list de 2 readonly] Récents",
			"[listitem selected] salon-1, Serveur", "[listitem] salon-2, Serveur"])

	def test_rubriques_d_un_profil_titres_2(self):
		# Demande du joueur (15/12), gardée quand Phoenix les marque de niveau 3.
		def rubrique(nom):
			return Noeud(Role.GROUPING, nom, roleWeb="region", enfants=[
				Noeud(Role.STATICTEXT, nom, niveau=3, enfants=[_texte(nom)]), _texte("hier")])
		profil = Noeud(Role.GROUPING, "Profil", roleWeb="complementary", enfants=[
			Noeud(Role.STATICTEXT, "Profil", niveau=2), rubrique("Membre depuis"), rubrique("Note")])
		titres = [ligne for ligne in self._lignes(profil) if "heading" in ligne]
		self.assertEqual([ligne[ligne.index("[heading"):] for ligne in titres],
			["[heading 2] Profil", "[heading 2] Membre depuis", "[heading 2] Note"])

	def test_barre_de_titre_de_windows_pas_lue(self):
		barre = Noeud(Role.TITLEBAR, "", focalisable=True, enfants=[Noeud(Role.MENUBAR, "Système", focalisable=True, enfants=[
			Noeud(Role.MENUITEM, "Système", focalisable=True)]), Noeud(Role.BUTTON, "Réduire", focalisable=True)])
		self.assertEqual(self._lignes(barre, _texte("Amis"), Noeud(Role.BUTTON, "Minimiser", focalisable=True)),
			["Amis", "[button] Minimiser"])

	def test_salon_ouvert_page_courante(self):
		self.assertTrue(structure.estCourant("level=2;current=page"))
		for autre in (None, "", "level=2", "current=location", "haspopup=menu"):
			self.assertFalse(structure.estCourant(autre))
		liens = [Noeud(Role.LINK, "salon-1", focalisable=True, courant=True), Noeud(Role.LINK, "salon-2", focalisable=True)]
		self.assertEqual(self._lignes(*liens), ["[link page courante] salon-1", "[link] salon-2"])

	def test_sigle_d_un_serveur_sans_icone(self):
		def barre(*textes):
			page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.PANE, "Discord",
				enfants=[_texte(t) for t in textes])]))
			return [ligne for ligne in page.texte.split("\n") if ligne]
		self.assertEqual(barre("SN", "Serveur Neutre"), ["Serveur Neutre"])
		self.assertEqual(barre("S&N", "Serveur & Neutre"), ["Serveur & Neutre"])
		self.assertEqual(barre("OK", "Serveur Neutre"), ["OK", "Serveur Neutre"])

	def test_regions_donnees_par_phoenix(self):
		# Page Amis : la colonne « En cours » et les onglets sont dans la partie principale ; la touche D n'y allait pas.
		principale = Noeud(Role.GROUPING, "Amis", roleWeb="main", enfants=[
			Noeud(Role.GROUPING, "Amis", roleWeb="navigation", enfants=[Noeud(Role.TAB, "Tous", focalisable=True)]),
			Noeud(Role.GROUPING, "Personne", roleWeb="group", enfants=[_texte("Personne"), _texte("hier")]),
			Noeud(Role.GROUPING, "En cours", roleWeb="complementary", enfants=[
				_texte("rien"), Noeud(Role.GROUPING, "Membre depuis", roleWeb="region", enfants=[_texte("Membre depuis"), _texte("hier")]),
				Noeud(Role.GROUPING, "Paramètres du volume", roleWeb="region", enfants=[
					Noeud(Role.SLIDER, "Volume", focalisable=True, valeur="50%")])])])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.PANE, "Discord", enfants=[principale])]))
		regions = [(f.champ["landmark"], f.champ.get("name")) for f in reperes.fichesDuType(page, "landmark", "next", None)]
		self.assertEqual(regions, [("main", "Amis"), ("navigation", "Amis"), ("complementary", "En cours")])

	def test_liste_des_membres_region_et_noms(self):
		# Région qui commence par un texte à son nom : reste une région (complémentaire pour les membres).
		groupe = Noeud(Role.GROUPING, "Membres du salon", enfants=[_texte("Membres du salon"), Noeud(Role.LIST, "Membres")])
		groupe.typeRegion = "complementary"
		self.assertEqual(pagePhoenix.champDeConteneur(groupe, pagePhoenix.PROFONDEUR_REGION)["role"], Role.LANDMARK)
		groupe.typeRegion = "groupe"
		self.assertIsNone(pagePhoenix.champDeConteneur(groupe, pagePhoenix.PROFONDEUR_REGION))
		# Nom en couleur (texte dans un texte du même nom) dans un membre : pas un titre.
		membre = Noeud(Role.LISTITEM, "pseudo Personne", focalisable=True, enfants=[
			Noeud(Role.GRAPHIC, "pseudo"), Noeud(Role.STATICTEXT, "Personne", enfants=[_texte("Personne")])])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Membres", enfants=[membre])]))
		self.assertFalse([f for f in page.fiches if f.champ and f.champ.get("role") == Role.HEADING])

	def test_bouton_double_fusionne(self):
		# « Détails » puis « Détails État » (textes « État », « Détails ») : un bouton, puis le texte « État ».
		panneau = Noeud(Role.GROUPING, "Panneau", enfants=[
			Noeud(Role.BUTTON, "Détails", focalisable=True),
			Noeud(Role.BUTTON, "Détails État", focalisable=True, enfants=[_texte("État"), _texte("Détails")]),
			Noeud(Role.SWITCH, "Micro", focalisable=True)])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[panneau]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		self.assertEqual([l for l in lignes if l], ["Détails", "État", "Micro"])

	def test_bouton_double_fusionne_malgre_une_infobulle(self):
		# Phoenix 2.0.102170 (26/12) : une infobulle (le ping) entre les deux boutons, qui revenaient tous les deux.
		panneau = Noeud(Role.GROUPING, "Panneau", enfants=[
			Noeud(Role.BUTTON, "Détails", focalisable=True),
			Noeud(Role.STATICTEXT, "7 ms", classe="mana-tooltip-text"),
			Noeud(Role.BUTTON, "Détails État", focalisable=True, enfants=[_texte("État"), _texte("Détails")]),
			Noeud(Role.SWITCH, "Micro", focalisable=True)])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[panneau]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		# Le ping est écrit après le bouton, comme dans le panneau de l'ancien Discord (joueur, 26/12).
		self.assertEqual([l for l in lignes if l], ["Détails", "7 ms", "État", "Micro"])

	def _lignesDe(self, *enfants):
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=list(enfants)))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		return [l for l in lignes if l]

	def test_infobulles_d_une_barre_de_boutons_non_relues(self):
		# Phoenix 2.0.102170 (26/12) : barre d'actions du message sous la souris, trois lignes par réaction rapide.
		def bouton(nom):
			return Noeud(Role.BUTTON, nom, focalisable=True)
		barre = Noeud(Role.GROUPING, "Actions", enfants=[
			bouton("Réagir avec joie"), _texte(":joie:"), _texte("Réagir"),
			bouton("Réagir avec rire"), _texte(":rire:"), _texte("Réagir"),
			bouton("Répondre"), _texte("Répondre"), bouton("Plus"), _texte("Plus")])
		self.assertEqual(self._lignesDe(barre), ["Réagir avec joie", "Réagir avec rire", "Répondre", "Plus"])

	def test_titre_d_un_groupe_de_membres_reste_un_titre(self):
		# Bouton « Activité, 6 membres » puis texte « Activité — 6 » : sans ce texte, la ligne n'était plus un titre (H).
		titre = Noeud(Role.STATICTEXT, "Activité, 6 membres", enfants=[
			Noeud(Role.BUTTON, "Activité, 6 membres", focalisable=True), _texte("Activité — 6"),
			Noeud(Role.BUTTON, "Paramètres", focalisable=True)])
		membre = Noeud(Role.LISTITEM, "Personne", focalisable=True)
		page = pagePhoenix.construirePage(
			Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Membres", enfants=[titre, membre])]))
		titres = [f for f in page.fiches if f.champ and f.champ.get("role") == Role.HEADING]
		self.assertEqual(len(titres), 1)
		self.assertIn("Activité, 6 membres", page.texte[titres[0].debut:titres[0].fin])

	def test_infobulles_jamais_un_vrai_texte_retire(self):
		def bouton(nom):
			return Noeud(Role.BUTTON, nom, focalisable=True)
		# Message : la réponse « max ? » après deux mentions est dans le nom du groupe.
		message = Noeud(Role.GROUPING, "@Zoé @Max Dupont max ?", enfants=[
			bouton("@Zoé"), bouton("@Max Dupont"), _texte("max ?")])
		self.assertIn("max ?", " ".join(self._lignesDe(message)))
		# Réglages : un autre texte dans le groupe, ce n'est pas une barre ; le titre suivant reste.
		reglages = Noeud(Role.GROUPING, "", enfants=[
			_texte("Compte"), bouton("Modifier la confidentialité"), _texte("Confidentialité"), bouton("Fermer")])
		self.assertIn("la confidentialité Confidentialité", " ".join(self._lignesDe(reglages)))
		# Un seul bouton : le texte reste aussi.
		seul = Noeud(Role.GROUPING, "", enfants=[bouton("Ouvrir le salon"), _texte("Salon")])
		self.assertIn("Salon", " ".join(self._lignesDe(seul)))

	def test_texte_autour_des_liens(self):
		# Paragraphe dont les enfants sont ses liens : le texte entre les liens reste ; texte qui finit par le
		# nom du lien suivant : le lien n'est pas lu deux fois.
		paragraphe = Noeud(Role.STATICTEXT, "Voir ton profil grâce au tag, ou postuler.", enfants=[
			Noeud(Role.LINK, "profil", focalisable=True), Noeud(Role.LINK, "postuler", focalisable=True)])
		groupe = Noeud(Role.GROUPING, "Réglages", enfants=[
			paragraphe, Noeud(Role.STATICTEXT, "Ton profil est privé. Modifier"),
			Noeud(Role.LINK, "Modifier", focalisable=True)])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[groupe]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		self.assertEqual([l for l in lignes if l], [
			"Voir ton profil grâce au tag, ou postuler .", "Ton profil est privé.", "Modifier"])

	def test_titre_par_sa_classe(self):
		# Titre d'une section des paramètres du serveur : seulement sa classe dans l'arbre de Phoenix.
		partie = Noeud(Role.GROUPING, "", enfants=[
			Noeud(Role.STATICTEXT, "Intro"), Noeud(Role.STATICTEXT, "Section", classe=pagePhoenix.CLASSE_TITRE),
			Noeud(Role.STATICTEXT, "Texte"), Noeud(Role.BUTTON, "Bouton", focalisable=True)])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[partie]))
		titres = [(f.noeud.nom, f.champ.get("level")) for f in page.fiches if f.champ and f.champ.get("role") == Role.HEADING]
		self.assertEqual(titres, [("Section", 2)])

	def test_mots_separes_sur_une_ligne(self):
		# Phrase découpée en un texte par mot, avec une image au milieu : une ligne. Des noms seuls (sans
		# espace après) restent un par ligne.
		mots = [Noeud(Role.STATICTEXT, m) for m in ("Voir ", "les ", "outils ", "comme ")]
		phrase = mots + [Noeud(Role.GRAPHIC, "Image", focalisable=True), Noeud(Role.STATICTEXT, " "),
			Noeud(Role.STATICTEXT, "ceux-ci"), Noeud(Role.STATICTEXT, ", "), Noeud(Role.STATICTEXT, "voilà.")]
		noms = [Noeud(Role.STATICTEXT, n) for n in ("Alpha", "Beta", "Gamma", "Delta")]
		partie = Noeud(Role.GROUPING, "", enfants=phrase + noms + [Noeud(Role.BUTTON, "Bouton", focalisable=True)] * 13)
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[partie]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		self.assertEqual([l for l in lignes if l][:5], [
			"Voir les outils comme Image ceux-ci, voilà.", "Alpha", "Beta", "Gamma", "Delta"])

	def test_pas_de_parenthese_seule(self):
		# Groupe « Dans un salon vocal (salon-1) » qui ne contient que « salon-1 » : pas de ligne « ) ».
		groupe = Noeud(Role.GROUPING, "Dans un salon vocal (salon-1)", enfants=[_texte("salon-1")])
		self.assertIsNone(pagePhoenix.resteDuNom(groupe))

	def test_camera_bouton_bascule(self):
		# Bascule sans nom (caméra, partage d'écran) : bouton bascule, enfoncé quand elle est active.
		self.assertEqual(structure.roleEtEtatsDeBascule(Role.BUTTON, 0, None, nomme=False), (Role.TOGGLEBUTTON, set()))
		self.assertEqual(structure.roleEtEtatsDeBascule(Role.BUTTON, 1, None, nomme=False), (Role.TOGGLEBUTTON, {State.PRESSED}))
		self.assertEqual(structure.roleEtEtatsDeBascule(Role.BUTTON, None, None, nomme=False), (Role.BUTTON, set()))

	def test_mp_non_lus_un_par_ligne(self):
		# Groupe des MP non lus en haut de la liste des serveurs : un élément par ligne (Entrée ouvre le bon).
		def mp(nom):
			return Noeud(Role.TREEVIEWITEM, nom, focalisable=True, enfants=[Noeud(Role.STATICTEXT, "1"), Noeud(Role.STATICTEXT, nom)])
		groupe = Noeud(Role.GROUPING, "Messages", enfants=[
			mp("Personne, 1 message"), Noeud(Role.STATICTEXT, "Personne"),
			mp("Auteur, 1 message"), Noeud(Role.STATICTEXT, "Auteur"),
		])
		arbre = Noeud(Role.TREEVIEW, enfants=[groupe])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[arbre]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		self.assertIn("Personne, 1 message", lignes)
		self.assertIn("Auteur, 1 message", lignes)

	def test_nombre_dans_un_texte_emboite_sur_la_ligne(self):
		# Message d'un bot : « … et obtient », un texte sans nom qui contient le nombre, puis le bouton émoji.
		contenu = Noeud(Role.GROUPING, "Personne tire un dé et obtient 17 🎲", enfants=[
			Noeud(Role.STATICTEXT, "Personne tire un dé et obtient "),
			Noeud(Role.STATICTEXT, "", enfants=[Noeud(Role.STATICTEXT, "17")]),
			Noeud(Role.BUTTON, "🎲", focalisable=True, enfants=[Noeud(Role.GRAPHIC, "🎲")]),
		])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[contenu]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		self.assertIn("Personne tire un dé et obtient 17 🎲", lignes)

	def test_texte_emboite_suivi_d_un_retour_a_la_ligne(self):
		# Un titre en gras puis la liste sur les lignes suivantes : le nom du message garde les retours.
		contenu = Noeud(Role.GROUPING, "Commandes :\n\nc x : la case x", enfants=[
			Noeud(Role.STATICTEXT, "", enfants=[Noeud(Role.STATICTEXT, "Commandes :")]),
			Noeud(Role.STATICTEXT, "c x : la case x"),
		])
		# Dans l'en-tête du salon, le titre est un texte nommé qui contient ses morceaux : sur sa ligne aussi.
		entete = Noeud(Role.GROUPING, "En-tête", enfants=[
			Noeud(Role.STATICTEXT, "Salon textuel"),
			Noeud(Role.STATICTEXT, "Serveur: salon-1", enfants=[Noeud(Role.STATICTEXT, "Serveur:"), Noeud(Role.STATICTEXT, "salon-1")]),
			Noeud(Role.BUTTON, "Fils", focalisable=True),
		])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[contenu, entete]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		self.assertIn("Commandes :", lignes)
		self.assertIn("c x : la case x", lignes)
		self.assertIn("Salon textuel", lignes)

	def test_message_de_plusieurs_lignes(self):
		texte = Noeud(Role.STATICTEXT, " \nligne un\nligne deux\n")
		ligne = Noeud(Role.GROUPING, enfants=[
			Noeud(Role.BUTTON, "@mention", focalisable=True), texte,
			Noeud(Role.LINK, "https://exemple.org", focalisable=True),
		])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[ligne]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		self.assertEqual(lignes, ["@mention", "ligne un", "ligne deux", "https://exemple.org"])

	def test_apercu_de_bot_qui_commence_par_un_emoji_lu_en_entier(self):
		# Joueur, 16/12 (messages épinglés, salon aussi) : « 🖥️ » puis titre, description, signature était pris
		# pour l'en-tête (auteur, heure) ; seul le titre restait. La description a « \n\n » dans l'arbre et une
		# espace dans le nom de l'article : elle était aussi lue deux fois.
		apercu = Noeud(Role.GROUPING, "", enfants=[
			Noeud(Role.BUTTON, "🖥️", focalisable=True, enfants=[Noeud(Role.GRAPHIC, "🖥️")]),
			_texte(" Titre de l'aperçu"), Noeud(Role.STATICTEXT, "Première phrase.\n\nSeconde phrase."),
			_texte("Signature")])
		message = Noeud(Role.GROUPING, "Auteur , 🖥️ Titre de l'aperçu Première phrase. Seconde phrase. Signature "
			"(modifié) , 27/11/2026 10:07", focalisable=True, enfants=[apercu,
			Noeud(Role.STATICTEXT, "Modification : 27/11/2026", enfants=[_texte("(modifié)")])])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Messages",
			enfants=[Noeud(Role.LISTITEM, "", enfants=[message])])]))
		for texte in ("Titre de l'aperçu", "Première phrase.", "Seconde phrase.", "Signature"):
			self.assertEqual(page.texte.count(texte), 1, texte)
		# Un vrai en-tête reste un titre : bouton de l'auteur, puis un texte sans heure (« Hier »).
		self.assertTrue(pagePhoenix._boutonDAuteur(Noeud(Role.BUTTON, "Personne")))
		self.assertFalse(pagePhoenix._boutonDAuteur(Noeud(Role.BUTTON, "🖥️")))

	def _message(self, nom, *enfants, texte="", suite=()):
		"""Les lignes d'un message : enfants, les morceaux de son texte ; suite, ce qui vient après (aperçu, boutons)."""
		contenu = Noeud(Role.GROUPING, texte, roleWeb="paragraph", enfants=list(enfants))
		message = Noeud(Role.GROUPING, "Auteur , %s , 10:07" % nom, focalisable=True, enfants=[contenu] + list(suite))
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Messages",
			enfants=[Noeud(Role.LISTITEM, "", enfants=[message])])]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		self.assertEqual(lignes[0], "10:07")
		return [ligne for ligne in lignes[1:] if ligne]

	def _lien(self, nom="https://exemple.org"):
		return Noeud(Role.LINK, nom, focalisable=True)

	def test_paragraphe_perdu_entre_un_lien_et_son_apercu(self):
		# Boîte de réception, 26/12 : après le lien, tout le message manquait, le nom du site étant pris dans ce texte.
		mention = Noeud(Role.BUTTON, "@tous", focalisable=True, etats={State.COLLAPSED}, enfants=[_texte("@tous")])
		apercu = Noeud(Role.GROUPING, "", roleWeb="article", enfants=[
			_texte("Exemple.org"), self._lien("Le titre du site"), _texte("La description du site.")])
		retirer = Noeud(Role.BUTTON, "Retirer les aperçus", focalisable=True)
		reaction = Noeud(Role.BUTTON, "joie, 1 réaction", focalisable=True, enfants=[_texte("1")])
		nom = ("@tous https://exemple.org\n\nL'équipe d'Exemple.org te salue.\nBonnes fêtes ! Retirer les aperçus "
			"Le titre du site La description du site.")
		self.assertEqual(self._message(nom, mention, self._lien(), suite=[retirer, apercu, reaction]), [
			"@tous https://exemple.org", "L'équipe d'Exemple.org te salue.", "Bonnes fêtes !", "Retirer les aperçus",
			"Exemple.org", "Le titre du site", "La description du site.", "joie, 1 réaction"])

	def test_texte_perdu_entre_deux_liens(self):
		self.assertEqual(self._message("voir https://a.org ou bien\nhttps://b.org, merci", _texte("voir"),
			self._lien("https://a.org"), self._lien("https://b.org")), ["voir https://a.org ou bien", "https://b.org, merci"])

	def test_message_court_jamais_relu_dans_le_nom(self):
		# « e » était trouvé dans le nom de l'auteur, et la suite (« ur , e ») faisait une ligne (26/12).
		self.assertEqual(self._message("e", _texte("e"), texte="e"), ["e"])
		self.assertEqual(self._message("e e @Personne", _texte("e e "), Noeud(Role.BUTTON, "@Personne", focalisable=True)),
			["e e @Personne"])

	def test_morceau_introuvable_rien_n_est_ajoute_autour(self):
		image = Noeud(Role.GRAPHIC, "chat")
		self.assertEqual(self._message("un :minou: et la suite", _texte("un"), image, _texte("et la suite")),
			["un chat et la suite"])
		self.assertEqual(self._message("un :minou:", _texte("un"), image), ["un chat"])

	def test_mots_en_gras_sur_leur_ligne(self):
		# Aide d'un bot : une commande en gras puis son explication, chacune sur sa ligne ; le titre à part. Phoenix ne
		# garde ces retours à la ligne que dans le nom.
		def gras(texte):
			return Noeud(Role.STATICTEXT, "", enfants=[_texte(texte)])
		nom = "Commandes : ^a : la première.\n^b : la seconde.\n^c : la dernière."
		morceaux = [Noeud(Role.STATICTEXT, "Commandes :", niveau=2, enfants=[_texte("Commandes :")])]
		for commande, explication in (("^a :", "la première."), ("^b :", "la seconde."), ("^c :", "la dernière.")):
			morceaux += [gras(commande), _texte(explication)]
		self.assertEqual(self._message(nom, *morceaux, texte=nom), nom.replace(": ^a", ":\n^a").split("\n"))

	def test_long_message_compose_tient_sur_sa_ligne(self):
		# Au-delà de douze morceaux, chaque morceau était une ligne. « modifié » reste au bout de la ligne.
		morceaux = []
		for rang in range(8):
			morceaux += [_texte("mot%d" % rang), Noeud(Role.BUTTON, "@Ami%d" % rang, focalisable=True)]
		nom = " ".join(e.nom for e in morceaux)
		morceaux.append(Noeud(Role.STATICTEXT, "Modification : hier", enfants=[_texte("(modifié)")]))
		self.assertEqual(self._message(nom + " (modifié)", *morceaux, texte=nom), [nom + " (modifié)"])

	def test_morceaux_qui_se_touchent(self):
		self.assertEqual(self._message("salut @Personne, in**cro**yable !".replace("**", ""), _texte("salut "),
			Noeud(Role.BUTTON, "@Personne", focalisable=True), _texte(", in"),
			Noeud(Role.STATICTEXT, "", enfants=[_texte("cro")]), _texte("yable !")), ["salut @Personne, incroyable !"])

	def test_mots_d_un_message_jamais_deja_dits(self):
		# « 3 » après « 3 mentions » (compteur d'un serveur) est tu ; dans un message, chaque mot compte.
		self.assertEqual(self._message("non non non", _texte("non"), Noeud(Role.STATICTEXT, "", enfants=[_texte("non")]),
			_texte("non"), texte="non non non"), ["non non non"])
		self.assertEqual(self._message("10", _texte("10"), texte="10"), ["10"])

	def _mention(self, nom):
		return Noeud(Role.BUTTON, nom, focalisable=True)

	def test_message_qui_commence_par_une_mention_pas_un_en_tete(self):
		# Lu en titre, sans son heure, et tout ce qui suivait la seconde mention manquait (26/12).
		self.assertEqual(self._message("@Ami bonjour @Personne ça va ?", self._mention("@Ami"), _texte(" bonjour "),
			self._mention("@Personne"), _texte(" ça va ?")), ["@Ami bonjour @Personne ça va ?"])

	def test_message_entre_deux_mentions_pas_une_ligne_de_commande(self):
		# « @Ami et @Personne », avec l'en-tête : pris pour « pseudo a utilisé me », le message disparaissait.
		entete = Noeud(Role.STATICTEXT, "Auteur 10:07", niveau=3, enfants=[self._mention("Auteur"), _texte("10:07")])
		texte = Noeud(Role.GROUPING, "", roleWeb="paragraph", enfants=[
			self._mention("@Ami"), _texte(" et "), self._mention("@Personne")])
		message = Noeud(Role.GROUPING, "Auteur , @Ami et @Personne , 10:07", focalisable=True, enfants=[entete, texte])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Messages",
			enfants=[Noeud(Role.LISTITEM, "", enfants=[message])])]))
		self.assertEqual([l.strip() for l in page.texte.split("\n") if l.strip()], ["Auteur 10:07", "@Ami et @Personne"])

	def test_entete_avec_un_tag_de_serveur_garde_son_heure(self):
		# Relevé du 26/12 : le tag prenait la place de l'heure.
		entete = Noeud(Role.STATICTEXT, "Auteur 10:07", niveau=3, enfants=[
			self._mention("Auteur"), _texte("Tag du serveur : XX"), _texte("10:07"), _texte("samedi 26 décembre 2026 10:07")])
		message = Noeud(Role.GROUPING, "Auteur , bonjour , 10:07", focalisable=True, enfants=[entete, Noeud(
			Role.GROUPING, "bonjour", roleWeb="paragraph", enfants=[_texte("bonjour")])])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Messages",
			enfants=[Noeud(Role.LISTITEM, "", enfants=[message])])]))
		self.assertEqual([l.strip() for l in page.texte.split("\n") if l.strip()],
			["Auteur Tag du serveur : XX 10:07", "bonjour"])

	def test_messages_non_lus_de_la_boite_de_reception(self):
		# Articles non focalisables, dans des éléments de liste qui le sont ; l'avatar porte le nom de l'auteur.
		def message(texte, *avant):
			return Noeud(Role.LISTITEM, "", focalisable=True, enfants=[Noeud(Role.GROUPING, "Auteur , %s , 10:07" % texte,
				roleWeb="article", enfants=list(avant) + [
					Noeud(Role.GROUPING, texte, roleWeb="paragraph", enfants=[_texte(texte)])])])
		entete = Noeud(Role.STATICTEXT, "Auteur 10:06", niveau=3, enfants=[self._mention("Auteur"), _texte("10:06")])
		fenetre = Noeud(Role.WINDOW, "Boîte de réception", focalisable=True, enfants=[
			message("bonjour", Noeud(Role.GRAPHIC, "Auteur"), entete), message("ça va ?")])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[fenetre]))
		self.assertEqual([l.strip() for l in page.texte.split("\n") if l.strip()],
			["Auteur 10:06", "bonjour", "10:07", "ça va ?"])
		self.assertEqual(len(reperes.fichesDuType(page, "article", "next", None)), 2)

	def test_reaction_apres_le_texte_pas_un_en_tete(self):
		reaction = Noeud(Role.BUTTON, "joie, 1 réaction", focalisable=True, enfants=[_texte("1")])
		contenu = Noeud(Role.GROUPING, "bonjour", roleWeb="paragraph", enfants=[_texte("bonjour")])
		message = Noeud(Role.GROUPING, "Auteur , bonjour , 10:07", focalisable=True, enfants=[contenu, reaction, _texte("Réagir")])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Messages",
			enfants=[Noeud(Role.LISTITEM, "", enfants=[message])])]))
		self.assertEqual([l.strip() for l in page.texte.split("\n") if l.strip()],
			["10:07", "bonjour", "joie, 1 réaction", "Réagir"])
		self.assertFalse([f for f in page.fiches if f.champ and f.champ.get("role") == Role.HEADING])

	def test_mot_apres_deux_mentions_pas_une_infobulle(self):
		# Deux boutons puis un mot de leur nom : dans une barre, c'est une infobulle ; dans un message, un vrai mot.
		self.assertEqual(self._message("oui @Ami @Personne personne", _texte("oui "), Noeud(Role.BUTTON, "@Ami", focalisable=True),
			Noeud(Role.BUTTON, "@Personne", focalisable=True), _texte("personne")), ["oui @Ami @Personne personne"])

	def test_lignes_apres_un_lien_prises_dans_le_nom(self):
		# Phoenix arrête le texte au lien dans l'arbre ; la suite n'est que dans le nom du message.
		corps = Noeud(Role.GROUPING, roleWeb="paragraph", enfants=[
			Noeud(Role.STATICTEXT, "ligne un\nvoici le lien :\n"),
			Noeud(Role.LINK, "https://exemple.org", focalisable=True),
		])
		actions = Noeud(Role.GROUPING, "Actions", enfants=[Noeud(Role.BUTTON, "Réagir", focalisable=True)])
		nom = "Auteur , ligne un\nvoici le lien :\nhttps://exemple.org\n\nligne trois\nligne quatre , 03/10/2026 16:40"
		message = Noeud(Role.GROUPING, nom, focalisable=True, enfants=[corps, actions])
		liste = Noeud(Role.LIST, "Messages", focalisable=True, enfants=[Noeud(Role.LISTITEM, enfants=[message])])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[liste]))
		lignes = [page.texte[d:f].strip() for d, f in (page.ligneDe(o) for o in sorted(set(page.debutsDeLigne)))]
		rang = lignes.index("https://exemple.org")
		self.assertEqual(lignes[rang + 1:rang + 3], ["ligne trois", "ligne quatre"])
		# L'heure du message (sans en-tête) en première ligne, une fois, sans la date.
		self.assertEqual(lignes[0], "16:40")
		self.assertEqual(page.texte.count("16:40"), 1)
		self.assertNotIn("03/10/2026", page.texte)
		self.assertEqual(page.texte.count("ligne trois"), 1)

	def test_heure_du_nom_d_un_message(self):
		self.assertEqual(pagePhoenix.heureDuNom("Auteur , texte , 23:39"), "23:39")
		self.assertEqual(pagePhoenix.heureDuNom("Auteur , texte , 03/10/2026 16:40"), "16:40")
		self.assertEqual(pagePhoenix.heureDuNom("Author , text , 11:39 PM"), "11:39 PM")
		self.assertIsNone(pagePhoenix.heureDuNom("Auteur , texte sans heure"))

	def test_echap_vise_la_boite_de_dialogue(self):
		serveur = Noeud(Role.TREEVIEWITEM, "Serveur", focalisable=True)
		arbre = Noeud(Role.TREEVIEW, "Serveurs", focalisable=True, enfants=[serveur])
		fenetre = Noeud(Role.WINDOW, "Boîte de réception", enfants=[
			Noeud(Role.STATICTEXT, "Boîte de réception"),
			Noeud(Role.BUTTON, "Mentions", focalisable=True),
			Noeud(Role.BUTTON, "Tout marquer comme lu", focalisable=True),
		])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[arbre, fenetre]))
		self.assertTrue(any(f.champ and f.champ.get("role") == Role.DIALOG for f in page.fiches))
		# Curseur hors de la boîte (liste des serveurs) : premier élément de la boîte.
		self.assertEqual(reperes.ficheAFocaliserPourEchap(page, 0).noeud.nom, "Mentions")
		# Curseur sur un bouton de la boîte : ce bouton.
		position = page.texte.index("Tout marquer")
		self.assertEqual(reperes.ficheAFocaliserPourEchap(page, position).noeud.nom, "Tout marquer comme lu")
		# Pas de boîte de dialogue : rien.
		seule = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[arbre]))
		self.assertIsNone(reperes.ficheAFocaliserPourEchap(seule, 0))

	def test_zone_d_edition_lue_une_fois(self):
		edition = Noeud(Role.EDITABLETEXT, "Modifier le message", focalisable=True, valeur="texte du message")
		champ = pagePhoenix.champDeFeuille(edition, "Modifier le message")
		self.assertNotIn("value", champ)
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[edition]))
		self.assertEqual(page.texte.count("texte du message"), 1)

	def test_valeurs_et_radio_des_parametres(self):
		# Curseur et liste déroulante : la valeur une fois (texte de la ligne, pas aussi dans le champ).
		for role in (Role.SLIDER, Role.COMBOBOX):
			champ = pagePhoenix.champDeFeuille(Noeud(role, "Volume", focalisable=True, valeur="100%"), "Volume")
			self.assertNotIn("value", champ)
		# Bouton radio choisi : coché, pas « sélectionné ».
		self.assertEqual(structure.etatChoisi(Role.RADIOBUTTON), State.CHECKED)
		self.assertEqual(structure.etatChoisi(Role.TAB), State.SELECTED)

	def test_touche_i_arrive_sur_le_message(self):
		elements = reperes.fichesDuType(self.page, "listItem", "next", None)
		self.assertTrue(self.page.texte[elements[0].debut:].startswith("Auteur 12:00"))

	def test_entete_a_plat_devient_un_titre(self):
		article = Noeud(Role.GROUPING, "Personne , salut , 13:00", focalisable=True, enfants=[
			Noeud(Role.BUTTON, "Aller à la réponse", focalisable=True),
			Noeud(Role.BUTTON, "Personne", focalisable=True), _texte("13:00"), _texte("mardi 15 décembre 2026 13:00"),
			_texte("salut"),
		])
		page = pagePhoenix.construirePage(Noeud(Role.PANE, "", enfants=[Noeud(Role.PANE, "", enfants=[
			Noeud(Role.GROUPING, "Salon", enfants=[Noeud(Role.LIST, "", enfants=[Noeud(Role.LISTITEM, "", enfants=[article])])]),
		])]))
		lignes = page_phoenix.montrer(page).split("\n")
		self.assertIn("[heading 3] Personne 13:00", lignes)
		self.assertIn("salut", lignes)

	def test_ligne_de_commande_tue(self):
		# « pseudo a utilisé me » (commande /me) : pas lue, le titre est l'en-tête de l'application.
		article = Noeud(Role.GROUPING, "Appli Application , Auteur rit , 10:51", focalisable=True, enfants=[
			Noeud(Role.GROUPING, "", enfants=[
				Noeud(Role.BUTTON, "Auteur", focalisable=True), _texte(" a utilisé "), Noeud(Role.BUTTON, "me", focalisable=True)]),
			Noeud(Role.STATICTEXT, "Appli 10:51", enfants=[Noeud(Role.BUTTON, "Appli", focalisable=True), _texte("10:51")]),
			_texte("Auteur rit"),
		])
		page = pagePhoenix.construirePage(Noeud(Role.PANE, "", enfants=[Noeud(Role.PANE, "", enfants=[
			Noeud(Role.GROUPING, "Salon", enfants=[Noeud(Role.LIST, "", enfants=[Noeud(Role.LISTITEM, "", enfants=[article])])]),
		])]))
		texte = page_phoenix.montrer(page)
		self.assertNotIn("utilisé", texte)
		self.assertIn("[heading 3] Appli 10:51", texte)

	def test_message_est_un_article(self):
		self.assertEqual(self.page.parRid[(9, 1)].champ["role"], Role.ARTICLE)
		self.assertNotIn("name", self.page.parRid[(9, 1)].champ)

	def test_infobulle_affichee_jamais_dans_la_page(self):
		# Dernier élément de la fenêtre, avec le nom du serveur ou du bouton sous la souris.
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[
			Noeud(Role.BUTTON, "Aide", focalisable=True), Noeud(Role.TOOLTIP, "Serveur", enfants=[_texte("Serveur")])]))
		self.assertEqual(page.texte, "Aide\n")

	def test_nom_pas_repete_sur_un_bouton(self):
		boutons = reperes.fichesDuType(self.page, "button", "next", None)
		self.assertTrue(all("name" not in f.champ for f in boutons))

	def test_deja_dit(self):
		self.assertTrue(pagePhoenix.dejaDit("3", "3 mentions, Serveur"))
		self.assertFalse(pagePhoenix.dejaDit("3", "13 mentions, Serveur"))


class Menus(unittest.TestCase):
	"""Menus de la touche Applications (relevés dans Phoenix le 14/12) : Phoenix bloque les flèches sur leurs cases."""

	def _option(self, role, nom, focalisable=True, etats=(), enfants=()):
		option = Objet(role, nom)
		option.states = set(etats) | ({State.FOCUSABLE} if focalisable else set())
		option.children = list(enfants)
		for enfant in enfants:
			enfant.parent = option
		return option

	def setUp(self):
		self.curseur = self._option(Role.SLIDER, "Volume de l'utilisateur")
		self.profil = self._option(Role.MENUITEM, "Profil")
		self.volume = self._option(Role.MENUITEM, "Volume de l'utilisateur", False, enfants=[self.curseur])
		self.muet = self._option(Role.CHECKBOX, "Rendre muet")
		self.roles = self._option(Role.MENUITEM, "Rôles", etats={State.HASPOPUP})
		self.roles.sousMenuOuvert = True
		self.menu = self._option(Role.POPUPMENU, "Actions", enfants=[
			self.profil, self._option(Role.SEPARATOR, "", False), self.volume, self.muet, self.roles])
		self.bot = self._option(Role.CHECKBOX, "BOT")
		self.sousMenu = self._option(Role.POPUPMENU, "Rôles", enfants=[self.bot])
		self.fenetre = self._option(Role.WINDOW, "Discord", enfants=[self.menu, self.sousMenu])

	def test_options_dans_l_ordre_avec_le_curseur_de_volume(self):
		self.assertEqual(objets.optionsDuMenu(self.menu), [self.profil, self.curseur, self.muet, self.roles])

	def test_retour_a_l_option_qui_a_ouvert_le_sous_menu(self):
		self.assertIs(objets.optionQuiOuvre(self.sousMenu), self.roles)
		self.roles.sousMenuOuvert = False
		self.assertIsNone(objets.optionQuiOuvre(self.sousMenu))

	def test_option_qui_ouvre_un_menu_dite_sous_menu(self):
		# Relevé du 26/12 : « Rôles réduit », puis « développé » ; dans l'ancien Discord, « Rôles sous-menu ».
		class Option:
			etats = {State.FOCUSABLE, State.COLLAPSED}
			states = property(lambda self: self.etats)

		recouverte = type("Recouverte", (objets.OptionDeSousMenu, Option), {
			"sousMenuOuvert": property(objets.OptionDeSousMenu._get_sousMenuOuvert)})()
		self.assertEqual(recouverte._get_states(), {State.FOCUSABLE, State.HASPOPUP})
		self.assertFalse(recouverte.sousMenuOuvert)
		Option.etats = {State.FOCUSABLE, State.EXPANDED}
		self.assertEqual(recouverte._get_states(), {State.FOCUSABLE, State.HASPOPUP})
		self.assertTrue(recouverte.sousMenuOuvert)
		self.assertEqual(structure.roleEtEtatsDeBascule(Role.MENUITEM, None, 0), (Role.MENUITEM, {State.HASPOPUP}))
		reduite, simple = self._option(Role.MENUITEM, "Rôles", etats={State.COLLAPSED}), self._option(Role.MENUITEM, "Profil")
		for option, attendu in ((reduite, True), (simple, False)):
			liste = []
			phoenix.PartiePhoenix().chooseNVDAObjectOverlayClasses(option, liste)
			self.assertEqual(objets.OptionDeSousMenu in liste, attendu)

	def test_case_de_menu_choisie_dans_un_menu(self):
		liste = []
		phoenix.PartiePhoenix().chooseNVDAObjectOverlayClasses(self.muet, liste)
		self.assertIn(phoenix.CaseDeMenuPhoenix, liste)

	def test_page_du_menu(self):
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.POPUPMENU, "Actions", focalisable=True, enfants=[
			Noeud(Role.MENUITEM, "Profil", focalisable=True),
			Noeud(Role.MENUITEM, "Volume de l'utilisateur", enfants=[
				Noeud(Role.SLIDER, "Volume de l'utilisateur", focalisable=True, valeur="90%")]),
			Noeud(Role.CHECKBOX, "Rendre muet", focalisable=True),
		])]))
		lignes = page_phoenix.montrer(page).split("\n")
		self.assertIn("[slider « Volume de l'utilisateur »] 90%", lignes)
		self.assertIn("[checkmenuitem] Rendre muet", lignes)


class Survol(unittest.TestCase):
	"""Joueur, 16/12 : « Y aller » n'apparaît que sur le message épinglé survolé. Le curseur de NVDA tient lieu de
	pointeur, dans les fenêtres de Discord seulement."""

	def setUp(self):
		_documentPhoenix()
		self.survol = importlib.import_module("appModules._discordPhoenixSurvol")

	def test_point_dans_la_partie_visible(self):
		point = self.survol.milieuVisible
		self.assertEqual(point((0, 100, 200, 300), (0, 0, 400, 500)), (100, 200))
		# Message plus haut que la vue : ramené dans sa partie visible.
		self.assertEqual(point((0, -500, 200, 300), (0, 0, 400, 500)), (100, 152))
		self.assertIsNone(point((0, 600, 200, 700), (0, 0, 400, 500)))

	def test_message_d_une_fenetre_survole_une_fois(self):
		class Rect:
			def __init__(self, gauche, haut, droite, bas):
				self.left, self.top, self.right, self.bottom = gauche, haut, droite, bas

		def element(*r):
			return types.SimpleNamespace(CurrentBoundingRectangle=Rect(*r))

		def message(n):
			return Noeud(Role.GROUPING, "Auteur , épinglé %d , 10:07" % n, focalisable=True, rid=(5, n),
				element=element(0, 100 * n, 200, 100 * n + 90), enfants=[_texte("épinglé %d" % n)])
		racine = Noeud(Role.WINDOW, "Discord", enfants=[
			Noeud(Role.LIST, "Messages", enfants=[message(9)]),
			Noeud(Role.WINDOW, "Messages épinglés", focalisable=True, enfants=[
				Noeud(Role.LIST, "Messages épinglés", element=element(0, 0, 400, 500),
					enfants=[message(1), message(2)])])])
		document = types.SimpleNamespace(_page=pagePhoenix.construirePage(racine), _ridSurvole=None,
			rootNVDAObject=types.SimpleNamespace(windowHandle=7), _minuteurSurvol=None, _relireApresSurvol=None)
		continue_ = []
		document._lectureContinue = lambda: bool(continue_)
		postes = []
		anciens = (self.survol.posterMessages, self.survol.messageDeSurvol, self.survol.repond, self.survol.wx,
			sys.modules.get("winUser"))
		self.survol.posterMessages = lambda fenetre, messages: postes.extend(messages) or len(messages)
		self.survol.messageDeSurvol = lambda fenetre, x, y: (x, y)
		self.survol.repond = lambda fenetre: True
		minuteurs, arretes = [], []

		def plusTard(delai, fonction):
			minuteurs.append(types.SimpleNamespace(Stop=lambda numero=len(minuteurs): arretes.append(numero)))
			return minuteurs[-1]
		self.survol.wx = types.SimpleNamespace(CallLater=plusTard)
		devant = [7]
		sys.modules["winUser"] = types.SimpleNamespace(getForegroundWindow=lambda: devant[0])
		survoler = lambda decalage: self.survol.Survol._survoler(document, decalage)
		texte = document._page.texte
		try:
			survoler(texte.index("épinglé 2"))
			survoler(texte.index("épinglé 2"))
			self.assertEqual(postes, [(100, 245)])
			# Message du salon (hors fenêtre) : rien.
			survoler(texte.index("épinglé 9"))
			self.assertEqual(len(postes), 1)
			# Discord derrière une autre fenêtre : rien.
			devant[0] = 8
			survoler(texte.index("épinglé 1"))
			self.assertEqual(len(postes), 1)
			devant[0] = 7
			survoler(texte.index("épinglé 1"))
			self.assertEqual(postes[-1], (100, 145))
			# Deux messages survolés de suite : une seule relecture en attente.
			self.assertEqual((len(minuteurs), arretes), (2, [0]))
			# Lecture continue : aucun survol, la page ne change pas sous la voix.
			continue_.append(1)
			survoler(texte.index("épinglé 2"))
			self.assertEqual((len(postes), len(minuteurs)), (2, 2))
		finally:
			(self.survol.posterMessages, self.survol.messageDeSurvol, self.survol.repond, self.survol.wx,
				winUser) = anciens
			if winUser is None:
				sys.modules.pop("winUser", None)
			else:
				sys.modules["winUser"] = winUser


class RelectureApresSurvol(unittest.TestCase):
	"""Après un survol, seule la fenêtre du message est relue (audit 1.4.2 : toute la page, à chaque message)."""

	def test_seule_la_zone_du_message(self):
		_documentPhoenix()
		survol = importlib.import_module("appModules._discordPhoenixSurvol")
		zones = importlib.import_module("appModules._discordPhoenixZones")
		zone, lectures = types.SimpleNamespace(chemin=[], marques=set()), []

		class Document(survol.Survol):
			isAlive, _minuteurSurvol = True, object()
			_zones = types.SimpleNamespace(zoneDe=lambda rid: (zone, "place") if rid == (5, 1) else (None, None))
			_discordRepond = lambda self: True
			_relire = lambda self, raison: lectures.append(raison)
			_relireZones = lambda self, seulementMarquees: lectures.append((seulementMarquees, set(zone.marques)))
		document = Document()
		for rid, attendu in (((5, 1), [(True, {zones.RESTE})]), ((5, 2), ["survol"]), (None, [])):
			lectures.clear()
			document._ridSurvole = rid
			document._relireApresSurvol()
			self.assertEqual((lectures, document._minuteurSurvol), (attendu, None))

	def test_le_message_quitte_est_relu_aussi(self):
		# Liste lue message par message : les boutons du message survolé avant restaient dans la page.
		_documentPhoenix()
		survol, faits = importlib.import_module("appModules._discordPhoenixSurvol"), []
		zone = types.SimpleNamespace(chemin=["liste"], marques=set())

		class Document(survol.Survol):
			isAlive = True
			_zones = types.SimpleNamespace(zoneDe=lambda rid: (zone, rid) if rid else (None, None))
			_discordRepond = lambda self: True

			def _relireZones(self, seulementMarquees):
				faits.append(sorted(zone.marques, key=str))
				zone.marques.clear()
		document = Document()
		for rid in ((3, 1), (3, 2), (3, 3)):
			document._ridSurvole = rid
			document._relireApresSurvol()
		# Le premier : tous les messages, Discord en montrait peut-être déjà un avec ses boutons à l'ouverture.
		self.assertEqual(faits, [[(3, 1), "tous"], [(3, 1), (3, 2)], [(3, 2), (3, 3)]])
		# Sorti de la fenêtre puis revenu : comme à l'ouverture.
		with unittest.mock.patch.object(survol.reperes, "dansUneBoite", lambda page, decalage: False):
			document._page, document._lectureContinue = None, lambda: False
			document._survoler(0)
		self.assertEqual((document._ridSurvole, document._ridRelu), (None, None))


class Fenetres(unittest.TestCase):
	"""Boîte de réception et paramètres : boîtes de dialogue, titres comme dans la page web."""

	def test_boite_de_reception(self):
		fenetre = Noeud(Role.WINDOW, "Discord", enfants=[
			Noeud(Role.PANE, "Discord", focalisable=True),
			Noeud(Role.WINDOW, "Boîte de réception", focalisable=True, enfants=[
				_texte("Boîte de réception"),
				Noeud(Role.LISTITEM, "", enfants=[
					Noeud(Role.STATICTEXT, "salon-2", enfants=[Noeud(Role.BUTTON, "salon-2", focalisable=True)]),
					Noeud(Role.BUTTON, "Aller au message", focalisable=True),
				]),
				Noeud(Role.GROUPING, "Personne , salut , Hier", focalisable=True, enfants=[
					Noeud(Role.STATICTEXT, "Personne Hier", enfants=[Noeud(Role.BUTTON, "Personne", focalisable=True), _texte("Hier")]),
					_texte("salut"),
				]),
			]),
		])
		lignes = page_phoenix.montrer(pagePhoenix.construirePage(fenetre)).split("\n")
		self.assertIn("[dialog « Boîte de réception »] [heading 1] Boîte de réception", lignes)
		self.assertIn("[listitem] [heading 2] [button] salon-2", lignes)
		self.assertIn("[article] [heading 2] Personne Hier", lignes)

	def test_titres_des_parametres(self):
		titre = lambda nom: Noeud(Role.STATICTEXT, nom, enfants=[_texte(nom)])
		fenetre = Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.WINDOW, "", focalisable=True, enfants=[
			titre("Voix & Vidéo"),
			Noeud(Role.GROUPING, "", enfants=[titre("Voix"), Noeud(Role.RADIOBUTTON, "Studio", focalisable=True, enfants=[
				_texte("Studio"), _texte("Audio pur")])]),
		])])
		lignes = page_phoenix.montrer(pagePhoenix.construirePage(fenetre)).split("\n")
		self.assertIn("[dialog] [heading 1] Voix & Vidéo", lignes)
		self.assertIn("[heading 2] Voix", lignes)
		self.assertIn("[radiobutton] Studio Audio pur", lignes)

	def test_titres_simples_comme_chrome(self):
		# Conversation privée : titre 1 au nom de la personne (bouton dans Phoenix, texte dans Chrome) ; titre 2
		# « Messages privés » sans ses boutons, qui viennent après.
		fenetre = Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.PANE, "Discord", focalisable=True, enfants=[
			Noeud(Role.GROUPING, "Salons privés", enfants=[
				Noeud(Role.LIST, "Messages privés", focalisable=True, enfants=[
					Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.LINK, "Amis", focalisable=True)]),
					Noeud(Role.STATICTEXT, "Messages privés Plus Créer un MP", niveau=2, enfants=[
						_texte("Messages privés"), Noeud(Role.BUTTON, "Plus", focalisable=True),
						Noeud(Role.BUTTON, "Créer un MP", focalisable=True)]),
				]),
			]),
			Noeud(Role.GROUPING, "En-tête du salon", enfants=[
				_texte("Message privé"),
				Noeud(Role.STATICTEXT, "Personne", niveau=1, enfants=[Noeud(Role.BUTTON, "Personne", focalisable=True)]),
			]),
			Noeud(Role.GROUPING, "Personne (salon)", enfants=[
				Noeud(Role.STATICTEXT, "Discussion de Personne", niveau=2), Noeud(Role.DOCUMENT, "")]),
		])])
		lignes = page_phoenix.montrer(pagePhoenix.construirePage(fenetre)).split("\n")
		self.assertTrue(any(l.endswith("[heading 2] Messages privés") for l in lignes), lignes)
		self.assertIn("[button] Plus", lignes)
		self.assertIn("[heading 1] Personne", lignes)
		self.assertTrue(any(l.endswith("[heading 2] Discussion de Personne") for l in lignes), lignes)

	def test_niveau_donne_par_phoenix(self):
		# Dans NVDA, Phoenix marque ses titres (niveau UIA) : un texte qu'aucune règle ne prend garde ce niveau.
		texte = Noeud(Role.STATICTEXT, "Activité en cours", niveau=2)
		fenetre = Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.WINDOW, "Profil de Personne", focalisable=True, enfants=[
			_texte("Profil de Personne"), Noeud(Role.BUTTON, "Plus", focalisable=True), texte,
		])])
		lignes = page_phoenix.montrer(pagePhoenix.construirePage(fenetre)).split("\n")
		self.assertIn("[heading 2] Activité en cours", lignes)

	def _lignes(self, *enfants):
		volet = Noeud(Role.PANE, "Discord", focalisable=True, enfants=list(enfants))
		return page_phoenix.montrer(pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[volet]))).split("\n")

	def test_conversation_privee_titre_dans_le_bouton(self):
		# Phoenix 2.0.102170 : le titre 1 est dans le bouton de la personne. La page n'avait aucun titre 1, et l'en-tête
		# (le nom, les dix boutons, la recherche) était une seule ligne.
		def bouton(nom, *enfants):
			return Noeud(Role.BUTTON, nom, focalisable=True, enfants=list(enfants))
		lignes = self._lignes(Noeud(Role.GROUPING, "En-tête du salon", enfants=[
			_texte("Message privé"), bouton("Personne", Noeud(Role.STATICTEXT, "Personne", niveau=1)),
			bouton("Démarrer un appel vocal"), bouton("Messages épinglés")]))
		self.assertEqual(lignes[1:4], ["[heading 1] Personne", "[button] Démarrer un appel vocal", "[button] Messages épinglés"])

	def test_page_amis_banniere_pas_un_titre(self):
		lignes = self._lignes(Noeud(Role.GROUPING, "Amis", enfants=[
			Noeud(Role.STATICTEXT, "Amis", niveau=1), Noeud(Role.BUTTON, "Tous", focalisable=True),
			_texte("Tu cherches une personne bloquée ?"), Noeud(Role.STATICTEXT, "En ligne — 2", niveau=2)]))
		self.assertTrue(lignes[0].endswith("[heading 1] Amis"), lignes)
		self.assertIn("Tu cherches une personne bloquée ?", lignes)
		self.assertIn("[heading 2] En ligne — 2", lignes)

	def test_serveur_bouton_categorie_titre(self):
		# Le nom du serveur est un bouton qui dit plus que son titre : bouton. Une catégorie de salons : titre 3.
		def bouton(nom, titre, niveau):
			return Noeud(Role.BUTTON, nom, focalisable=True, enfants=[Noeud(Role.STATICTEXT, titre, niveau=niveau)])
		lignes = self._lignes(Noeud(Role.GROUPING, "Serveur (serveur)", enfants=[
			bouton("Serveur, actions du serveur", "Serveur", 2),
			Noeud(Role.LIST, "Salons", enfants=[Noeud(Role.LISTITEM, "", enfants=[bouton("Textuels (catégorie)", "Textuels", 3)])])]))
		self.assertTrue(lignes[0].endswith("[button] Serveur, actions du serveur"), lignes)
		self.assertTrue(lignes[1].endswith("[heading 3] [button] Textuels (catégorie)"), lignes)

	def test_titre_d_une_fenetre_toujours_de_niveau_1(self):
		fenetre = Noeud(Role.WINDOW, "Fils", focalisable=True, enfants=[
			Noeud(Role.STATICTEXT, "Fils", niveau=2, enfants=[_texte("Fils")]),
			Noeud(Role.GROUPING, "Aucun fil", enfants=[_texte("Aucun fil"), Noeud(Role.BUTTON, "Créer un fil", focalisable=True)])])
		lignes = page_phoenix.montrer(pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[fenetre]))).split("\n")
		self.assertEqual(lignes[0], "[dialog « Fils »] [heading 1] Fils")
		# Un texte au nom de son groupe n'est pas un titre si Phoenix ne le dit pas.
		self.assertNotIn("heading", lignes[1])

	def test_message_de_la_boite_garde_son_niveau(self):
		# Boîte de réception : le salon en titre 2, ses messages en titres 3 (niveaux de Phoenix).
		message = Noeud(Role.GROUPING, "Personne , salut , 10:07", focalisable=True, enfants=[
			Noeud(Role.STATICTEXT, "Personne 10:07", niveau=3, enfants=[
				Noeud(Role.BUTTON, "Personne", focalisable=True), _texte("10:07")]), _texte("salut")])
		fenetre = Noeud(Role.WINDOW, "Boîte de réception", focalisable=True, enfants=[
			_texte("Boîte de réception"), Noeud(Role.STATICTEXT, "salon-2", niveau=2, enfants=[
				Noeud(Role.BUTTON, "salon-2", focalisable=True)]), message])
		lignes = page_phoenix.montrer(pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[fenetre]))).split("\n")
		self.assertIn("[heading 2] [button] salon-2", lignes)
		self.assertIn("[article] [heading 3] Personne 10:07", lignes)

	def test_profil_comme_chrome(self):
		# Chrome : rôles = simples éléments de liste, parties nommées = groupes (pas de régions).
		titre = lambda nom: Noeud(Role.STATICTEXT, nom, enfants=[_texte(nom)])
		fenetre = Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.WINDOW, "Profil de Personne", focalisable=True, enfants=[
			_texte("Profil de Personne"),
			Noeud(Role.GROUPING, "Bio", enfants=[titre("Bio"), Noeud(Role.GROUPING, "Salut", enfants=[_texte("Salut")])]),
			Noeud(Role.LIST, "Rôles", enfants=[
				Noeud(Role.LISTITEM, "Joueurs", focalisable=True, enfants=[
					_texte("Joueurs"), Noeud(Role.BUTTON, "Supprimer le rôle de Joueurs", focalisable=True)]),
			]),
		])])
		lignes = page_phoenix.montrer(pagePhoenix.construirePage(fenetre)).split("\n")
		self.assertIn("[grouping « Bio »] [heading 2] Bio", lignes)
		self.assertTrue(any(l.endswith("[listitem] Joueurs") for l in lignes), lignes)


class Titres(unittest.TestCase):
	"""Titres et régions de la page web de l'ancien Discord (relevés dans Chrome le 14/12)."""

	def setUp(self):
		fenetre = Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.GROUPING, "", enfants=[
			Noeud(Role.GROUPING, "Serveurs", enfants=[Noeud(Role.TREEVIEW, "", enfants=[
				Noeud(Role.TREEVIEWITEM, "Serveur", focalisable=True)])]),
			Noeud(Role.GROUPING, "Serveur (serveur)", enfants=[
				Noeud(Role.BUTTON, "Serveur, actions du serveur", focalisable=True),
				_texte("Salons"),
				Noeud(Role.LIST, "Salons", enfants=[
					Noeud(Role.LISTITEM, "", enfants=[
						Noeud(Role.BUTTON, "Catégorie (catégorie)", focalisable=True, etats={State.EXPANDED})]),
					Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.LINK, "salon-1", focalisable=True)]),
				]),
			]),
			Noeud(Role.GROUPING, "En-tête du salon", enfants=[
				Noeud(Role.STATICTEXT, "Serveur: salon-1", enfants=[_texte("Serveur"), _texte("salon-1")])]),
			Noeud(Role.GROUPING, "salon-1 (salon)", enfants=[
				_texte("Discussion de salon-1"), Noeud(Role.DOCUMENT, "", enfants=[_texte("vide")])]),
			Noeud(Role.GROUPING, "Membres", enfants=[
				_texte("Liste des membres"),
				Noeud(Role.LIST, "Membres", enfants=[
					Noeud(Role.STATICTEXT, "BOT — 1", enfants=[_texte("BOT"), _texte("— 1")]),
					Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.BUTTON, "Robot", focalisable=True)]),
				]),
			]),
		])])
		self.lignes = page_phoenix.montrer(pagePhoenix.construirePage(fenetre)).split("\n")

	def _ligne(self, morceau):
		return next(ligne for ligne in self.lignes if morceau in ligne)

	def test_regions_comme_la_page_web(self):
		self.assertIn("[navigation « Serveurs »]", self._ligne("Serveurs"))
		self.assertIn("[navigation « Serveur (serveur) »]", self._ligne("Serveur (serveur)"))
		self.assertIn("[main « salon-1 (salon) »]", self._ligne("salon-1 (salon)"))
		self.assertIn("[complementary « Membres »]", self._ligne("« Membres »"))

	def test_niveaux_de_titre(self):
		self.assertIn("[navigation « Serveur (serveur) »] [button] Serveur, actions du serveur", self._ligne("actions du serveur"))
		self.assertIn("[heading 2] Salons", self._ligne("Salons"))
		self.assertIn("[heading 3] [button expanded] Catégorie", self._ligne("Catégorie"))
		self.assertIn("[heading 1]", self._ligne("Serveur: salon-1") if any("Serveur: salon-1" in l for l in self.lignes) else self._ligne("heading 1"))
		self.assertIn("[heading 2] Discussion de salon-1", self._ligne("Discussion"))
		self.assertIn("[heading 2] Liste des membres", self._ligne("Liste des membres"))
		self.assertIn("[heading 3] BOT", self._ligne("BOT"))


class ClicDroit(unittest.TestCase):
	def test_jamais_hors_de_discord(self):
		# Audit 1.3.4 : Alt+Tab pendant les essais de défilement, le clic droit tombait dans une autre application.
		clics = []
		devant = [100]
		# Fenêtres 5 et 100 : Discord (processus 1) ; 200 : une autre application (processus 2).
		processus = {5: 1, 100: 1, 101: 1, 200: 2}
		anciens = {nom: sys.modules.get(nom) for nom in ("winUser", "mouseHandler")}
		sys.modules["winUser"] = types.SimpleNamespace(getForegroundWindow=lambda: devant[0],
			getWindowThreadProcessID=lambda fenetre: (processus[fenetre], 0),
			setCursorPos=lambda x, y: clics.append((x, y)))
		sys.modules["mouseHandler"] = types.SimpleNamespace(doSecondaryClick=lambda: clics.append("clic"))
		cible = Objet()
		cible.windowHandle = 5
		dits = []
		ancienMessage, phoenix.ui.message = phoenix.ui.message, dits.append
		try:
			self.assertTrue(phoenix._clicDroitDansDiscord(cible, 3, 4))
			self.assertEqual(clics, [(3, 4), "clic"])
			# Autre fenêtre de Discord devant (relecture du 16/12) : le clic part.
			devant[0] = 101
			self.assertTrue(phoenix._clicDroitDansDiscord(cible, 3, 4))
			devant[0] = 200
			self.assertFalse(phoenix._clicDroitDansDiscord(cible, 3, 4))
			self.assertEqual(len(clics), 4)
			self.assertEqual(dits, ["Discord is not in the foreground, menu not opened"])
		finally:
			phoenix.ui.message = ancienMessage
			for nom, module in anciens.items():
				if module is None:
					sys.modules.pop(nom, None)
				else:
					sys.modules[nom] = module


class FocusDonneParLExtension(unittest.TestCase):
	"""Le focus que l'extension pose ou annonce : seulement si le joueur est encore dans Discord (audit 1.4.2)."""

	def setUp(self):
		_documentPhoenix()
		self.actions = importlib.import_module("appModules._discordPhoenixActions")
		self.devant, self.focus, self.poses, self.evenements = [5], types.SimpleNamespace(windowHandle=5), [], []
		self.element = types.SimpleNamespace(CurrentName="", SetFocus=lambda: self.poses.append(1),
			BuildUpdatedCache=lambda requete: self.element, FindFirst=lambda portee, condition: self.element)
		client = types.SimpleNamespace(CreatePropertyCondition=lambda *a: None, CompareElements=lambda a, b: a is b)
		uia = types.SimpleNamespace(handler=types.SimpleNamespace(clientObject=client, baseCacheRequest=None),
			TreeScope_Descendants=4, UIA_IsKeyboardFocusablePropertyId=1)
		for remplace in (
			unittest.mock.patch.dict(sys.modules, {
				"UIAHandler": uia, "winUser": types.SimpleNamespace(getForegroundWindow=lambda: self.devant[0],
					getWindowThreadProcessID=lambda fenetre: ({5: 1, 6: 1, 200: 2}[fenetre], 0)),
				"eventHandler": types.SimpleNamespace(queueEvent=lambda nom, objet: self.evenements.append(nom)),
				"NVDAObjects.UIA": types.SimpleNamespace(UIA=lambda UIAElement: types.SimpleNamespace(name=""))}),
			unittest.mock.patch.object(self.actions, "repond", lambda fenetre: True),
			unittest.mock.patch.object(self.actions, "_fenetresUIA", lambda obj: [self.element]),
			unittest.mock.patch.object(self.actions.api, "getFocusObject", lambda: self.focus),
		):
			remplace.start()
			self.addCleanup(remplace.stop)

	def test_fenetre_ouverte_par_entree(self):
		bouton = types.SimpleNamespace(windowHandle=5)
		self.actions.focusDansLaNouvelleFenetre(bouton, 0)
		self.assertEqual((self.poses, self.evenements), ([1], ["gainFocus"]))
		# Alt+Tab juste après Entrée : le focus ne ramène pas Discord devant.
		self.devant[0] = 200
		self.actions.focusDansLaNouvelleFenetre(bouton, 0)
		self.assertEqual((self.poses, self.evenements), ([1], ["gainFocus"]))

	def test_annonce_seulement_dans_discord(self):
		self.actions.annoncerLeFocus(self.element, 5)
		self.assertEqual(self.evenements, ["gainFocus"])
		for devant, fenetre in ((200, 5), (5, 200)):
			self.devant[0], self.focus = devant, types.SimpleNamespace(windowHandle=fenetre)
			self.actions.annoncerLeFocus(self.element, 5)
		self.assertEqual(self.evenements, ["gainFocus"])


class ToucheApplications(unittest.TestCase):
	"""Touche Applications en mode navigation (essais du 26/12) : un message au-dessus de la partie visible ne donnait
	rien, un texte simple ouvrait le menu d'un autre message, et fermer le menu faisait perdre la place."""

	LISTE, FENETRE = (300, 100, 1300, 900), (0, 0, 1400, 1000)

	def setUp(self):
		self.clics, self.dits, self.molette, self.attentes = [], [], [], []
		self.lieu = (300, 200, 1300, 240)
		essai = self

		class Element:
			def __init__(self, type_, lire):
				self.CurrentControlType, self.lire = type_, lire

			@property
			def CurrentBoundingRectangle(self):
				return types.SimpleNamespace(**dict(zip(("left", "top", "right", "bottom"), self.lire())))

		class Nul:
			"""Un pointeur COM nul : faux, et toute lecture échoue."""

			def __bool__(self):
				return False

			def __getattr__(self, nom):
				raise ValueError("NULL COM pointer access")
		self.element = Element(50026, lambda: essai.lieu)
		self.liste = Element(50008, lambda: essai.LISTE)
		parents = {self.element: self.liste, self.liste: Nul()}
		marcheur = types.SimpleNamespace(GetParentElement=lambda e: parents[e])
		self.anciens = {nom: sys.modules.get(nom) for nom in ("UIAHandler", "winUser")}
		sys.modules["UIAHandler"] = types.SimpleNamespace(
			handler=types.SimpleNamespace(clientObject=types.SimpleNamespace(RawViewWalker=marcheur)))
		self.cible = Objet(Role.GROUPING, "Auteur , bonjour , 10:07")
		self.cible.UIAElement, self.cible.windowHandle = self.element, 7
		self.phoenix = {nom: getattr(phoenix, nom) for nom in ("_clicDroitDansDiscord", "posterMessages", "repond")}
		phoenix._clicDroitDansDiscord = lambda cible, x, y: self.clics.append((x, y))
		phoenix.posterMessages = lambda fenetre, messages: self.molette.extend(messages)
		phoenix.repond = lambda fenetre: True
		self.callLater, phoenix.core.callLater = phoenix.core.callLater, lambda delai, f, *args: self.attentes.append(
			lambda: f(*args))
		self.message, phoenix.ui.message = phoenix.ui.message, self.dits.append

	def tearDown(self):
		for nom, valeur in self.phoenix.items():
			setattr(phoenix, nom, valeur)
		phoenix.core.callLater, phoenix.ui.message = self.callLater, self.message
		for nom, module in self.anciens.items():
			if module is None:
				sys.modules.pop(nom, None)
			else:
				sys.modules[nom] = module

	def _ouvrir(self):
		phoenix.PartiePhoenix()._clicDroitVisible(self.cible, phoenix.ESSAIS_VISIBLE, True)

	def test_element_visible_clique_tout_de_suite(self):
		self._ouvrir()
		self.assertEqual((self.clics, self.attentes, self.molette), ([(800, 220)], [], []))

	def test_message_amene_par_discord(self):
		# Le focus suffit : Discord fait défiler les messages. Aucune molette.
		self.lieu = (300, -2700, 1300, -2660)
		self._ouvrir()
		self.assertEqual((self.clics, len(self.attentes)), ([], 1))
		self.lieu = (300, 60, 1300, 140)
		self.attentes.pop()()
		# Visible en partie : cliqué dans sa partie visible.
		self.assertEqual((self.clics, self.attentes, self.molette), ([(800, 122)], [], []))

	def test_serveur_amene_par_la_molette(self):
		# Le focus ne fait pas défiler les serveurs : la molette, de la distance qu'il faut (100 px par cran).
		self.lieu = (300, -480, 1300, -440)
		self._ouvrir()
		self.attentes.pop()()
		message, sens, _place = self.molette[0]
		self.assertEqual((len(self.molette), sens >> 16), (1, 120 * 9))
		self.lieu = (300, 420, 1300, 460)
		self.attentes.pop()()
		self.assertEqual(self.clics, [(800, 440)])

	def test_molette_vers_le_bas(self):
		self.assertEqual(phoenix.cransVers((0, 1500, 10, 1540), self.LISTE), -10)
		self.assertEqual(phoenix.cransVers((0, 890, 10, 930), self.LISTE), -4)
		self.assertEqual(phoenix.cransVers((0, -99999, 10, -99959), self.LISTE), 200)

	def test_jamais_visible(self):
		self.lieu = (300, -480, 1300, -440)
		self._ouvrir()
		while self.attentes:
			self.attentes.pop()()
		self.assertEqual((self.clics, self.dits), ([], ["Element not visible, menu not opened"]))

	def test_hors_d_une_liste(self):
		# En haut de l'arbre, le pointeur nul s'arrête là (il levait une erreur à chaque appui).
		self.assertIsNone(ecriture.listeQuiContient(self.liste))
		self.assertIs(ecriture.listeQuiContient(self.element), self.liste)

	def test_pas_de_menu_pour_un_volet(self):
		fenetre = Objet(Role.WINDOW, "Discord")
		for role, nom, attendu in (
			(Role.PANE, "Discord", True), (Role.LIST, "Messages", True), (Role.GROUPING, "", True),
			(Role.GROUPING, "Auteur , bonjour , 10:07", False), (Role.BUTTON, "Aide", False), (Role.LINK, "Personne", False),
			(Role.TREEVIEWITEM, "Serveur", False),
		):
			self.assertEqual(ecriture.sansMenu(Objet(role, nom), fenetre), attendu, (role, nom))
		self.assertTrue(ecriture.sansMenu(fenetre, fenetre))

	def _touche(self, cible, focus):
		"""La touche Applications en mode navigation, curseur sur cible : (menu demandé pour, focus mis sur)."""
		demandes, focus_ = [], []
		document = types.SimpleNamespace(passThrough=False, currentFocusableNVDAObject=cible, casesACocher=None,
			rootNVDAObject=Objet(Role.WINDOW, "Discord"), menuDemande=demandes.append, focusSansParler=focus_.append)
		focus.treeInterceptor = document
		api = sys.modules["api"]
		ancien, api.getFocusObject = api.getFocusObject, lambda: focus
		try:
			phoenix.PartiePhoenix().script_menuContextuel(types.SimpleNamespace(send=lambda: self.dits.append("touche")))
		finally:
			api.getFocusObject = ancien
		return demandes, focus_

	def test_touche_sur_un_message(self):
		self.assertEqual(self._touche(self.cible, Objet(Role.EDITABLETEXT, "Écrire")), ([self.cible], [self.cible]))
		self.assertEqual((self.clics, self.dits), ([(800, 220)], []))

	def test_discord_fige_la_touche_ne_lit_rien(self):
		# Audit 1.4.2 : l'élément du curseur était cherché dans Discord figé, NVDA attendait avec lui.
		phoenix.repond = lambda fenetre: False

		class Focus:
			windowClassName, windowHandle, essai = "Zed::Window", 7, self

			def __getattr__(self, nom):
				self.essai.fail("lecture de Discord figé : %s" % nom)
		with unittest.mock.patch.object(sys.modules["api"], "getFocusObject", lambda: Focus()):
			phoenix.PartiePhoenix().script_menuContextuel(None)
		self.assertEqual((self.clics, self.dits), ([], ["Discord is not responding"]))

	def test_discord_fige_le_mot_n_est_pas_corrige(self):
		phoenix.repond = lambda fenetre: False
		sys.modules["winUser"] = types.SimpleNamespace(getForegroundWindow=lambda: 7)
		zone = types.SimpleNamespace(windowHandle=7, makeTextInfo=lambda place: self.fail("lecture de Discord figé"))
		phoenix.PartiePhoenix()._appliquerCorrection(zone, FauxVerificateur(), "fautte", ("remplacer", "faute"), None, float("-inf"))
		self.assertEqual((self.molette, self.dits), ([], ["Discord is not responding"]))

	def test_touche_sur_un_texte_hors_de_tout_element(self):
		volet = Objet(Role.PANE, "Discord")
		self.assertEqual(self._touche(volet, Objet(Role.EDITABLETEXT, "Écrire")), ([], []))
		self.assertEqual((self.clics, self.dits), ([], ["No menu for this element"]))


class RetourDuMenu(unittest.TestCase):
	"""Le menu de la touche Applications se ferme : mode navigation, curseur à la même place (essais du 26/12 : NVDA
	relisait tout le message, laissait un serveur en mode formulaire, ou ne disait que le titre de la fenêtre)."""

	def setUp(self):
		module, _envois = _documentPhoenix()
		self.document = document = module.DocumentPhoenix.__new__(module.DocumentPhoenix)
		actions = sys.modules["appModules._discordPhoenixActions"]
		self.nvda, self.lues, self.modes = [], [], []
		module.browseMode.BrowseModeDocumentTreeInterceptor.event_gainFocus = (
			lambda document, obj, suite: self.nvda.append(obj))
		actions.browseMode.reportPassThrough = lambda document: self.modes.append(document.passThrough)
		document.rootNVDAObject = types.SimpleNamespace(role=Role.WINDOW)
		document._page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", rid=(1,), enfants=[
			Noeud(Role.LIST, "Messages", rid=(2,), enfants=[self._message(n) for n in (1, 2, 3)])]))
		document._relire = lambda raison="autre": False
		document._allerEtLire = self.lues.append
		document.passThrough = False
		self.place = document._page.texte.index("suite 2") + 3
		document._selection = (self.place, self.place)
		self.message = types.SimpleNamespace(role=Role.GROUPING, parent=None)
		self.option = types.SimpleNamespace(role=Role.MENUITEM, parent=None)
		self.zone = types.SimpleNamespace(role=Role.EDITABLETEXT, parent=None)

	def _message(self, n):
		texte = "bonjour %d\nsuite %d" % (n, n)
		return Noeud(Role.LISTITEM, "", rid=(3, n), enfants=[
			Noeud(Role.GROUPING, "Auteur , %s , 10:0%d" % (texte, n), focalisable=True, rid=(4, n), enfants=[
				Noeud(Role.STATICTEXT, texte, rid=(5, n))])])

	def _ouvrirLeMenu(self):
		self.document.menuDemande(self.message)
		# Le focus posé sur le message avant le clic droit : NVDA s'en occupe (sans rien dire).
		self.document.event_gainFocus(self.message, None)
		self.document.event_gainFocus(self.option, None)
		self.document.passThrough = True
		self.document._selection = (0, 0)
		del self.nvda[:]

	def test_touche_applications_comptee(self):
		# Relecture du 27/12 : le focus d'un salon tout juste ouvert, ou Ctrl+Fin, pouvait fermer le menu.
		avant = time.monotonic()
		self.document._salonOuvertA = avant - 1
		self.document.menuDemande(self.message)
		self.assertGreaterEqual(self.document._derniereToucheVoulue, avant)
		self.assertTrue(self.document._toucheDepuisLOuverture())

	def test_ferme_par_echap(self):
		# Discord rend le focus au message, à la fenêtre ou à la zone pour écrire.
		for ouRevient in (self.message, self.document.rootNVDAObject, self.zone):
			self._ouvrirLeMenu()
			self.document._avantMenu["echap"] = True
			self.document.event_gainFocus(ouRevient, None)
			self.assertEqual((self.nvda, self.lues, self.modes), ([], [self.place], [False]))
			self.assertFalse(self.document.passThrough)
			# Un second événement pour le message ne sera pas dit.
			self.assertIs(self.document._objPendingFocusBeforeActivate, self.message)
			del self.lues[:], self.modes[:]
			self.document._selection = (self.place, self.place)

	def test_option_sans_suite(self):
		# « Copier le texte » : le menu se ferme, le focus revient au message.
		self._ouvrirLeMenu()
		self.document.event_gainFocus(self.message, None)
		self.assertEqual((self.nvda, self.lues), ([], [self.place]))

	def test_option_qui_mene_ailleurs(self):
		# « Répondre » : la zone pour écrire, en mode formulaire. NVDA suit, et la place est oubliée.
		self._ouvrirLeMenu()
		self.document.event_gainFocus(self.zone, None)
		self.assertEqual((self.nvda, self.lues, self.document.passThrough), ([self.zone], [], True))
		self.document.event_gainFocus(self.message, None)
		self.assertEqual((len(self.nvda), self.lues), (2, []))

	def test_menu_ouvert_plus_tard_autrement(self):
		# Le clic droit n'a rien ouvert ; plus tard, Entrée sur un bouton ouvre un autre menu.
		self.document.menuDemande(self.message)
		self.document._avantMenu["demande"] -= 60
		self.document.event_gainFocus(self.option, None)
		self.document.event_gainFocus(self.message, None)
		self.assertEqual((len(self.nvda), self.lues), (2, []))

	def test_echap_dans_le_menu_le_note(self):
		self._ouvrirLeMenu()
		api, envois = sys.modules["api"], []
		ancien, api.getFocusObject = api.getFocusObject, lambda: self.option
		try:
			self.document.script_echap(types.SimpleNamespace(send=lambda: envois.append(1)))
		finally:
			api.getFocusObject = ancien
		self.assertEqual((envois, self.document._avantMenu["echap"]), ([1], True))
		# Échap ne fermait qu'un sous-menu : on est encore dans le menu.
		self.document.event_gainFocus(self.option, None)
		self.assertFalse(self.document._avantMenu["echap"])

	def test_focus_sans_parler(self):
		faits = []
		speech = sys.modules.get("speech")
		sys.modules["speech"] = types.SimpleNamespace(speakObject=lambda obj, raison: faits.append(raison.name))
		raisons = sys.modules["controlTypes"].OutputReason
		if not hasattr(raisons, "ONLYCACHE"):
			sys.modules["controlTypes"].OutputReason = enum.Enum("OutputReason", "FOCUS CARET QUICKNAV ONLYCACHE")
		cible = types.SimpleNamespace(setFocus=lambda: faits.append("focus"))
		try:
			self.document.focusSansParler(cible)
		finally:
			sys.modules["controlTypes"].OutputReason = raisons
			if speech is None:
				del sys.modules["speech"]
			else:
				sys.modules["speech"] = speech
		self.assertEqual(faits, ["focus", "ONLYCACHE"])
		self.assertIs(self.document._objPendingFocusBeforeActivate, cible)


class ModeNavigationDesactive(unittest.TestCase):
	def test_aucune_page_meme_avec_nvda_espace(self):
		# Joueur, 16/12 : NVDA+espace recréait la page (update force=True) malgré le réglage.
		objets = importlib.import_module("appModules._discordPhoenixObjets")
		config = sys.modules["config"]
		avant, config.conf = config.conf, {"discordAppAccess": {"browseMode": False}}
		try:
			with self.assertRaises(NotImplementedError):
				objets.RacinePhoenix._get_treeInterceptorClass(object())
			self.assertFalse(objets.RacinePhoenix._get_shouldCreateTreeInterceptor(object()))
			config.conf["discordAppAccess"]["browseMode"] = True
			self.assertEqual(objets.RacinePhoenix._get_treeInterceptorClass(object()).__name__, "DocumentPhoenix")
		finally:
			config.conf = avant


class SixiemeServeur(unittest.TestCase):
	"""Ctrl+6 en AZERTY (« - ») : Phoenix ne fait rien, l'extension ouvre le 6e élément de la liste des serveurs."""

	def test_serveurs_lus_dans_l_arbre_deja_relu(self):
		# Joueur, 16/12 : Ctrl+6 prenait 0,5 à 1 s (recherche dans toute la fenêtre). L'arbre relu suffit ;
		# un serveur rangé dans un dossier n'est pas du premier niveau.
		reperes = importlib.import_module("appModules._discordPhoenixReperes")
		dossier = Noeud(Role.TREEVIEWITEM, "Dossier", enfants=[Noeud(Role.TREEVIEWITEM, "Rangé")])
		arbre = Noeud(Role.TREEVIEW, "Serveurs", enfants=[Noeud(Role.TREEVIEWITEM, "Messages privés"),
			Noeud(Role.GROUPING, enfants=[Noeud(Role.TREEVIEWITEM, "Serveur 1"), dossier,
				Noeud(Role.TREEVIEWITEM, "Serveur 2")])])
		racine = Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.GROUPING, enfants=[arbre])])
		self.assertEqual([n.nom for n in reperes.serveursDuPremierNiveau(racine)],
			["Messages privés", "Serveur 1", "Dossier", "Serveur 2"])
		self.assertEqual(reperes.serveursDuPremierNiveau(Noeud(Role.WINDOW)), [])

	def test_mp_non_lus_pas_comptes(self):
		# Joueur, 16/12 : avec un MP non lu (groupe avant celui des serveurs), Ctrl+6 ouvrait le serveur d'avant.
		reperes = importlib.import_module("appModules._discordPhoenixReperes")
		arbre = Noeud(Role.TREEVIEW, "Serveurs", enfants=[Noeud(Role.TREEVIEWITEM, "Messages privés"),
			Noeud(Role.GROUPING, enfants=[Noeud(Role.TREEVIEWITEM, "Personne")]),
			Noeud(Role.GROUPING, enfants=[Noeud(Role.TREEVIEWITEM, "Serveur %d" % n) for n in range(1, 8)]),
			Noeud(Role.TREEVIEWITEM, "Ajouter")])
		noms = [n.nom for n in reperes.serveursDuPremierNiveau(Noeud(Role.WINDOW, enfants=[arbre]))]
		self.assertEqual(noms[5], "Serveur 5")
		self.assertNotIn("Personne", noms)

	def _essai(self, fenetre, caractere, nombre=8, repondu=True):
		envoyes, choisis = [], []
		self.dits = []

		class Element:
			def __init__(self, nom, type=3, enfants=()):
				self.nom, self.CurrentControlType, self.enfants, self.suivant = nom, type, list(enfants), None
				for avant, apres in zip(self.enfants, self.enfants[1:]):
					avant.suivant = apres

			def GetCurrentPattern(self, motif):
				element = self
				return types.SimpleNamespace(QueryInterface=lambda i: types.SimpleNamespace(
					Select=lambda: choisis.append(element.nom)))

		# Comme Phoenix (relevé du 16/12) : « Messages privés », groupe des MP non lus, groupe des serveurs.
		serveurs = Element("groupe", 5, [Element("S%d" % n) for n in range(2, nombre + 1)])
		arbre = Element("liste", 2, [Element("S1"), Element("mp", 5, [Element("MP non lu")]), serveurs,
			Element("Ajouter")] if nombre > 4 else [Element("S1"), serveurs])
		racine = types.SimpleNamespace(FindFirst=lambda portee, condition: arbre)
		marcheur = types.SimpleNamespace(GetFirstChildElement=lambda e: e.enfants[0] if e.enfants else None,
			GetNextSiblingElement=lambda e: e.suivant)
		client = types.SimpleNamespace(ElementFromHandle=lambda h: racine, CreatePropertyCondition=lambda *a: None,
			RawViewWalker=marcheur)
		_module("UIAHandler", handler=types.SimpleNamespace(clientObject=client), TreeScope_Descendants=4,
			TreeScope_Children=2, UIA_ControlTypePropertyId=1, UIA_TreeControlTypeId=2, UIA_TreeItemControlTypeId=3,
			UIA_SelectionItemPatternId=4, IUIAutomationSelectionItemPattern=object)
		anciens = (phoenix.caractereDeLaTouche, sys.modules["api"].getFocusObject, phoenix.repond, phoenix.ui.message)
		phoenix.caractereDeLaTouche = lambda vk: caractere
		phoenix.repond = lambda fenetre: repondu
		phoenix.ui.message = self.dits.append
		focus = Objet(windowClassName=fenetre)
		focus.windowHandle = 1
		sys.modules["api"].getFocusObject = lambda: focus
		try:
			phoenix.PartiePhoenix().script_sixiemeServeur(types.SimpleNamespace(send=lambda: envoyes.append(1)))
		finally:
			(phoenix.caractereDeLaTouche, sys.modules["api"].getFocusObject, phoenix.repond,
				phoenix.ui.message) = anciens
		return choisis, envoyes

	def test_discord_fige_rien_n_est_lu(self):
		# Audit 1.3.4 : une commande qui lit Discord le dit figé au lieu d'attendre avec lui.
		self.assertEqual(self._essai("Zed::Window", "-", repondu=False), ([], []))
		self.assertEqual(self.dits, ["Discord is not responding"])

	def test_azerty_ouvre_le_sixieme(self):
		self.assertEqual(self._essai("Zed::Window", "-"), (["S6"], []))

	def test_liste_trop_courte_laisse_la_touche(self):
		self.assertEqual(self._essai("Zed::Window", "-", nombre=4), ([], [1]))

	def test_autre_clavier_laisse_la_touche_a_discord(self):
		self.assertEqual(self._essai("Zed::Window", "6"), ([], [1]))

	def test_ancien_discord_inchange(self):
		self.assertEqual(self._essai("Chrome_RenderWidgetHostHWND", "-"), ([], [1]))


class Bascules(unittest.TestCase):
	def test_valeur_absente_jamais_semi_cochee(self):
		self.assertEqual(structure.roleEtEtatsDeBascule(Role.BUTTON, None, None), (Role.BUTTON, set()))
		role, etats = structure.roleEtEtatsDeBascule(Role.LIST, 2, None)
		self.assertEqual(etats, set())

	def test_micro_et_son_sont_des_interrupteurs(self):
		self.assertEqual(structure.roleEtEtatsDeBascule(Role.BUTTON, 0, None), (Role.SWITCH, set()))
		self.assertEqual(structure.roleEtEtatsDeBascule(Role.BUTTON, 1, None), (Role.SWITCH, {State.ON}))

	def test_reaction_reste_un_bouton(self):
		self.assertEqual(structure.roleEtEtatsDeBascule(Role.BUTTON, 1, 0), (Role.TOGGLEBUTTON, {State.PRESSED, State.COLLAPSED}))

	def _page(self, muet, sourdine):
		cases = [
			Noeud(Role.SWITCH, "Rendre muet", focalisable=True, etats={State.ON} if muet else set(), rid=(1,)),
			Noeud(Role.SWITCH, "Mettre en sourdine", focalisable=True, etats={State.ON} if sourdine else set(), rid=(2,)),
			Noeud(Role.SWITCH, "", focalisable=True, rid=(3,)), _texte("Partage ton écran"),
		]
		return pagePhoenix.construirePage(Noeud(Role.GROUPING, "", enfants=cases))

	def test_case_sans_nom_prend_le_texte_suivant(self):
		self.assertEqual(reperes.casesACocher(self._page(False, False))[(3,)], ("Partage ton écran", False))

	def test_annonce_de_ce_qui_a_change(self):
		avant = reperes.casesACocher(self._page(False, False))
		apres = reperes.casesACocher(self._page(True, False))
		self.assertEqual(reperes.casesChangees(avant, apres), [("Rendre muet", True)])
		self.assertEqual(reperes.casesChangees(apres, apres), [])


def _documentPhoenix():
	"""Le module du document de Phoenix, chargé avec de faux modules NVDA (mode navigation, clavier)."""
	controlTypes = sys.modules["controlTypes"]
	if not hasattr(controlTypes, "OutputReason"):
		controlTypes.OutputReason = enum.Enum("OutputReason", "FOCUS CARET QUICKNAV")

	class Interceptor:
		actives = []

		def shouldPassThrough(self, obj, reason=None):
			return True

		def _activateNVDAObject(self, obj):
			self.actives.append(obj)

	class ElementDeNVDA:
		"""TextInfoQuickNavItem de NVDA : ce qui est fait est noté dans document.faits, avec la place de l'élément."""

		def __init__(self, itemType, document, textInfo):
			self.itemType, self.document, self.textInfo = itemType, document, textInfo

		def isChild(self, parent):
			return "règle de NVDA"

		def report(self, readUnit=None):
			self.document.faits.append(("dit", self.textInfo))

		def moveTo(self):
			self.document.faits.append(("va", self.textInfo))

		def activate(self):
			self.document.faits.append(("active", self.textInfo))

	offsets = _module("textInfos.offsets", OffsetsTextInfo=type("OffsetsTextInfo", (), {}), Offsets=lambda *place: place)
	champ = type("ControlField", (dict,), {
		"PRESCAT_CONTAINER": "conteneur", "getPresentationCategory": lambda self, *args, **kwargs: "une ligne"})
	_module("textInfos", offsets=offsets, FieldCommand=lambda commande, champ: (commande, champ), ControlField=champ,
		UNIT_CONTROLFIELD="controlField")
	_module("browseMode", BrowseModeDocumentTreeInterceptor=Interceptor,
		BrowseModeDocumentTextInfo=type("BrowseModeDocumentTextInfo", (), {}), TextInfoQuickNavItem=ElementDeNVDA)
	for nom in ("braille", "wx"):
		_module(nom)
	# Discord au premier plan, quelle que soit la fenêtre.
	_module("winUser", getForegroundWindow=lambda: 1, getWindowThreadProcessID=lambda fenetre: (1, 0))
	envois = []
	_module("keyboardHandler", KeyboardInputGesture=types.SimpleNamespace(
		fromName=lambda nom: types.SimpleNamespace(send=lambda: envois.append(nom))))
	sys.modules["core"].callLater = lambda delai, fonction, *args: fonction(*args)
	# File des événements de NVDA : exécutée tout de suite, sauf si un essai la retient (EN_FILE non None).
	if "queueHandler" not in sys.modules:
		file = _module("queueHandler", eventQueue="événements", EN_FILE=None)
		file.queueFunction = lambda nom, fonction, *args, **kwargs: (
			file.EN_FILE.append(fonction) if file.EN_FILE is not None else fonction(*args))
	module = importlib.import_module("appModules._discordPhoenixDocument")
	return module, envois


class ChampsPourNVDA(unittest.TestCase):
	"""Ce que NVDA reçoit de la page : les textes et leurs champs."""

	def test_arborescence_dite_une_fois_comme_une_liste(self):
		_documentPhoenix()
		serveurs = [Noeud(Role.TREEVIEWITEM, "Serveur %d" % n, focalisable=True) for n in (1, 2)]
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[
			Noeud(Role.TREEVIEW, "", enfants=serveurs), Noeud(Role.LINK, "Aide", focalisable=True)]))
		module = sys.modules["appModules._discordPhoenixTexte"]
		texte = module.TextePhoenix.__new__(module.TextePhoenix)
		texte.obj, texte._startOffset, texte._endOffset = types.SimpleNamespace(_page=page), 0, len(page.texte)
		champs = {c[1]["role"]: c[1] for c in texte.getTextWithFields() if isinstance(c, tuple) and c[0] == "controlStart"}
		self.assertEqual(champs[Role.TREEVIEW].getPresentationCategory([], {}), "conteneur")
		self.assertEqual(champs[Role.LINK].getPresentationCategory([], {}), "une ligne")
		self.assertEqual(dict(champs[Role.TREEVIEW])["role"], Role.TREEVIEW)


class EntreeSurUnServeur(unittest.TestCase):
	"""Entrée sur un serveur ou un MP de la liste : validé tout de suite, sans mode formulaire (demande du joueur)."""

	def setUp(self):
		self.module, self.envois = _documentPhoenix()
		self.document = self.module.DocumentPhoenix.__new__(self.module.DocumentPhoenix)
		self.serveur = types.SimpleNamespace(role=Role.TREEVIEWITEM, parent=None, focus=[])
		self.serveur.setFocus = lambda: self.serveur.focus.append(1)
		self.document.rootNVDAObject = types.SimpleNamespace(windowHandle=1)
		# Phoenix a mis le focus sur l'élément demandé, pas dans une zone d'écriture.
		actions = sys.modules["appModules._discordPhoenixActions"]
		surveillance = sys.modules["appModules._discordPhoenixSurveillance"]
		for module, nom, faux in ((actions, "repond", lambda fenetre: True), (surveillance, "repond", lambda fenetre: True),
				(actions, "autreZoneDEcritureFocalisee", lambda cible: None)):
			remplacement = unittest.mock.patch.object(module, nom, faux)
			remplacement.start()
			self.addCleanup(remplacement.stop)

	def test_aucune_relecture_avant_une_touche_en_mode_formulaire(self):
		base = self.module.browseMode.BrowseModeDocumentTreeInterceptor
		base.getAlternativeScript = lambda self, gesture, script: script
		relectures = []
		self.document._relire = lambda *raison: relectures.append(1)
		self.document._salonChange = lambda: relectures.append(2)
		self.document._lectureContinue = lambda: False
		self.document._derniereLecture = 0
		self.document.passThrough = True
		self.assertEqual(self.document.getAlternativeScript(None, "script"), "script")
		self.assertEqual(relectures, [])
		# En mode navigation, la page est toujours relue avant la touche si elle est vieille.
		self.document.passThrough = False
		self.document.getAlternativeScript(None, "script")
		self.assertEqual(relectures, [2, 1])

	def test_lecture_continue_vue(self):
		# Audit 1.3.4 : « import sayAll » échouait toujours, la lecture continue n'était jamais vue.
		enCours = [True]
		anciens = {nom: sys.modules.get(nom) for nom in ("speech", "speech.sayAll")}
		sys.modules["speech"] = types.ModuleType("speech")
		sys.modules["speech.sayAll"] = types.SimpleNamespace(
			SayAllHandler=types.SimpleNamespace(isRunning=lambda: enCours[0]))
		try:
			self.assertTrue(self.document._lectureContinue())
			enCours[0] = False
			self.assertFalse(self.document._lectureContinue())
		finally:
			for nom, module in anciens.items():
				if module is None:
					sys.modules.pop(nom, None)
				else:
					sys.modules[nom] = module

	def test_sonde_en_echec_ne_relit_pas_sans_fin(self):
		# Audit 1.3.4 : une sonde en échec à chaque tic faisait une relecture complète toutes les 500 ms.
		surveillance = sys.modules["appModules._discordPhoenixSurveillance"]
		self.document._requeteSonde = object()
		self.document.rootNVDAObject = types.SimpleNamespace(UIAElement=None)  # BuildUpdatedCache : erreur
		reponses = [self.document._sondeVoitUnChangement() for _ in range(surveillance.ECHECS_SONDE_MAX + 2)]
		self.assertEqual(reponses, [True] * surveillance.ECHECS_SONDE_MAX + [False, False])
		del self.document.rootNVDAObject

	def test_lecture_complete_en_echec_espacee(self):
		# Audit 1.4.2 : sonde et lecture complète en échec, 20 lectures complètes en 20 réveils (10 s).
		surveillance = sys.modules["appModules._discordPhoenixSurveillance"]
		document, horloge, essais, reussit = self.document, [1000.0], [], []

		def lire():
			essais.append(horloge[0])
			if not reussit:
				raise OSError("UIA")
			document._toutSale = False
			return True
		document._relireSansMesure = lire
		document._sondeVoitUnChangement = lambda: False
		document._relireZones = lambda avantTouche: False
		document._derniereLectureComplete, document._toutSale = 1000.0, True

		def reveils(nombre):
			for _ in range(nombre):
				horloge[0] += 0.5
				try:
					document._relireSiBesoin()
				except OSError:
					pass
			return len(essais)
		with unittest.mock.patch.object(surveillance.time, "monotonic", lambda: horloge[0]):
			# Trois essais de suite, puis 1, 2, 5 et 10 s après le précédent, toutes les 10 s ensuite.
			self.assertEqual(reveils(70), surveillance.ECHECS_SONDE_MAX + 5)
			ecarts = [b - a for a, b in zip(essais, essais[1:])]
			self.assertEqual(ecarts, [0.5, 0.5, 1.0, 2.0, 5.0, 10.0, 10.0])
			# Un salon s'ouvre pendant ce temps : essayé tout de suite, mais une fois, pas à chaque réveil.
			reveils(1)
			document._programmerApresChangement = lambda: self.fail("salon suivi sans être lu")
			for titre, attendus in (("salon-1", 1), ("salon-1", 1), ("salon-2", 2), ("salon-2", 2)):
				document._titreDeFenetre = lambda: titre
				try:
					document._relireApresChangement()
				except OSError:
					pass
				self.assertEqual(len(essais), surveillance.ECHECS_SONDE_MAX + 5 + attendus)
			# Discord va mieux : tout repart au premier succès.
			reussit.append(1)
			reveils(21)
			self.assertEqual((document._echecsLecture, document._toutSale), (0, False))
			self.assertFalse(document._lectureEnEchec())

	def test_page_remise_par_nvda_alt_n_deja_entree(self):
		# Relecture du 27/12 : _hadFirstGainFocus restait faux, NVDA croyait la page jamais entrée.
		racine = _fenetre()
		self.document._page, self.document._selection = pagePhoenix.construirePage(racine), (0, 0)
		for rid, _place in ((None, 0), (next(iter(self.document._page.parRid), None), 0)):
			self.document._hadFirstGainFocus = False
			with unittest.mock.patch.object(self.module, "ridDe", lambda obj: rid):
				self.document.curseurSurLeFocus(object())
			self.assertTrue(self.document._hadFirstGainFocus)

	def test_rapport_malgre_une_lecture_en_echec(self):
		def echoue(*args):
			raise OSError("UIA")
		racine = _fenetre()
		self.document._page, self.document._selection = pagePhoenix.construirePage(racine), (0, 0)
		self.document._racine, self.document._relire = racine, echoue
		self.assertIn("Arbre de Phoenix", self.document.texteDuRapport())

	def test_rapport_sans_aucune_lecture(self):
		# Audit 1.4.2 : NVDA+alt+r échouait si la toute première lecture de la page avait échoué.
		self.document._relire = lambda raison="autre": False
		self.assertIn("pas encore lue", self.document.texteDuRapport())
		racine = _fenetre()
		self.document._racine, self.document._page, self.document._selection = racine, pagePhoenix.construirePage(racine), (0, 0)
		self.assertIn("Arbre de Phoenix", self.document.texteDuRapport())

	def test_discord_fige_aucune_relecture(self):
		# Audit 1.3.4 : _relire et _relireSiBesoin ne lisent rien si Discord est figé, quel que soit l'appelant.
		self.document._discordRepond = lambda: False
		self.document._relireSansMesure = lambda: self.fail("lecture pendant le blocage")
		self.document._sondeVoitUnChangement = lambda: self.fail("sonde pendant le blocage")
		self.document._nomChange = True
		self.assertFalse(self.document._relire())
		self.assertFalse(self.document._relireSiBesoin())

	def test_aller_au_bouton_des_recents_en_mode_formulaire(self):
		# Relecture du 16/12 : « Aller à » (NVDA+F7) sur le bouton ajouté donnait le focus à la racine.
		texte = sys.modules["appModules._discordPhoenixTexte"]
		browse = texte.browseMode
		annonces, selections = [], []
		ancien = getattr(browse, "reportPassThrough", None)
		browse.reportPassThrough = annonces.append
		try:
			document = types.SimpleNamespace(passThrough=True, _objetDeFiche=lambda fiche: None, _page=None,
				_set_selection=lambda info, reason=None: selections.append(info))
			element = texte.ElementRapide.__new__(texte.ElementRapide)
			element.document, element._pageLue = document, None
			element.fiche = None
			element.textInfo = types.SimpleNamespace(copy=lambda: types.SimpleNamespace(collapse=lambda: None))
			element.moveTo()
		finally:
			browse.reportPassThrough = ancien
		self.assertFalse(document.passThrough)
		self.assertEqual((len(annonces), len(selections)), (1, 1))

	def test_element_choisi_retrouve_apres_une_relecture(self):
		# Audit 1.4.2 : un message arrivé pendant que NVDA+F7 est ouvert, et l'action partait sur un autre élément.
		texte = sys.modules["appModules._discordPhoenixTexte"]

		def page(*serveurs):
			lien = lambda nom, rid: Noeud(Role.LINK, nom, focalisable=True, rid=rid)  # noqa: E731
			titre = Noeud(Role.STATICTEXT, "Titre", niveau=2, rid=(8,), enfants=[
				Noeud(Role.BUTTON, "Titre", focalisable=True, rid=(8,))])
			racine = Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.GROUPING, "Partie", enfants=[
				lien("Serveur %d" % n, (7, n)) for n in serveurs] + [titre])])
			return pagePhoenix.construirePage(racine)
		document = types.SimpleNamespace(_page=page(1, 2, 3), passThrough=False, faits=[], makeTextInfo=lambda place: place)
		dits = []

		def element(genre, nom):
			fiche = next(f for f in reperes.fichesDuType(document._page, genre, "next", None)
				if document._page.texte[f.debut:f.fin].strip() == nom)
			return texte.ElementRapide(genre, document, fiche)

		def dernier():
			quoi, (debut, fin) = document.faits.pop()
			return quoi, document._page.texte[debut:fin].strip()
		with unittest.mock.patch.object(sys.modules["ui"], "message", dits.append):
			lien, autre, titre = element("link", "Serveur 2"), element("link", "Serveur 2"), element("heading", "Titre")
			document._page = page(9, 8, 1, 2, 3)
			for geste, quoi in (("activate", "active"), ("report", "dit"), ("moveTo", "va")):
				getattr(lien, geste)()
				self.assertEqual(dernier(), (quoi, "Serveur 2"))
			# Le titre reste le titre, pas le bouton du même élément qu'il contient.
			titre.report()
			self.assertEqual((dernier(), titre.fiche.champ["role"]), (("dit", "Titre"), Role.HEADING))
			self.assertEqual(dits, [])
			# Disparu : rien n'est activé, dit une fois.
			document._page = page(1, 3)
			autre.report()
			autre.moveTo()
			lien.activate()
			self.assertEqual((document.faits, dits), ([], ["Element no longer in the page"] * 2))

	def test_titres_ranges_par_niveau_dans_la_liste_des_elements(self):
		# Audit 1.4.2 : NVDA+F7 montrait les titres à plat, un titre ne contenant pas le suivant.
		texte = sys.modules["appModules._discordPhoenixTexte"]

		def titre(niveau, genre="heading"):
			element = texte.ElementRapide.__new__(texte.ElementRapide)
			element.itemType = genre
			element.fiche = types.SimpleNamespace(champ={"role": Role.HEADING, "level": niveau} if niveau else None)
			return element
		self.assertEqual([titre(a).isChild(titre(b)) for a, b in ((2, 1), (3, 1), (2, 2), (1, 2), (None, 1), (2, None))],
			[True, True, False, False, False, False])
		# Les autres éléments : règle de NVDA (contenu ou non).
		self.assertEqual(titre(2, "landmark").isChild(titre(1)), "règle de NVDA")

	def test_interrupteur_nomme_dans_la_liste_des_elements(self):
		# Audit 1.3.4 : NVDA+F7 disait « Sans étiquette ; interrupteur ; activé ; Rendre muet ».
		texte = sys.modules["appModules._discordPhoenixTexte"]
		element = texte.ElementRapide.__new__(texte.ElementRapide)
		element.itemType = "formField"
		element.fiche = types.SimpleNamespace(champ={"role": Role.SWITCH, "states": {State.ON}})
		element.textInfo = types.SimpleNamespace(text="Rendre muet ")
		# Comme NVDA pour un champ qui n'est pas un bouton : (nom ou « Sans étiquette », rôle, états, contenu).
		element._getLabelForProperties = lambda lire: "; ".join(
			[lire("name") or "Sans étiquette", "interrupteur", "activé", element.textInfo.text.strip()])
		self.assertEqual(element.label, "Rendre muet; interrupteur; activé")

	def test_rien_n_est_lu_sur_le_fil_du_clavier(self):
		# NVDA appelle getAlternativeScript sur le fil du crochet clavier : la relecture part dans la file des
		# événements (fil principal), une seule pour une touche tenue, et le script rendu est celui de NVDA.
		base = self.module.browseMode.BrowseModeDocumentTreeInterceptor
		base.getAlternativeScript = lambda self, gesture, script: script
		relectures = []
		self.document._relire = lambda *raison: relectures.append(1)
		self.document._salonChange = lambda: False
		self.document._lectureContinue = lambda: False
		self.document._discordRepond = lambda: True
		self.document._derniereLecture = 0
		self.document.passThrough = False
		file = self.module.queueHandler.EN_FILE = []
		try:
			self.assertEqual(self.document.getAlternativeScript(None, "script"), "script")
			self.assertEqual(self.document.getAlternativeScript(None, "script"), "script")
			self.assertEqual(relectures, [])
			self.assertEqual(len(file), 1)
			# Touche sans script (laissée à Discord) : rien en file.
			file[0]()
			self.document.getAlternativeScript(None, None)
			self.assertEqual(len(file), 1)
			self.assertEqual(relectures, [1])
		finally:
			self.module.queueHandler.EN_FILE = None

	def test_echap_en_mode_formulaire_manuel_hors_de_la_boite(self):
		ordre = []
		cible = types.SimpleNamespace(setFocus=lambda: ordre.append("focus"))
		geste = types.SimpleNamespace(send=lambda: ordre.append("échap"))
		self.document._page = object()
		self.document._selection = (0, 0)
		self.document._objetDeFiche = lambda fiche: cible
		self.document._decalagesDe = lambda obj: (5, 6)
		self.document.passThrough = True
		self.document.disableAutoPassThrough = True
		page = self.module.reperes
		anciens = page.ficheAFocaliserPourEchap, page.dansUneBoite
		page.ficheAFocaliserPourEchap = lambda p, position: "fiche"
		try:
			# Focus hors de la boîte (sur un serveur) : focus dans la boîte, puis Échap.
			page.dansUneBoite = lambda p, position: False
			self.document.script_echap(geste)
			self.assertEqual(ordre, ["focus", "échap"])
			# Focus déjà dans la boîte : Échap tel quel.
			ordre.clear()
			page.dansUneBoite = lambda p, position: True
			self.document.script_echap(geste)
			self.assertEqual(ordre, ["échap"])
		finally:
			page.ficheAFocaliserPourEchap, page.dansUneBoite = anciens
			self.document.disableAutoPassThrough = False

	def test_echap_ramene_au_mode_navigation_sauf_dans_un_menu(self):
		# Essai du 26/12 : en mode formulaire, NVDA ne lance un script de la page que s'il porte cette marque ; sans
		# elle, Échap partait toujours à Discord.
		self.assertTrue(self.document.script_echap.ignoreTreeInterceptorPassThrough)
		faits = []
		geste = types.SimpleNamespace(send=lambda: faits.append("échap"))
		self.document.script_disablePassThrough = lambda g: faits.append("navigation")
		self.document.passThrough = True
		menu = types.SimpleNamespace(role=Role.POPUPMENU, parent=None)
		option = types.SimpleNamespace(role=Role.MENUITEM, parent=menu)
		cas = [
			(menu, "échap"), (option, "échap"),
			(types.SimpleNamespace(role=Role.SLIDER, parent=option), "échap"),
			(types.SimpleNamespace(role=Role.RADIOBUTTON, parent=menu), "échap"),
			(self.serveur, "navigation"),
			(types.SimpleNamespace(role=Role.EDITABLETEXT, parent=None), "navigation"),
		]
		api = sys.modules["api"]
		ancien = api.getFocusObject
		try:
			for objet, attendu in cas:
				faits.clear()
				api.getFocusObject = lambda objet=objet: objet
				self.document.script_echap(geste)
				self.assertEqual(faits, [attendu], objet.role)
		finally:
			api.getFocusObject = ancien
			self.document.passThrough = False

	def test_focus_parasite_sur_un_serveur(self):
		serveur = Noeud(Role.TREEVIEWITEM, "Serveur", focalisable=True)
		membres = Noeud(Role.LIST, "Membres", enfants=[Noeud(Role.LISTITEM, "Personne", focalisable=True)])
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[
			Noeud(Role.TREEVIEW, "Serveurs", focalisable=True, enfants=[serveur]), membres]))
		self.assertTrue(reperes.dansLaListeDesServeurs(page, page.texte.rindex("Serveur")))
		dansLesMembres = page.texte.index("Personne")
		self.assertFalse(reperes.dansLaListeDesServeurs(page, dansLesMembres))
		self.document._page = page
		self.document.passThrough = False
		objet = types.SimpleNamespace(role=Role.TREEVIEWITEM)
		# Juste après une flèche lue par NVDA, curseur dans les membres : ignoré.
		self.document._selection = (dansLesMembres, dansLesMembres)
		self.document._derniereToucheDeNavigation = self.module.time.monotonic()
		self.assertTrue(self.document._focusParasite(objet))
		# Curseur dans la liste des serveurs (Entrée sur un serveur) : suivi.
		self.document._selection = (0, 0)
		self.assertFalse(self.document._focusParasite(objet))
		# Longtemps après la touche, ou touche laissée à Discord : suivi.
		self.document._selection = (dansLesMembres, dansLesMembres)
		self.document._derniereToucheDeNavigation = 0
		self.assertFalse(self.document._focusParasite(objet))
		# Autre chose qu'un serveur, ou mode formulaire : suivi.
		self.document._derniereToucheDeNavigation = self.module.time.monotonic()
		self.assertFalse(self.document._focusParasite(types.SimpleNamespace(role=Role.LISTITEM)))
		self.document.passThrough = True
		self.assertFalse(self.document._focusParasite(objet))
		self.document.passThrough = False

	def test_discord_fige_echap_et_fleches_n_attendent_pas(self):
		# Relecture du 27/12 : Échap cherchait l'élément dans Discord figé, et chaque flèche lui demandait ses états.
		document, dits, places = self.document, [], []
		document._page, document._selection, document.passThrough = object(), (0, 0), False
		document._objetDeFiche = lambda fiche: self.fail("lecture de Discord figé")
		document._discordRepond = lambda: False
		gestionnaire = types.SimpleNamespace(_set_selection=lambda document, info: places.append(info))
		with unittest.mock.patch.object(self.module.reperes, "ficheAFocaliserPourEchap", lambda page, position: "fiche"), \
				unittest.mock.patch.dict(sys.modules, ui=types.SimpleNamespace(message=dits.append),
					cursorManager=types.SimpleNamespace(CursorManager=gestionnaire)), \
				unittest.mock.patch.object(self.module.browseMode.BrowseModeDocumentTreeInterceptor, "_set_selection",
					lambda document, info, reason=None: self.fail("NVDA lit Discord figé"), create=True):
			document.script_echap(types.SimpleNamespace(send=lambda: self.fail("Échap envoyé")))
			document._set_selection("ligne 2")
		self.assertEqual((len(dits), places), (1, ["ligne 2"]))
		# Discord répond : ce que fait NVDA, raison comprise.
		document._discordRepond = lambda: True
		with unittest.mock.patch.object(self.module.browseMode.BrowseModeDocumentTreeInterceptor, "_set_selection",
				lambda document, info, reason=None: places.append((info, reason)), create=True):
			document._set_selection("ligne 3", reason="touche rapide")
		self.assertEqual(places[-1], ("ligne 3", "touche rapide"))

	def test_echap_met_le_focus_dans_la_boite_puis_part(self):
		ordre = []
		cible = types.SimpleNamespace(setFocus=lambda: ordre.append("focus"))
		geste = types.SimpleNamespace(send=lambda: ordre.append("échap"))
		self.document._page = object()
		self.document._selection = (0, 0)
		self.document._objetDeFiche = lambda fiche: cible
		ancien = self.module.reperes.ficheAFocaliserPourEchap
		self.module.reperes.ficheAFocaliserPourEchap = lambda page, position: "fiche"
		try:
			self.document.passThrough = False
			self.document.script_echap(geste)
			self.assertEqual(ordre, ["focus", "échap"])
			# Mode formulaire : ce que fait NVDA (retour au mode navigation).
			ordre.clear()
			self.document.script_disablePassThrough = lambda g: ordre.append("navigation")
			self.document.passThrough = True
			self.document.script_echap(geste)
			self.assertEqual(ordre, ["navigation"])
			# Aucune boîte : Échap part tel quel.
			ordre.clear()
			self.document.passThrough = False
			self.module.reperes.ficheAFocaliserPourEchap = lambda page, position: None
			self.document.script_echap(geste)
			self.assertEqual(ordre, ["échap"])
		finally:
			self.module.reperes.ficheAFocaliserPourEchap = ancien

	def test_entree_valide_sans_mode_formulaire(self):
		texte = types.SimpleNamespace(role=Role.STATICTEXT, parent=self.serveur)
		self.assertFalse(self.document.shouldPassThrough(texte))
		self.document._activateNVDAObject(texte)
		self.assertEqual((self.serveur.focus, self.envois), ([1], ["enter"]))
		# Le focus qui suit (le serveur, puis la zone d'édition du salon ouvert) ne met pas le mode formulaire.
		focus = sys.modules["controlTypes"].OutputReason.FOCUS
		self.assertFalse(self.document.shouldPassThrough(self.serveur, focus))

	def test_entree_jamais_dans_la_zone_d_ecriture(self):
		# Audit 1.3.4 : focus resté dans la zone d'écriture (brouillon) : Entrée n'est pas envoyée, après
		# quelques essais, et le joueur l'entend. Échap : une zone de recherche dans la boîte ne gêne pas.
		actions = sys.modules["appModules._discordPhoenixActions"]
		anciens = actions.autreZoneDEcritureFocalisee, actions.repond
		dits = []
		ancienMessage = sys.modules["ui"].message
		sys.modules["ui"].message = dits.append
		actions.repond = lambda fenetre: True
		try:
			actions.autreZoneDEcritureFocalisee = lambda cible: "zone"
			texte = types.SimpleNamespace(role=Role.STATICTEXT, parent=self.serveur)
			self.document._activateNVDAObject(texte)
			self.assertEqual(self.envois, [])
			self.assertEqual(dits, ["Focus still in a text field, key not sent"])
			envoyes = []
			self.document._elementDansUneBoite = lambda element: True
			self.document._envoyerQuandLeFocusEstPret(lambda: envoyes.append("échap"), None, 0, True)
			self.assertEqual(envoyes, ["échap"])
			# Bouton qui s'ouvre (journal du 16/12) : focus resté dans la zone, le clic de NVDA à la place, rien
			# d'envoyé dans la zone et rien à dire.
			del dits[:]
			self.document._elementDansUneBoite = lambda element: False
			secours = []
			self.document._envoyerQuandLeFocusEstPret(lambda: envoyes.append("entrée"), None,
				secours=lambda: secours.append("clic"))
			self.assertEqual((envoyes, secours, dits), (["échap"], ["clic"], []))
			# Focus arrivé : Entrée part.
			actions.autreZoneDEcritureFocalisee = lambda cible: None
			self.document._activateNVDAObject(texte)
			self.assertEqual(self.envois, ["enter"])
		finally:
			actions.autreZoneDEcritureFocalisee, actions.repond = anciens
			sys.modules["ui"].message = ancienMessage

	def test_entree_dans_discord_fige(self):
		# Audit 1.4.2 : NVDA cherchait l'élément et son rôle dans Discord figé.
		base = self.module.browseMode.BrowseModeDocumentTreeInterceptor
		faits, dits = [], []
		self.document._page, self.document._selection = pagePhoenix.Page(), (0, 0)
		repond = [False]
		self.document._discordRepond = lambda: repond[0]
		with unittest.mock.patch.object(base, "_focusLastFocusableObject", lambda *a, **k: faits.append("focus"), create=True), \
				unittest.mock.patch.object(base, "_activatePosition", lambda *a, **k: faits.append("action"), create=True), \
				unittest.mock.patch.object(sys.modules["ui"], "message", dits.append):
			self.document._focusLastFocusableObject(activatePosition=True)
			self.document._activatePosition()
			self.assertEqual((faits, dits), ([], ["Discord is not responding"] * 2))
			# Touche laissée à Discord : le focus n'est pas remis, sans rien dire.
			self.document._focusLastFocusableObject()
			self.assertEqual((faits, len(dits)), ([], 2))
			repond[0] = True
			self.document._focusLastFocusableObject(activatePosition=True)
			self.document._activatePosition()
			self.assertEqual((faits, len(dits)), (["focus", "action"], 2))

	def test_entree_jamais_dans_une_autre_application(self):
		# Audit 1.4.2 : Alt+Tab pendant l'attente, Entrée ou Échap partait dans l'autre application.
		actions = sys.modules["appModules._discordPhoenixActions"]
		texte, dits, clics = types.SimpleNamespace(role=Role.STATICTEXT, parent=self.serveur), [], []
		with unittest.mock.patch.object(actions, "auPremierPlan", lambda fenetre: False), \
				unittest.mock.patch.object(sys.modules["ui"], "message", dits.append):
			self.document._activateNVDAObject(texte)
			self.document._envoyerEntree(None, secours=lambda: clics.append(1))
		self.assertEqual((self.envois, dits, clics), ([], [], []))

	def test_entree_pas_envoyee_si_le_focus_est_illisible(self):
		actions = sys.modules["appModules._discordPhoenixActions"]
		dits, clics = [], []
		with unittest.mock.patch.object(actions, "autreZoneDEcritureFocalisee", lambda cible: actions.FOCUS_ILLISIBLE), \
				unittest.mock.patch.object(sys.modules["ui"], "message", dits.append):
			self.document._envoyerEntree(None, secours=lambda: clics.append(1))
			self.assertEqual((self.envois, dits, clics), ([], [], [1]))
			self.document._envoyerEntree(None)
		self.assertEqual((self.envois, dits), ([], ["Discord is not responding"]))
		# Une erreur de Discord au moment de le demander : illisible, pas « aucune zone ».
		uia = types.SimpleNamespace(handler=types.SimpleNamespace(clientObject=types.SimpleNamespace()))
		with unittest.mock.patch.dict(sys.modules, UIAHandler=uia):
			module = importlib.util.module_from_spec(actions.__spec__)
			actions.__spec__.loader.exec_module(module)
			self.assertEqual(module.autreZoneDEcritureFocalisee(None), module.FOCUS_ILLISIBLE)

	def test_haut_des_messages_fait_defiler_une_fois(self):
		defiles = []
		self.document._page = pagePhoenix.construirePage(_fenetre())
		self.document._objetDeFiche = lambda fiche: fiche.noeud.nom
		self.document._defiler = lambda liste, sens: defiles.append((liste, sens))
		article = [f for f in self.document._page.fiches if f.champ and f.champ.get("role") == Role.ARTICLE][0]
		self.document._curseurPose(article.debut)
		self.document._curseurPose(article.debut)
		self.assertEqual(defiles, [("Messages", 1)])
		self.assertEqual(self.document._messagesAuDefilement, 1)
		self.document._mesurerChargement(self.document._page)
		self.assertEqual(self.document._messagesAuDefilement, 1)

	def test_lecture_continue_ne_fait_pas_defiler(self):
		# Audit 1.4.2 : commencée en haut des messages, elle faisait charger les anciens et relire la page sous elle.
		defiles, enCours = [], [True]
		self.document._page = pagePhoenix.construirePage(_fenetre())
		self.document._objetDeFiche = lambda fiche: fiche.noeud.nom
		self.document._defiler = lambda liste, sens: defiles.append(sens)
		self.document._lectureContinue = lambda: enCours[0]
		article = [f for f in self.document._page.fiches if f.champ and f.champ.get("role") == Role.ARTICLE][0]
		self.document._curseurPose(article.debut)
		self.assertEqual(defiles, [])
		enCours[0] = False
		self.document._curseurPose(article.debut)
		self.assertEqual(defiles, [1])

	def test_haut_du_salon_sans_defilements_sans_fin(self):
		"""Journal du 16/12 : 13 défilements en 25 s sans rien charger, puis Discord a planté. La page est relue
		avant un nouveau défilement. Premier message visible : arrêt après 3 défilements sans changement (début
		du salon). Pas encore visible (en chemin vers le haut, joueur, 16/12) : on continue, jusqu'au garde-fou."""
		defilement = importlib.import_module("appModules._discordPhoenixDefilement")
		defiles, relectures = [], []
		self.document._page = pagePhoenix.construirePage(_fenetre())
		self.document._objetDeFiche = lambda fiche: fiche.noeud.nom
		self.document._defiler = lambda liste, sens: defiles.append(sens)
		self.document._relire = lambda raison="autre": relectures.append(raison) and False
		self.document._signatureListe = ("même liste",)
		self.document._derniereLectureComplete = 0
		self.document._dernierDefilement = 0
		article = [f for f in self.document._page.fiches if f.champ and f.champ.get("role") == Role.ARTICLE][0]

		def poser(fois):
			for _ in range(fois):
				self.document._dernierDefilement -= 10  # plus d'une seconde depuis le précédent
				self.document._curseurPose(article.debut)

		self.document._premierVisible = lambda: True
		poser(6)
		self.assertEqual(len(defiles), defilement.DEFILEMENTS_VAINS)
		self.assertTrue(relectures and set(relectures) == {"defilement"})
		# La liste change (anciens messages arrivés) : la molette repart.
		self.document._signatureListe = ("autre liste",)
		poser(1)
		self.assertEqual(len(defiles), defilement.DEFILEMENTS_VAINS + 1)
		# Premier message pas encore visible : la liste ne change pas en chemin, la molette continue.
		defiles.clear()
		self.document._signatureListe = ("encore une autre",)
		self.document._premierVisible = lambda: False
		poser(20)
		self.assertEqual(len(defiles), defilement.DEFILEMENTS_SANS_CHANGEMENT_MAX)
		# Salon aux longs messages (joueur, 16/12) : tant que le premier message se rapproche, la molette continue
		# au-delà du garde-fou ; elle s'arrête quand il ne bouge plus.
		defiles.clear()
		self.document._signatureListe = ("salon aux longs messages",)
		haut = [-10636]

		def rapprocher():
			haut[0] += 500
			return haut[0]

		self.document._hautDuPremier = rapprocher
		poser(30)
		self.assertEqual(len(defiles), 30)
		self.document._hautDuPremier = lambda: haut[0]
		poser(20)
		# Le premier défilement sans mouvement compte déjà (la liste n'a pas changé non plus). Premier message au
		# même pixel : la molette n'a rien fait, arrêt après DEFILEMENTS_IMMOBILES (journal du 16/12 : 12
		# défilements à -284 px avant le garde-fou).
		self.assertEqual(len(defiles), 30 + defilement.DEFILEMENTS_IMMOBILES - 1)
		# La liste change (messages chargés) : la molette repart.
		defiles.clear()
		self.document._signatureListe = ("chargée",)
		poser(1)
		self.assertEqual(len(defiles), 1)

	def test_remontee_lue_dans_discord(self):
		"""Après un redémarrage de NVDA, Discord resté remonté (joueur, 16/12 : plus de bouton ni de Ctrl+Fin) :
		remonté si le dernier message est tout entier sous la vue."""
		def rect(haut, bas):
			return types.SimpleNamespace(CurrentBoundingRectangle=types.SimpleNamespace(top=haut, bottom=bas))

		def liste(hautDuDernier):
			return Noeud(Role.LIST, "Messages", enfants=[Noeud(Role.LISTITEM, "", element=rect(hautDuDernier,
				hautDuDernier + 300))], element=rect(82, 990))

		self.assertTrue(self.document._remonteDansDiscord(liste(25000)))
		self.assertFalse(self.document._remonteDansDiscord(liste(700)))
		# Long dernier message qui commence au-dessus de la vue : en bas.
		self.assertFalse(self.document._remonteDansDiscord(liste(-500)))
		self.assertIsNone(self.document._remonteDansDiscord(None))
		self.assertIsNone(self.document._remonteDansDiscord(Noeud(Role.LIST, "Messages")))

	def test_monte_jusqu_en_haut_d_un_coup(self):
		"""Premier message à 13 600 px au-dessus de la vue (joueur, 16/12 : 7 appuis) : un seul défilement, en
		messages de 200 crans au plus (le nombre doit tenir sur 16 bits)."""
		defilement = importlib.import_module("appModules._discordPhoenixDefilement")
		self.assertEqual(defilement.cransJusquEnHaut(13600), 141)
		self.assertEqual(defilement.cransJusquEnHaut(500), defilement.CRANS_DEFILEMENT)
		self.assertEqual(defilement.cransJusquEnHaut(0), defilement.CRANS_DEFILEMENT)
		self.assertEqual(defilement.cransJusquEnHaut(10 ** 7), defilement.CRANS_MAX)
		postes = []
		ancien = defilement.posterMessages
		defilement.posterMessages = lambda fenetre, messages: postes.extend(messages) or len(messages)
		liste = types.SimpleNamespace(location=(375, 82, 1272, 908), windowHandle=1)
		try:
			self.document._hautDuPremier = lambda: 82 - 45000
			self.document._defiler(liste, 1)
			crans = [(wParam >> 16) // 120 for _, wParam, _ in postes]
			self.assertEqual(crans, [200, 200, 55])
			# Vers le bas, et sans place connue : défilement ordinaire.
			postes.clear()
			self.document._hautDuPremier = lambda: None
			self.document._defiler(liste, 1)
			self.assertEqual([(wParam >> 16) // 120 for _, wParam, _ in postes], [defilement.CRANS_DEFILEMENT])
			postes.clear()
			self.document._hautDuPremier = lambda: 82 - 45000
			self.document._defiler(liste, -1)
			self.assertEqual(len(postes), 1)
		finally:
			defilement.posterMessages = ancien

	def test_vers_le_bas_seulement_apres_etre_remonte(self):
		# Curseur sur le dernier de 5 messages : rien tant qu'on n'est pas remonté dans ce salon.
		defiles = []
		messages = [Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.GROUPING, "Auteur , message %d , 12:0%d" % (n, n),
			focalisable=True, enfants=[_texte("message %d" % n)])]) for n in range(1, 6)]
		self.document._page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.PANE,
			"Discord", enfants=[Noeud(Role.GROUPING, "Salon", enfants=[Noeud(Role.LIST, "Messages", enfants=messages)])])]))
		self.document._objetDeFiche = lambda fiche: fiche.noeud.nom
		self.document._defiler = lambda liste, sens: defiles.append(sens)
		apres = [f for f in self.document._page.fiches if f.champ and f.champ.get("role") == Role.ARTICLE][-1].debut
		self.document._remonte = False
		self.document._dernierDefilement = 0
		self.document._curseurPose(apres)
		self.assertEqual(defiles, [])
		self.document._remonte = True
		self.document._curseurPose(apres)
		self.assertEqual(defiles, [-1])

	def test_messages_recents_charges_apres_l_arrivee(self):
		# Phoenix charge la suite en 1,0 à 1,3 s : le curseur était sur un message qui n'était plus le dernier.
		def page(nombre):
			return pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Messages", enfants=[
				Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.GROUPING, "Auteur , message %d , 12:0%d" % (n, n), rid=(n,),
					focalisable=True, enfants=[_texte("message %d" % n)])]) for n in range(1, nombre + 1)])]))
		suites, chargee = [], page(2)
		self.document.isAlive = True
		self.document._discordRepond = lambda: True
		self.document._pasVersLesRecents = suites.append
		self.document._relire = lambda *a: setattr(self.document, "_page", chargee)
		self.document._joueurAilleurs = lambda: False
		self.document._remonte, self.document._derniereTouche = False, 5
		self.document._confirmerRecents((2,), 5)
		self.assertEqual(suites, [])
		chargee = page(3)
		self.document._confirmerRecents((2,), 4)
		self.assertEqual(suites, [])
		self.document._confirmerRecents((2,), 5)
		self.assertEqual(suites, [None])

	def test_ctrl_fin_dans_les_messages_toujours_le_dernier(self):
		appels = []
		messages = [Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.GROUPING, "Auteur , message %d , 12:0%d" % (n, n),
			focalisable=True, enfants=[_texte("message %d" % n)])]) for n in range(1, 4)]
		racine = Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.PANE, "Discord", enfants=[
			Noeud(Role.LIST, "Messages", enfants=messages), Noeud(Role.LIST, "Membres", enfants=[
				Noeud(Role.LISTITEM, "Personne", focalisable=True)])])])
		self.document._page = pagePhoenix.construirePage(racine)
		self.document.allerAuxRecents = lambda: appels.append("récents") or True
		self.document.script_bottomOfDocument = lambda gesture: appels.append("bas de page")
		self.document._allerEtLire = lambda decalage: appels.append(self.document._page.texte[decalage:].split("\n")[1])
		dansLesMessages = self.document._page.texte.index("message 2")
		self.document._remonte = False
		self.document._selection = (dansLesMessages, dansLesMessages)
		self.document.script_finDePage(None)
		self.document._remonte = True
		self.document.script_finDePage(None)
		ailleurs = self.document._page.texte.index("Personne")
		self.document._selection = (ailleurs, ailleurs)
		self.document.script_finDePage(None)
		# Déjà en bas : le dernier message, plus le bouton « Fermer » de la fin de la page (joueur, 26/12).
		self.assertEqual(appels, ["message 3", "récents", "bas de page"])

	def test_ctrl_fin_deux_fois_une_seule_chaine(self):
		# Audit 1.3.4 : deux Ctrl+Fin rapprochés lançaient deux chaînes de molette en parallèle.
		chaines = []
		racine = Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Messages", enfants=[
			Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.GROUPING, "Auteur , message , 12:00", focalisable=True,
				enfants=[_texte("message")])])])])
		self.document._page = pagePhoenix.construirePage(racine)
		self.document._versLesRecents = 0

		def pas(ridAvant):
			chaines.append(1)
			self.document._versLesRecents -= 1
			self.document._dernierDefilement = self.module.time.monotonic()
		self.document._pasVersLesRecents = pas
		self.assertTrue(self.document.allerAuxRecents())
		self.assertTrue(self.document.allerAuxRecents())
		self.assertEqual(chaines, [1])
		# Chaîne finie (arrivé en bas) : un nouveau Ctrl+Fin en relance une.
		self.document._versLesRecents = 0
		self.assertTrue(self.document.allerAuxRecents())
		self.assertEqual(chaines, [1, 1])

	def test_retour_aux_recents_interrompu_par_le_joueur(self):
		# Audit 1.4.2 : la molette continuait, puis le curseur était ramené au dernier message et lu.
		document = self.document
		document.isAlive = True
		document._page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Messages",
			enfants=[Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.GROUPING, "Auteur , message , 12:00", rid=(1,),
				focalisable=True, enfants=[_texte("message")])])])]))
		document._discordRepond = lambda: True
		document._relire = lambda *a: False
		document._dernierVisible = lambda: False
		document._objetDeFiche = lambda fiche: None
		focus, salon, suites, lus = [types.SimpleNamespace(windowHandle=1)], [False], [], []
		document._salonChange = lambda: salon[0]
		document._allerEtLire = lus.append
		defilement = sys.modules["appModules._discordPhoenixDefilement"]
		wx = types.SimpleNamespace(CallLater=lambda delai, fonction, *args: suites.append((fonction, args)))
		with unittest.mock.patch.object(defilement, "wx", wx), \
				unittest.mock.patch.object(defilement.api, "getFocusObject", lambda: focus[0]):
			def pas():
				fonction, args = suites.pop()
				fonction(*args)
				return len(suites)

			def lancer():
				suites.clear()
				focus[0], salon[0], document._derniereToucheVoulue = types.SimpleNamespace(windowHandle=1), False, 7
				document.allerAuxRecents()
				self.assertEqual((len(suites), pas()), (1, 1))

			def touche():
				document._derniereToucheVoulue = 8

			def autreFenetre():
				focus[0] = types.SimpleNamespace(windowHandle=2)

			def autreSalon():
				salon[0] = True

			def lectureContinue():
				lecture.append(1)

			lecture = []
			document._lectureContinue = lambda: bool(lecture)
			for geste in (touche, autreFenetre, autreSalon, lectureContinue):
				lecture.clear()
				lancer()
				geste()
				self.assertEqual((pas(), document._versLesRecents, lus), (0, 0, []), geste.__name__)
			# Ctrl+Fin pressé de nouveau en chemin : la chaîne reprend.
			lecture.clear()
			lancer()
			touche()
			document.allerAuxRecents()
			self.assertEqual(pas(), 1)

	def test_chaine_arretee_remise_a_zero(self):
		# Relecture du 16/12 : chaîne arrêtée sans arriver en bas (Discord figé, liste introuvable), le
		# compteur restait et Ctrl+Fin ne relançait rien. Discord figé : rien n'est lu.
		self.document._page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord"))
		self.document._termine = False
		self.document._relire = lambda *a: self.fail("lecture de Discord figé")
		self.document._discordRepond = lambda: False
		self.document._versLesRecents = 3
		self.document._pasVersLesRecents(None)
		self.assertEqual(self.document._versLesRecents, 0)
		self.document._discordRepond = lambda: True
		self.document._enBas = lambda rid: False
		self.document._versLesRecents = 3
		self.document._pasVersLesRecents(None)
		self.assertEqual(self.document._versLesRecents, 0)

	def test_entree_sur_le_bouton_des_messages_recents(self):
		appels = []
		racine = Noeud(Role.WINDOW, "Discord", enfants=[Noeud(Role.LIST, "Messages", enfants=[
			Noeud(Role.LISTITEM, "", enfants=[Noeud(Role.GROUPING, "Auteur , message , 12:00", focalisable=True,
				enfants=[_texte("message")])])])])
		reperes.ajouterBoutonRecents(racine, "Aller aux messages récents")
		self.document._page = pagePhoenix.construirePage(racine)
		self.document.allerAuxRecents = lambda: appels.append("récents") or True
		bouton = reperes.boutonRecents(self.document._page)
		self.document._selection = (bouton.debut, bouton.debut)
		self.document._activatePosition()
		self.assertEqual(appels, ["récents"])
		# Entrée passe d'abord par _focusLastFocusableObject : le bouton y est pris, sans chercher d'objet (audit).
		self.document._focusLastFocusableObject(activatePosition=True)
		self.assertEqual(appels, ["récents", "récents"])
		# Tab ne s'arrête pas dessus : NVDA ne peut pas lui donner le focus.
		focalisables = reperes.fichesDuType(self.document._page, "focusable", "next", None)
		self.assertNotIn(bouton, focalisables)
		self.assertTrue(focalisables)

	def test_ailleurs_rien_ne_change(self):
		bouton = types.SimpleNamespace(role=Role.BUTTON, parent=None)
		self.assertTrue(self.document.shouldPassThrough(bouton))
		self.document._activateNVDAObject(bouton)
		self.assertEqual(self.envois, [])
		self.assertIn(bouton, self.module.DocumentPhoenix.actives)


def _message(rid, texte):
	return Noeud(Role.LISTITEM, texte, rid=rid, enfants=[Noeud(Role.GROUPING, texte, focalisable=True)])


class Verification(unittest.TestCase):
	"""Outil verifier_phoenix.py : il voit une page mal lue, et ne garde aucun nom dans ses modèles."""

	def setUp(self):
		self.outil = importlib.import_module("verifier_phoenix")

	def _releve(self):
		"""Un relevé comme en écrit arbre_phoenix.py : un message, un bouton double avec son infobulle."""
		def element(type_, nom, *enfants, **autres):
			return dict({"type": type_, "nom": nom, "classe": "", "focalisable": type_ == 50000, "rid": [len(nom), type_],
				"enfants": list(enfants)}, **autres)
		message = element(50026, "Zoé , Salut Max 🦊 , 10:07", element(50020, "Zoé 10:07", element(50000, "Zoé"), element(50020, "10:07")),
			element(50026, "Salut Max 🦊", element(50020, "Salut Max 🦊")), focalisable=True)
		return element(50032, "Discord",
			element(50008, "Messages", element(50007, "", message)),
			element(50026, "Panneau", element(50000, "Détails"), element(50020, "7 ms", classe="mana-tooltip-text"),
				element(50000, "Détails État", element(50020, "État"), element(50020, "Détails"))),
			element(50004, "Écrire", focalisable=True, valeur="Brouillon pour Zoé", inconnu="Zoé"))

	def test_page_saine(self):
		self.assertEqual(self.outil.aRegarder(_fenetre(), pagePhoenix.construirePage(_fenetre())), [])

	def test_defauts_vus(self):
		def bouton(nom):
			return Noeud(Role.BUTTON, nom, focalisable=True)
		double = bouton("Détails État")
		double.enfants = [_texte("État"), Noeud(Role.GRAPHIC, "Signal")]
		page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[
			Noeud(Role.GROUPING, "Panneau", enfants=[bouton("Détails"), double, bouton("Réagir joie")]),
			Noeud(Role.PANE, "", enfants=[_texte(":joie:")]),
			# Deux boutons, dans un message puis dans la zone pour écrire : rien à signaler.
			Noeud(Role.GROUPING, "Message", enfants=[bouton("Plus")]), bouton("Plus d'options")]))
		racine = Noeud(Role.WINDOW, "Discord", enfants=[_texte("Appel entrant"), Noeud(Role.STATICTEXT, "", enfants=[
			_texte("Réagir"), _texte("mardi 10:07")])])
		self.assertEqual(self.outil.aRegarder(racine, page), [
			("bouton lu deux fois", "Détails État"), ("texte qui répète le bouton d'avant", ":joie:"),
			("texte de Discord absent de la page", "Appel entrant"), ("texte de Discord absent de la page", "mardi 10:07")])

	def test_messages_et_regions_perdus(self):
		def fenetre():
			message = Noeud(Role.GROUPING, "Auteur , bonjour à toute la compagnie , 10:07", focalisable=True, roleWeb="article", enfants=[
				Noeud(Role.STATICTEXT, "Auteur 10:07", niveau=3, rid=(3,), enfants=[_texte("Auteur"), _texte("10:07")]),
				Noeud(Role.GROUPING, "bonjour à toute la compagnie", roleWeb="paragraph", enfants=[_texte("bonjour à toute la compagnie")])])
			activite = Noeud(Role.GROUPING, "Joue à Jeu", enfants=[_texte("Jeu")])
			return Noeud(Role.WINDOW, "Discord", rid=(1,), enfants=[Noeud(Role.PANE, "Discord", enfants=[
				Noeud(Role.GROUPING, "Salon", roleWeb="main", rid=(2,), enfants=[
					Noeud(Role.LIST, "Messages", enfants=[Noeud(Role.LISTITEM, "", enfants=[message])]), activite])])])
		self.assertEqual(self.outil.aRegarder(fenetre(), pagePhoenix.construirePage(fenetre())), [])
		page = pagePhoenix.construirePage(fenetre())
		page.texte = page.texte.replace("toute la", "**** **").replace("Joue à", "**** *")
		for fiche in page.fiches:
			if (fiche.champ or {}).get("landmark"):
				fiche.champ = None
		self.assertEqual(self.outil.aRegarder(fenetre(), page), [
			("mots d'un message absents de la page", "toute la"), ("texte de Discord absent de la page", "Joue à Jeu"),
			("région de Discord absente de la page", "Salon")])

	def test_titres_perdus_ou_inventes(self):
		def fenetre():
			return Noeud(Role.WINDOW, "Fils", rid=(1,), enfants=[
				Noeud(Role.STATICTEXT, "Fils", rid=(2,)), Noeud(Role.STATICTEXT, "Salon", niveau=2, rid=(3,)),
				Noeud(Role.STATICTEXT, "Bannière", rid=(4,))])
		page = pagePhoenix.construirePage(fenetre())
		self.assertEqual(self.outil.aRegarder(fenetre(), page), [])
		for fiche in page.fiches:
			if fiche.noeud.rid == (3,):
				fiche.champ = None
			elif fiche.noeud.rid == (4,):
				fiche.champ = {"role": Role.HEADING, "level": 1}
		self.assertEqual(self.outil.aRegarder(fenetre(), page), [
			("titre de Discord absent de la page", "Salon"), ("titre que Discord ne marque pas", "Bannière")])

	def test_modele_sans_aucun_nom_et_de_meme_forme(self):
		import contextlib
		import io
		import json
		ancien, sortie = self.outil.MODELES, io.StringIO()
		with tempfile.TemporaryDirectory() as dossier, contextlib.redirect_stdout(sortie):
			self.outil.MODELES = dossier
			try:
				self.assertTrue(self.outil.garder("essai 1", self._releve()))
				ecrit = ""
				for nom in ("essai-1.json", "essai-1.txt"):
					with open(os.path.join(dossier, nom), encoding="utf-8") as f:
						ecrit += f.read()
				for mot in ("zoé", "max", "salut", "brouillon", "détails", "10:07", "🦊", "inconnu"):
					self.assertNotIn(mot, ecrit.lower())
				self.assertIn("mana-tooltip-text", ecrit)
				# Mêmes règles : rien n'a changé. Une règle retirée : le modèle le voit.
				self.assertEqual(self.outil.comparer(), 0)
				regle, pagePhoenix._fusionnerBoutonsDoubles = pagePhoenix._fusionnerBoutonsDoubles, lambda racine: None
				try:
					self.assertEqual(self.outil.comparer(), 1)
				finally:
					pagePhoenix._fusionnerBoutonsDoubles = regle
			finally:
				self.outil.MODELES = ancien
		self.assertIn("identique", sortie.getvalue())


class PlaceDuFocus(unittest.TestCase):
	"""Où est, dans la page, l'élément qui prend le focus. Essai du 26/12 : après Entrée sur un serveur, NVDA lisait en
	entier la page d'avant (8671 caractères), la seule chose qui entourait la zone pour écrire du nouveau salon."""

	def setUp(self):
		module, _envois = _documentPhoenix()
		self.document = module.DocumentPhoenix.__new__(module.DocumentPhoenix)
		self.fenetre = self.document.rootNVDAObject = self._objet((1,))
		self.volet = self._objet((2,), self.fenetre)
		self.document._page = self._page("salon-1", 30)
		self.relectures = []

	def _objet(self, rid, parent=None):
		return types.SimpleNamespace(UIAElement=types.SimpleNamespace(GetRuntimeId=lambda: rid), parent=parent)

	def _page(self, salon, zone):
		return pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", rid=(1,), enfants=[
			Noeud(Role.PANE, "Discord", focalisable=True, rid=(2,), enfants=[
				Noeud(Role.TREEVIEW, "Serveurs", rid=(3,), enfants=[
					Noeud(Role.TREEVIEWITEM, "Serveur", focalisable=True, rid=(4,))]),
				Noeud(Role.BUTTON, "Aide", focalisable=True, rid=(5,)),
				Noeud(Role.EDITABLETEXT, "Écrire dans %s" % salon, focalisable=True, rid=(zone,), valeur="brouillon"),
			])]))

	def _relireVers(self, page):
		def relire(raison="autre"):
			self.relectures.append(raison)
			self.document._page = page
		self.document._relire = relire

	def _texte(self, obj):
		debut, fin = self.document._decalagesDe(obj)
		return self.document._page.texte[debut:fin].strip()

	def test_element_de_la_page_sans_relecture(self):
		self._relireVers(None)
		self.assertEqual(self._texte(self._objet((4,), self.volet)), "Serveur")
		self.assertEqual(self.document._decalagesDe(self.fenetre), (0, len(self.document._page.texte)))
		self.assertEqual(self.relectures, [])

	def test_salon_ouvert_la_zone_pour_ecrire_du_nouveau_salon(self):
		self._relireVers(self._page("salon-2", 31))
		self.assertEqual(self._texte(self._objet((31,), self.volet)), "brouillon")
		self.assertEqual(len(self.relectures), 1)

	def test_element_absent_dans_un_bouton(self):
		# L'image d'un bouton, que la page n'écrit pas : la place du bouton.
		self._relireVers(self.document._page)
		self.assertEqual(self._texte(self._objet((50,), self._objet((5,), self.volet))), "Aide")

	def test_element_absent_dans_toute_la_fenetre(self):
		# NVDA dira l'objet seul (LookupError dans event_gainFocus), jamais la page entière.
		self._relireVers(self.document._page)
		with self.assertRaises(LookupError):
			self.document._decalagesDe(self._objet((60,), self._objet((61,), self.volet)))

	def test_volet_absent_sans_relecture(self):
		# 26/12 : 20 focus sur un volet en 5 minutes, toute la page relue à chaque fois, Discord semblait ramer.
		self._relireVers(self.document._page)
		for role in (Role.PANE, Role.REGION):
			volet = self._objet((70,), self.fenetre)
			volet.role = role
			with self.assertRaises(LookupError):
				self.document._decalagesDe(volet)
		self.assertEqual(self.relectures, [])

	def test_element_absent_une_seule_relecture(self):
		# NVDA demande plusieurs fois la place du même focus.
		self._relireVers(self.document._page)
		for _ in range(3):
			self.assertEqual(self._texte(self._objet((50,), self._objet((5,), self.volet))), "Aide")
		self.assertEqual(self.relectures, ["absent"])
		self.assertEqual(self._texte(self._objet((51,), self._objet((5,), self.volet))), "Aide")
		self.assertEqual(self.relectures, ["absent", "absent"])

	def test_focus_sur_le_volet_ou_une_liste(self):
		# Discord y met parfois le focus en fermant une fenêtre : son nom, pas tout ce qu'il contient.
		self._relireVers(None)
		with self.assertRaises(LookupError):
			self.document._decalagesDe(self.volet)
		self.assertEqual(self.relectures, [])
		# Une liste d'une ligne se lit.
		self.assertEqual(self._texte(self._objet((3,), self.volet)), "Serveur")


class TexteDeLaPage(unittest.TestCase):
	"""TextePhoenix : la page telle que NVDA la demande (audit 1.4.2 : presque pas essayé)."""

	def setUp(self):
		_documentPhoenix()
		self.module = sys.modules["appModules._discordPhoenixTexte"]
		serveurs = Noeud(Role.TREEVIEW, "Serveurs", enfants=[
			Noeud(Role.TREEVIEWITEM, "Serveur %d" % n, focalisable=True, rid=(1, n)) for n in (1, 2)])
		salon = Noeud(Role.GROUPING, "Salon", enfants=[_texte("bonjour"), Noeud(Role.BUTTON, "Aide", focalisable=True, rid=(2,))])
		self.page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[serveurs, salon]))
		self.poses = []
		document = types.SimpleNamespace(_page=self.page, _selection=(0, 0),
			_curseurPose=lambda place: self.poses.append(("défile", place)), _survoler=lambda place: self.poses.append(("survole", place)))
		self.texte = self.module.TextePhoenix.__new__(self.module.TextePhoenix)
		self.texte.obj = document

	def _champs(self, debut, fin):
		self.texte._startOffset, self.texte._endOffset = debut, fin
		# D'autres essais posent leur propre FieldCommand.
		with unittest.mock.patch.object(self.module.textInfos, "FieldCommand", lambda commande, champ: (commande, champ)):
			return self.texte.getTextWithFields()

	def test_texte_et_champs(self):
		champs = self._champs(0, len(self.page.texte))
		self.assertEqual("".join(c for c in champs if isinstance(c, str)), self.page.texte)
		ouverts = 0
		for champ in champs:
			if not isinstance(champ, str):
				ouverts += 1 if champ[0] == "controlStart" else -1
				self.assertGreaterEqual(ouverts, 0)
		self.assertEqual(ouverts, 0)
		self.assertEqual(self._champs(3, 3), [])
		self.assertEqual(self.texte._getStoryText(), self.page.texte)
		self.assertEqual(self.texte._getStoryLength(), len(self.page.texte))
		self.assertEqual(self.texte._getTextRange(0, 9), self.page.texte[:9])

	def test_lignes_et_elements(self):
		place = self.page.texte.index("Aide")
		self.assertEqual(self.texte._getLineOffsets(place), self.page.ligneDe(place))
		self.assertEqual(self.texte._getParagraphOffsets(place), self.page.ligneDe(place))
		self.assertEqual(self.texte._getUnitOffsets("controlField", place), (place, place + 4))
		self.assertFalse(self.texte.allowMoveToUnitOffsetPastEnd("line"))

	def test_curseur_pose(self):
		self.texte._setCaretOffset(4)
		self.assertEqual((self.texte._getCaretOffset(), self.texte._getSelectionOffsets()), (4, (4, 4)))
		self.texte._setSelectionOffsets(2, 7)
		self.assertEqual(self.texte._getSelectionOffsets(), (2, 7))
		self.assertEqual(self.poses, [("défile", 4), ("survole", 4), ("défile", 2), ("survole", 2)])


class FenetreFigee(unittest.TestCase):
	"""repond : une fenêtre figée n'est interrogée qu'une fois pour toute une touche."""

	@unittest.skipUnless(sys.platform == "win32", "fenêtres de Windows")
	def test_reponse_gardee_un_instant(self):
		_documentPhoenix()
		commun, envois, horloge, repond = sys.modules["appModules._discordCommun"], [], [100.0], [0]

		def envoyer(*args):
			envois.append(1)
			return repond[0]
		with unittest.mock.patch("ctypes.WinDLL", lambda nom: types.SimpleNamespace(SendMessageTimeoutW=envoyer)), \
				unittest.mock.patch.object(commun.time, "monotonic", lambda: horloge[0]):
			self.assertEqual([commun.repond(77) for _ in range(4)], [False] * 4)
			self.assertEqual(len(envois), 1)
			# Une autre fenêtre n'est pas concernée ; un instant après, la même est interrogée de nouveau.
			repond[0] = 1
			self.assertTrue(commun.repond(78))
			horloge[0] += commun.DUREE_FIGE + 0.01
			self.assertEqual([commun.repond(77) for _ in range(2)], [True] * 2)
			self.assertEqual(len(envois), 4)


class JournauxDeNVDA(unittest.TestCase):
	"""comparer_blocages.py : les journaux de NVDA n'ont que l'heure."""

	def test_journal_de_la_veille_ou_a_cheval_sur_minuit(self):
		import datetime
		comparer_blocages = importlib.import_module("comparer_blocages")
		lignes = lambda *heures: "".join(  # noqa: E731
			"INFO - source (%s.064) - MainThread (1):\ndiscordAppAccess : lecture lente, sonde, 500 ms\n" % h for h in heures)
		aujourdhui = datetime.date(2026, 12, 27)
		with tempfile.TemporaryDirectory() as dossier:
			chemins = [os.path.join(dossier, nom) for nom in ("nvda-old.log", "nvda.log")]
			for chemin, contenu, ecrit in (
				(chemins[0], lignes("21:00:00", "22:00:00"), datetime.datetime(2026, 12, 26, 22, 0)),
				(chemins[1], lignes("23:00:00", "00:10:00", "10:00:00"), datetime.datetime(2026, 12, 27, 10, 0)),
			):
				with open(chemin, "w", encoding="utf-8") as f:
					f.write(contenu)
				os.utime(chemin, (ecrit.timestamp(),) * 2)
			with unittest.mock.patch.object(comparer_blocages, "JOURNAUX_NVDA", chemins):
				tout = [e for chemin in chemins for e in comparer_blocages.evenementsDuJournal(chemin)]
				duJour = comparer_blocages.evenementsDeNVDA(aujourdhui)
		self.assertEqual([e[1].strftime("%d %H:%M") for e in tout], ["26 21:00", "26 22:00", "26 23:00", "27 00:10", "27 10:00"])
		self.assertEqual([e[1].strftime("%d %H:%M") for e in duJour], ["27 00:10", "27 10:00"])


class Ping(unittest.TestCase):
	"""NVDA+alt+p lit le ping dans l'infobulle du bouton, sans ouvrir la fenêtre des détails (joueur, 26/12)."""

	def setUp(self):
		self.module = importlib.import_module("appModules._discordPhoenixVoixEtServeurs")
		self.dits, self.ouvertures = [], []
		uia = types.SimpleNamespace(UIA_TextControlTypeId=50020, UIA_WindowControlTypeId=50032,
			handler=types.SimpleNamespace(clientObject=types.SimpleNamespace(
				RawViewWalker=self, ElementFromHandle=lambda fenetre: types.SimpleNamespace(CurrentName=""))))
		self.bouton = types.SimpleNamespace(CurrentName="Détails", GetCurrentPattern=self._ouvrir)
		for remplace in (
			unittest.mock.patch.dict(sys.modules, UIAHandler=uia),
			unittest.mock.patch.object(self.module, "boutonDesDetailsDeLaVoix", lambda marcheur, racine: self.bouton),
			unittest.mock.patch.object(self.module, "_fenetresUIA", lambda marcheur, racine: []),
			unittest.mock.patch.object(self.module.ui, "message", self.dits.append),
			unittest.mock.patch.object(self.module.core, "callLater", lambda *a: None, create=True),
		):
			remplace.start()
			self.addCleanup(remplace.stop)
		self._infobulle("13\xa0ms")

	def _infobulle(self, texte, classe="mana-tooltip-text", genre=50020):
		self.suivant = types.SimpleNamespace(CurrentControlType=genre, CurrentName=texte, CurrentClassName=classe)

	def GetNextSiblingElement(self, element):
		return self.suivant

	def _ouvrir(self, motif):
		self.ouvertures.append(1)
		raise OSError("ouverture demandée")

	def _lire(self, **reste):
		try:
			self.module.lirePing(1, **reste)
		except (OSError, AttributeError):
			self.ouvertures = [1]
		return self.dits, self.ouvertures

	def test_lu_sans_rien_ouvrir(self):
		self.assertEqual(self._lire(), (["13 ms"], []))

	DETAILS = ["Ping moyen : 14 ms", "Dernier ping : 13 ms", "Perte de paquets : 0.0%"]

	def test_lignes_de_la_fenetre_des_details(self):
		uia = sys.modules["UIAHandler"]
		uia.TreeScope_Descendants, uia.TreeScope_Children, uia.UIA_ControlTypePropertyId = 4, 2, 30003
		client = uia.handler.clientObject
		client.CreatePropertyCondition = lambda propriete, valeur: valeur
		client.CreateTrueCondition = lambda: True

		def element(nom, avecLien=False):
			return types.SimpleNamespace(CurrentName=nom, FindFirst=lambda portee, condition: avecLien)
		textes = [element("serveur-de-voix-1234"), element("Ping moyen : 14\xa0ms"), element("Chiffré de bout en bout"),
			element("Perte de paquets : 0.0%"), element("Au-dessus de 250 ms, lire ce conseil", avecLien=True), element(None)]
		fenetre = types.SimpleNamespace(FindAll=lambda portee, condition: types.SimpleNamespace(
			Length=len(textes), GetElement=textes.__getitem__))
		self.assertEqual(self.module.lignesDuPing(None, fenetre), ["Ping moyen : 14 ms", "Perte de paquets : 0.0%"])
		self.assertEqual(self.module.lignesDuPing(None, types.SimpleNamespace(FindAll=lambda *a: None)), [])

	def test_unite_du_ping(self):
		dit = self.module.ditLePing
		for lignes, ping, attendu in (
			(["Ping : 14 ms"], "13 ms", True), (["14 msgs"], "13 ms", False), (["Пинг: 14 мс"], "13 мс", True),
			(["14ミリ秒"], "13ミリ秒", True), (["14 h 30"], "13 ms", False), (["Perte : 0.0%"], None, True), ([], "13 ms", False),
		):
			self.assertEqual(dit(lignes, ping), attendu, (lignes, ping))

	def _deuxAppuis(self, fenetres, ouvre=True, erreur=False):
		"""Deux appuis avec ces fenêtres (numéro -> lignes) déjà ouvertes. Rend (fenêtres à la fin, dit, nombre d'Invoke)."""
		details, invocations = "détails", []

		def invoquer():
			invocations.append(1)
			if details in fenetres:
				del fenetres[details]
			elif ouvre:
				fenetres[details] = self.DETAILS
		motif = types.SimpleNamespace(QueryInterface=lambda interface: types.SimpleNamespace(Invoke=invoquer))
		self.bouton.GetCurrentPattern = lambda numero: motif

		def lignes(marcheur, fenetre):
			if erreur and fenetre.cle == details:
				raise OSError("illisible")
			return fenetres[fenetre.cle]
		suites = []
		uia = sys.modules["UIAHandler"]
		uia.UIA_InvokePatternId = uia.IUIAutomationInvokePattern = 0
		with unittest.mock.patch.object(self.module, "_fenetresUIA", lambda marcheur, racine: [
				types.SimpleNamespace(cle=cle, GetRuntimeId=lambda cle=cle: (cle,)) for cle in fenetres]), \
				unittest.mock.patch.object(self.module, "lignesDuPing", lignes), \
				unittest.mock.patch.object(self.module, "_enfantsUIA", lambda marcheur, element: []), \
				unittest.mock.patch.object(self.module, "repond", lambda fenetre: True), \
				unittest.mock.patch.object(self.module.core, "callLater", lambda delai, f, *args: suites.append((f, args))):
			self.module.lirePing(1, details=True)
			while suites:
				f, args = suites.pop(0)
				f(*args)
		return list(fenetres), self.dits, len(invocations)

	def test_details_ouverts_lus_refermes(self):
		self.assertEqual(self._deuxAppuis({}), ([], [", ".join(self.DETAILS)], 2))

	def test_details_avec_une_autre_fenetre_ouverte(self):
		# Audit 1.4.2 : les heures des messages épinglés étaient lues comme le ping.
		epingles = {"épinglés": ["Réunion à 14 h 30", "13 msgs, 50% de promo"]}
		self.assertEqual(self._deuxAppuis(epingles), (["épinglés"], [", ".join(self.DETAILS)], 2))

	def test_details_deja_ouverts_restent_ouverts(self):
		ouvertes = {"épinglés": ["Réunion à 14 h 30"], "détails": self.DETAILS}
		self.assertEqual(self._deuxAppuis(ouvertes), (["épinglés", "détails"], [", ".join(self.DETAILS)], 0))
		# Sans infobulle, donc sans connaître l'unité : la perte de paquets.
		self.dits.clear()
		self._infobulle("")
		self.assertEqual(self._deuxAppuis(ouvertes), (["épinglés", "détails"], [", ".join(self.DETAILS)], 0))

	def test_details_qui_ne_s_ouvrent_pas_ou_illisibles(self):
		epingles = {"épinglés": ["Réunion à 14 h 30"]}
		self.assertEqual(self._deuxAppuis(epingles, ouvre=False), (["épinglés"], ["Ping unavailable"], 1))
		self.dits.clear()
		self.assertEqual(self._deuxAppuis(epingles, erreur=True), (["épinglés"], ["Ping unavailable"], 2))

	def test_deux_appuis_ouvrent_les_details(self):
		self.assertEqual(self._lire(details=True), ([], [1]))

	def test_sans_infobulle_la_fenetre_comme_avant(self):
		for texte, classe, genre in (("Connexion", "mana-tooltip-text", 50020), ("13 ms", "", 50020), ("13 ms", "", 50000)):
			self.dits.clear()
			self.ouvertures.clear()
			self._infobulle(texte, classe, genre)
			self.assertEqual(self._lire(), ([], [1]))


class CurseurApresRelecture(unittest.TestCase):
	"""Le curseur garde sa place quand Discord change la page : message modifié ou supprimé, anciens messages chargés,
	barre d'actions disparue, salon changé, arbre refait (26/12). La durée de l'appel, au-dessus, s'allonge à chaque
	fois : un décalage brut tomberait à côté."""

	def setUp(self):
		_documentPhoenix()
		self.document = importlib.import_module("appModules._discordPhoenixSurveillance").Surveillance()

	def _page(self, numeros, duree="3 minutes", textes=None, versions=None, barre=None, arbre=0):
		"""numeros : les messages ; textes, versions : autre texte, autre élément de texte d'un message ; barre : le
		message qui a la barre d'actions ; arbre : change tous les identifiants."""
		def message(n):
			texte = (textes or {}).get(n, "bonjour %d" % n)
			enfants = [
				Noeud(Role.STATICTEXT, "Auteur 10:%02d" % n, rid=(arbre, 7, n), enfants=[
					Noeud(Role.BUTTON, "Auteur", focalisable=True, rid=(arbre, 8, n)),
					Noeud(Role.STATICTEXT, "10:%02d" % n, rid=(arbre, 9, n))]),
				Noeud(Role.GROUPING, texte, rid=(arbre, 10, n), enfants=[
					Noeud(Role.STATICTEXT, texte, rid=(arbre, 11, n, (versions or {}).get(n, 0)))]),
			]
			if n == barre:
				enfants.append(Noeud(Role.GROUPING, "Actions", rid=(arbre, 12, n), enfants=[
					Noeud(Role.BUTTON, nom, focalisable=True, rid=(arbre, 13, n, nom)) for nom in ("Répondre", "Plus")]))
			return Noeud(Role.LISTITEM, "", rid=(arbre, 5, n), enfants=[
				Noeud(Role.GROUPING, "Auteur , %s , 10:%02d" % (texte, n), focalisable=True, rid=(arbre, 6, n), enfants=enfants)])
		return pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", rid=(arbre, 1), enfants=[
			Noeud(Role.STATICTEXT, duree, rid=(arbre, 3)),
			Noeud(Role.LIST, "Messages", rid=(arbre, 2), enfants=[message(n) for n in numeros])]))

	def _apres(self, avant, sous, apres):
		"""Curseur au 3e caractère du texte « sous », puis relecture : (ligne du curseur, place dans la ligne)."""
		self.document._page = avant
		ancien = avant.texte.index(sous) + 2
		nouveau = self.document._retrouver(apres, self.document._ancre(ancien), ancien)
		debut, fin = apres.ligneDe(nouveau)
		return apres.texte[debut:fin].strip(), nouveau - debut

	def _comptes(self):
		lectures = getattr(self.document, "_lectures", None)
		return {quoi: nombre for quoi, (nombre, _duree) in lectures.compteurs.items()} if lectures is not None else {}

	LONGUE = "3 heures, 50 minutes, 23 secondes"

	def test_message_modifie(self):
		apres = self._page([1, 2, 3], self.LONGUE, textes={2: "bonjour 2 et plus"})
		self.assertEqual(self._apres(self._page([1, 2, 3]), "bonjour 2", apres), ("bonjour 2 et plus", 2))
		self.assertEqual(self._comptes(), {})

	def test_message_modifie_avec_un_autre_element_de_texte(self):
		apres = self._page([1, 2, 3], self.LONGUE, textes={2: "bonsoir 2"}, versions={2: 1})
		self.assertEqual(self._apres(self._page([1, 2, 3]), "bonjour 2", apres), ("bonsoir 2", 0))
		self.assertEqual(self._comptes(), {"parent": 1})

	def test_message_supprime(self):
		# Le message suivant prend sa place, ou le précédent si c'était le dernier.
		self.assertEqual(self._apres(self._page([1, 2, 3]), "bonjour 2", self._page([1, 3], self.LONGUE)), ("bonjour 3", 0))
		self.assertEqual(self._apres(self._page([1, 2, 3]), "bonjour 3", self._page([1, 2], self.LONGUE)), ("bonjour 2", 0))
		self.assertEqual(self._comptes(), {"parent": 2})

	def test_anciens_messages_charges_au_dessus(self):
		apres = self._page([0, 1, 2, 3], self.LONGUE)
		self.assertEqual(self._apres(self._page([2, 3]), "bonjour 2", apres), ("bonjour 2", 2))
		self.assertEqual(self._comptes(), {})

	def test_barre_d_actions_disparue(self):
		# La souris n'est plus sur le message : le curseur reste dans ce message.
		avant = self._page([1, 2, 3], barre=2)
		self.assertEqual(self._apres(avant, "Répondre", self._page([1, 2, 3], self.LONGUE)), ("bonjour 2", 0))
		self.assertEqual(self._comptes(), {"parent": 1})

	def test_salon_change(self):
		ligne, place = self._apres(self._page([1, 2, 3]), "bonjour 2", self._page([11, 12, 13], self.LONGUE))
		self.assertEqual((ligne, place), ("bonjour 12", 0))
		self.assertEqual(self._comptes(), {"parent": 1})

	def test_arbre_entierement_refait(self):
		# Plus aucun identifiant connu : l'ancien décalage, sans sortir de la page.
		avant = self._page([1, 2, 3])
		self.assertEqual(self._apres(avant, "bonjour 2", self._page([1, 2, 3], arbre=1)), ("bonjour 2", 2))
		self._apres(avant, "bonjour 3", self._page([1], arbre=1))
		self.assertEqual(self._comptes(), {"perdu": 2})

	def test_fin_de_selection_non_comptee(self):
		avant, apres = self._page([1, 2, 3]), self._page([1, 3], self.LONGUE)
		self.document._page = avant
		fin = avant.texte.index("bonjour 2") + len("bonjour 2")
		nouvelle = self.document._retrouver(apres, self.document._ancre(fin), fin, fin=True)
		self.assertLessEqual(nouvelle, len(apres.texte))
		self.assertEqual(self._comptes(), {})

	def test_compte_ecrit_au_journal_seulement_s_il_y_en_a(self):
		lecture = importlib.import_module("appModules._discordPhoenixLecture")
		for quoi, fin in ((None, None), ("parent", " ; curseur replacé dans son parent 1"), ("perdu", " ; curseur perdu 1")):
			bilan = lecture.Bilan()
			bilan.compter("complete", 0.030, "nom")
			if quoi:
				bilan.compter(quoi, 0)
			bilan.debut -= lecture.BILAN_TOUTES_LES
			ligne = bilan.ligne()
			if quoi:
				self.assertTrue(ligne.endswith(fin), ligne)
			else:
				self.assertNotIn("curseur", ligne)


class FenetreSimulee:
	"""Une fenêtre de Phoenix qui change, lue comme par UIA : les lectures sont comptées."""

	def __init__(self):
		self.serveurs = [[n, "Serveur %d" % n] for n in range(6)]
		self.membres = [[n, "Personne %d" % n] for n in range(5)]
		# numéro, texte, réaction (pas dans le nom du message)
		self.messages = [[n, "bonjour %d" % n, None] for n in range(20)]
		self.avis = self.menu = False
		# Qui écrit : morceaux de la zone d'état ; None : page sans conversation.
		self.etat = []
		self.brouillon, self.salon = "", "salon-1"
		self.volets = True
		self.lectures = []

	def _element(self, noeud):
		"""Un élément UIA : le même identifiant retrouve le noeud du moment."""
		return types.SimpleNamespace(rid=noeud.rid, CurrentBoundingRectangle=types.SimpleNamespace(top=0, bottom=0))

	def arbre(self):
		def n(role, nom, rid, enfants=(), **reste):
			noeud = Noeud(role, nom, rid=rid, enfants=list(enfants), **reste)
			noeud.element = self._element(noeud)
			return noeud

		def message(numero, texte, reaction):
			corps = [n(Role.STATICTEXT, "Auteur", (31, numero)), n(Role.GROUPING, texte, (32, numero), [
				n(Role.STATICTEXT, texte, (33, numero, texte))], roleWeb="paragraph")]
			if reaction:
				corps.append(n(Role.BUTTON, reaction, (34, numero), focalisable=True))
			nom = "Auteur , %s , 10:%02d" % (texte, numero % 60)
			return n(Role.LISTITEM, nom, (3, numero), [
				n(Role.GROUPING, nom, (30, numero), corps, focalisable=True, roleWeb="article")])

		liste = n(Role.LIST, "Messages dans " + self.salon, (20,), [message(*m) for m in self.messages])
		bas = [n(Role.STATUSBAR, "Avis", (23,), [n(Role.STATICTEXT, "Suis ce salon", (24,))])] if self.avis else []
		zones = [
			n(Role.GROUPING, "Serveurs", (10,), [n(Role.TREEVIEW, "Serveurs", (11,), [
				n(Role.TREEVIEWITEM, nom, (12, rang), focalisable=True) for rang, nom in self.serveurs])], roleWeb="navigation"),
			n(Role.GROUPING, self.salon, (13,), [
				n(Role.BUTTON, "Fils", (14,), focalisable=True),
				n(Role.DOCUMENT, "", (15,), [n(Role.GROUPING, "", (16,), [liste])]),
				n(Role.EDITABLETEXT, "Écrire", (17,), focalisable=True, valeur=self.brouillon)] + bas, roleWeb="main"),
		]
		if self.volets:
			zones.append(n(Role.GROUPING, "Membres", (18,), [n(Role.LIST, "Membres", (19,), [
				n(Role.LISTITEM, nom, (21, rang), focalisable=True) for rang, nom in self.membres])], roleWeb="complementary"))
		if self.etat is not None:
			zones.append(n(Role.STATUSBAR, "", (25,), [
				n(Role.STATICTEXT, texte, (26, rang)) for rang, texte in enumerate(self.etat)]))
		enfants = [n(Role.PANE, "", (2,), zones)]
		if self.menu:
			enfants.append(n(Role.WINDOW, "Menu", (40,), [n(Role.MENUITEM, "Répondre", (41,), focalisable=True)]))
		return n(Role.WINDOW, "Discord", (1,), enfants)

	def _trouver(self, element):
		"""L'élément tel qu'il est maintenant ; l'arbre n'est refait que si la fenêtre a changé (essai plus court)."""
		etat = repr((self.serveurs, self.membres, self.messages, self.avis, self.menu, self.volets,
			self.brouillon, self.salon, self.etat))
		if etat != getattr(self, "_etat", None):
			self._etat, self._parRid, pile = etat, {}, [self.arbre()]
			while pile:
				noeud = pile.pop()
				self._parRid[noeud.rid] = noeud
				pile.extend(noeud.enfants)
		if element.rid not in self._parRid:
			raise OSError("élément disparu")
		return self._parRid[element.rid]

	def lire(self, element):
		self.lectures.append(element.rid)
		# Une copie, comme UIA en rend un nouveau à chaque lecture.
		return sys.modules["appModules._discordPhoenixZones"].copie(self._trouver(element))

	def enfantsDe(self, element):
		return [(enfant.rid, enfant.brut, enfant.element) for enfant in self._trouver(element).enfants]


class RelectureParZone(unittest.TestCase):
	"""Seule la zone qui change est relue, et la page est celle d'une lecture complète (idée du joueur, 26/12)."""

	def setUp(self):
		_documentPhoenix()
		self.zones = importlib.import_module("appModules._discordPhoenixZones")
		self.surveillance = importlib.import_module("appModules._discordPhoenixSurveillance")
		self.fenetre = fenetre = FenetreSimulee()
		self.surveillance.braille.handler = types.SimpleNamespace(handleUpdate=lambda document: None)
		document = self.document = self.surveillance.Surveillance()
		document._page, document._selection, document._requete = pagePhoenix.Page(), (0, 0), "tout"
		document._mesurerChargement = lambda page: None
		document._discordRepond = lambda: True
		document._titreDeFenetre = lambda: "salon-1"
		document._lireElement = fenetre.lire
		document._enfantsDe = fenetre.enfantsDe
		self.completes = []

		def relire(raison="autre"):
			self.completes.append(raison)
			document._zones, document._toutSale, document._nomChange = self.zones.Zones(fenetre.arbre()), False, False
			document._derniereLectureComplete = time.monotonic()
			return document._refairePage()

		document._relire = relire
		document._sondeVoitUnChangement = self._sonde
		relire("première")

	def _sonde(self):
		"""Ce que la vraie sonde voit : les bouts de la fenêtre et de la liste, les zones du volet."""
		document, arbre = self.document, self.fenetre.arbre()
		if reperes.signature(arbre) != document._signatureRacine or [
				zone.rid for zone in arbre.enfants[0].enfants] != document._zones.ridsDuVolet():
			document._toutSale = True
			return True
		if document._liste is None or (
				reperes.signature(reperes.noeudListeDesMessages(arbre)) == document._signatureListe):
			return False
		document._zones.zoneDesMessages().marques.add(self.zones.LISTE)
		return True

	def _nomChange(self, *rid):
		element = types.SimpleNamespace(GetRuntimeId=lambda: rid, cachedClassName="")
		self.document.changementSignale(types.SimpleNamespace(UIAElement=element, role=Role.BUTTON))

	def _curseurSur(self, *rid):
		debut = self.document._page.parRid[rid].debut
		self.document._selection = (debut, debut)

	def _comme_une_lecture_complete(self):
		attendue = pagePhoenix.construirePage(self.fenetre.arbre())
		self.assertEqual(self.document._page.texte, attendue.texte)
		self.assertEqual([(f.debut, f.fin, f.champ) for f in self.document._page.fiches],
			[(f.debut, f.fin, f.champ) for f in attendue.fiches])

	def test_message_recu_un_seul_lu(self):
		self.fenetre.messages.append([20, "nouveau", None])
		self.assertTrue(self.document._relireSiBesoin())
		self.assertEqual((self.fenetre.lectures, self.completes), ([(3, 20)], ["première"]))
		self._comme_une_lecture_complete()

	def test_reaction_signalee_ou_sous_le_curseur(self):
		self.fenetre.messages[4][2] = "1 réaction"
		self._curseurSur(3, 9)
		self._nomChange(33, 4, "bonjour 4")
		self.document._relireSiBesoin()
		self.assertEqual(sorted(self.fenetre.lectures), [(3, 4), (3, 9)])
		self._comme_une_lecture_complete()
		# Aucun signal : le message du curseur est relu quand même.
		self.fenetre.messages[9][2] = "2 réactions"
		self.assertTrue(self.document._relireSiBesoin())
		self._comme_une_lecture_complete()
		self.assertEqual(self.completes, ["première"])

	def test_ailleurs_seulement_marque_puis_relu_avant_la_touche(self):
		self._curseurSur(3, 9)
		self.fenetre.membres[2][1] = "Personne absente"
		self._nomChange(21, 2)
		self.assertFalse(getattr(self.document, "_nomChange", False))
		self.assertEqual(self.fenetre.lectures, [])
		self.assertTrue(self.document._relireSiBesoin(self.surveillance.AGE_MAX_COMPLET_AVANT_TOUCHE))
		self.assertIn((18,), self.fenetre.lectures)
		self.assertNotIn((10,), self.fenetre.lectures)
		self._comme_une_lecture_complete()

	def test_titre_de_la_fenetre_et_infobulle_ne_font_rien_relire(self):
		self._nomChange(1)
		element = types.SimpleNamespace(GetRuntimeId=lambda: (99,), cachedClassName="mana-tooltip-text")
		self.document.changementSignale(types.SimpleNamespace(UIAElement=element, role=Role.STATICTEXT))
		self.assertFalse(getattr(self.document, "_nomChange", False))
		self.assertFalse(any(zone.marques for zone in self.document._zones.zones))

	def test_menu_ouvert_ou_volet_cache_tout_relu(self):
		self.fenetre.menu = True
		self.assertTrue(self.document._relireSiBesoin())
		self.fenetre.volets = False
		self.assertTrue(self.document._relireSiBesoin())
		self.assertEqual(self.completes, ["première", "sonde", "sonde"])
		self._comme_une_lecture_complete()

	def test_element_disparu_pendant_la_lecture_tout_relu(self):
		self.document._lireElement = lambda element: (_ for _ in ()).throw(OSError("disparu"))
		self._curseurSur(12, 3)
		self.fenetre.serveurs[3][1] = "Serveur 3, non lus"
		self._nomChange(12, 3)
		self.assertTrue(self.document._relireSiBesoin())
		self.assertEqual(self.completes, ["première", "zone"])
		self.assertFalse(self.document._zonesEnCours)
		self._comme_une_lecture_complete()

	def test_zone_perdue_et_discord_fige_relu_plus_tard(self):
		# Audit 1.4.2 : la lecture complète de secours ne se faisait pas, et rien ne disait qu'elle restait à faire.
		relire, self.document._relire = self.document._relire, lambda raison="autre": self.completes.append("figé") and False
		self.document._lireElement = lambda element: (_ for _ in ()).throw(OSError("disparu"))
		self._curseurSur(12, 3)
		self.fenetre.serveurs[3][1] = "Serveur 3, non lus"
		self._nomChange(12, 3)
		self.assertFalse(self.document._relireSiBesoin())
		self.document._relire = relire
		self.assertTrue(self.document._relireSiBesoin())
		self.assertEqual(self.completes, ["première", "figé", "nom"])
		self._comme_une_lecture_complete()

	def test_vieilles_zones_relues_au_calme(self):
		self.fenetre.membres.append([7, "Personne arrivée"])
		self.assertFalse(self.document._relireSiBesoin())
		for zone in self.document._zones.zones:
			zone.lueA -= self.surveillance.AGE_ZONE + 1
		self.assertTrue(self.document._relireSiBesoin())
		self.assertEqual(self.completes, ["première"])
		self._comme_une_lecture_complete()

	def test_vieille_zone_des_messages_relue_curseur_dedans(self):
		# Audit 1.4.2 : le message du curseur, marqué à chaque passage, empêchait la relecture des autres.
		self._curseurSur(3, 9)
		self.fenetre.messages[4][2] = "1 réaction"
		self.document._relireSiBesoin()
		self.assertNotIn("1 réaction", self.document._page.texte)
		for zone in self.document._zones.zones:
			zone.lueA -= self.surveillance.AGE_ZONE + 1
		self.fenetre.messages[4][1] = "modifié sans signal"
		self.assertTrue(self.document._relireSiBesoin())
		self.assertEqual(self.completes, ["première"])
		self._comme_une_lecture_complete()

	def test_deux_minutes_de_calme_une_lecture_complete(self):
		# Curseur sur un message, un réveil toutes les 500 ms : le filet de la minute, jamais « retour ».
		horloge = [time.monotonic()]
		self._curseurSur(3, 9)
		with unittest.mock.patch.object(self.surveillance.time, "monotonic", lambda: horloge[0]):
			for _ in range(240):
				horloge[0] += 0.5
				self.document._relireSiBesoin()
		self.assertEqual(set(self.completes), {"première", "filet"})
		self.assertLessEqual(len(self.completes), 3)

	def test_rafale_de_signaux_lue_une_fois(self):
		# Avis de ChatGPT sur la 1.4.2 : cent messages renommés d'un coup. La liste entière coûte alors moins cher.
		self._curseurSur(3, 9)
		for message in self.fenetre.messages:
			message[2] = "1 réaction"
			for _ in range(5):
				self._nomChange(30, message[0])
		self.document._relireSiBesoin()
		self.assertEqual(self.fenetre.lectures, [(20,)])
		self.assertEqual(self.completes, ["première"])
		self._comme_une_lecture_complete()

	def test_brouillon_relu_apres_l_envoi(self):
		# Audit 1.4.2 : après l'envoi, la page gardait l'ancien brouillon 10 à 25 s.
		document = self.document
		self._curseurSur(12, 3)
		document.passThrough = True
		for lettre in "bonjour à tous":
			self.fenetre.brouillon += lettre
			document.champChange()
			document._relireSiBesoin()
		# En écrivant : rien n'est lu pour le champ (latence), quel que soit le nombre de lettres.
		self.assertNotIn((17,), self.fenetre.lectures)
		self.assertNotIn("bonjour à tous", document._page.texte)
		document.passThrough = False
		document._relireSiBesoin(self.surveillance.AGE_MAX_COMPLET_AVANT_TOUCHE)
		self.assertIn("bonjour à tous", document._page.texte)
		self._comme_une_lecture_complete()
		self.fenetre.brouillon = ""
		document.champChange()
		document._relireSiBesoin()
		self.assertNotIn("bonjour à tous", document._page.texte)
		self._comme_une_lecture_complete()
		self.assertEqual(self.completes, ["première"])
		# Rien de neuf : le champ n'est pas relu à chaque réveil.
		self.fenetre.lectures.clear()
		document._relireSiBesoin()
		self.assertEqual(self.fenetre.lectures, [])

	def test_salon_renomme(self):
		# Audit 1.4.2 : la région et la liste des messages gardaient l'ancien nom jusqu'à la lecture complète.
		self.fenetre.salon = "salon-2"
		self._nomChange(14)
		self._curseurSur(14)
		self.document._relireSiBesoin()
		noms = [noeud.nom for noeud in self.document._zones.zoneDesMessages().chemin]
		self.assertEqual((noms[0], noms[-1]), ("salon-2", "Messages dans salon-2"))
		self.assertEqual(self.completes, ["première"])
		self._comme_une_lecture_complete()

	def test_conversation_vide_puis_premiers_messages(self):
		# Audit 1.4.2 : salon lu avant l'arrivée de ses messages, chacun était vu avec 10 s de retard.
		self.fenetre.messages.clear()
		self.document._relire("vide")
		self.assertIsNone(self.document._zones.liste)
		horloge = [time.monotonic()]
		self.document._salonOuvertA = horloge[0]
		with unittest.mock.patch.object(self.surveillance.time, "monotonic", lambda: horloge[0]):
			def attendre(secondes):
				for _ in range(int(secondes * 2)):
					horloge[0] += 0.5
					self.document._relireSiBesoin()
			self.fenetre.messages.append([1, "premier", None])
			attendre(2.5)
			self._comme_une_lecture_complete()
			self.assertIsNotNone(self.document._zones.liste)
			# Ensuite, la sonde suit la liste : le message suivant est lu tout de suite, et lui seul.
			self.fenetre.lectures.clear()
			self.fenetre.messages.append([2, "deuxième", None])
			attendre(0.5)
			self._comme_une_lecture_complete()
			self.assertEqual(self.fenetre.lectures, [(3, 2)])
		self.assertEqual(self.completes, ["première", "vide"])

	def test_reaction_non_signalee_vue_avant_la_lecture_complete(self):
		# Relecture du 27/12 : loin du curseur et sans signal, elle n'était vue qu'au bout d'une minute.
		self._curseurSur(3, 9)
		horloge = [time.monotonic()]
		with unittest.mock.patch.object(self.surveillance.time, "monotonic", lambda: horloge[0]):
			def attendre(secondes):
				for _ in range(int(secondes * 2)):
					horloge[0] += 0.5
					self.document._relireSiBesoin()
			attendre(5)
			self.fenetre.messages[4][2] = "1 réaction"
			attendre(32)
			self._comme_une_lecture_complete()
			self.assertIn("1 réaction", self.document._page.texte)
			# La liste entière lue une fois en 37 s, et pas avant une touche.
			self.assertEqual((self.fenetre.lectures.count((20,)), self.completes), (1, ["première"]))
			self.document._derniereLectureComplete = horloge[0]
			for zone in self.document._zones.zones:
				zone.lueA, zone.listeLueA = horloge[0] - self.surveillance.AGE_ZONE - 1, horloge[0] - 60
			self.document._relireSiBesoin(self.surveillance.AGE_MAX_COMPLET_AVANT_TOUCHE)
			self.assertEqual((self.fenetre.lectures.count((20,)), self.completes), (1, ["première"]))

	def test_sans_messages_pas_relu_sans_fin(self):
		# Relecture du 27/12 : une page sans liste de messages (Paramètres, Amis) était relue toutes les 2 s, sans fin.
		self.fenetre.messages.clear()
		self.document._relire("vide")
		debut = time.monotonic()
		horloge = [debut]
		with unittest.mock.patch.object(self.surveillance.time, "monotonic", lambda: horloge[0]):
			def lectures(secondes):
				self.fenetre.lectures.clear()
				for _ in range(int(secondes * 2)):
					horloge[0] += 0.5
					self.document._relireSiBesoin()
				return self.fenetre.lectures.count((13,))
			# Page ouverte depuis longtemps : comme les autres zones.
			self.document._salonOuvertA = debut - 60
			self.assertLessEqual(lectures(20), 2)
			# Salon tout juste ouvert : relu souvent, un moment seulement, et la conversation seule.
			self.document._relire("vide")
			self.document._salonOuvertA = horloge[0]
			self.assertGreaterEqual(lectures(15), 5)
			self.assertLessEqual(self.fenetre.lectures.count((10,)), 2)
			self.assertLessEqual(lectures(20), 2)

	def test_retour_dans_discord_tout_relu(self):
		for zone in self.document._zones.zones:
			zone.lueA -= self.surveillance.AGE_ZONE_PERIMEE + 1
		self.document._relireSiBesoin()
		self.assertEqual(self.completes, ["première", "retour"])

	def test_arbre_brut_jamais_touche_par_la_page(self):
		avant = self.zones.copie(self.document._zones.racine)
		self.document._remonte = True
		self.document._refairePage()
		self.assertTrue(self.zones.pareils(avant, self.document._zones.racine))

	def test_mille_changements_au_hasard_comme_une_lecture_complete(self):
		import random
		hasard, fenetre, document = random.Random(26), self.fenetre, self.document
		numero = 100
		for tour in range(1000):
			geste = hasard.randrange(9)
			if geste == 0:
				numero += 1
				fenetre.messages.append([numero, "message %d" % numero, None])
			elif geste == 1:
				fenetre.messages[:0] = [[numero + rang, "ancien %d" % rang, None] for rang in range(1, hasard.randrange(2, 30))]
				numero += 30
				# Comme Phoenix : des anciens chargés en haut, les récents retirés en bas.
				del fenetre.messages[60:]
			elif geste == 2 and len(fenetre.messages) > 25:
				del fenetre.messages[:hasard.randrange(1, 20)]
			elif geste == 3:
				# Modifié ou retiré au milieu : Phoenix signale le changement de nom ; un retrait change le nombre.
				choisi = hasard.choice(fenetre.messages)
				choisi[1] = "modifié %d" % tour
				self._nomChange(3, choisi[0])
			elif geste == 4 and len(fenetre.messages) > 5:
				del fenetre.messages[hasard.randrange(len(fenetre.messages))]
			elif geste == 5:
				choisi = hasard.choice(fenetre.messages)
				choisi[2] = hasard.choice([None, "%d réactions" % tour])
				self._nomChange(30, choisi[0])
			elif geste == 6:
				rang = hasard.randrange(5)
				fenetre.membres[rang][1] = "Personne %d, statut %d" % (rang, tour)
				self._nomChange(21, rang)
			elif geste == 7:
				rang = hasard.randrange(6)
				fenetre.serveurs[rang][1] = "Serveur %d, %d non lus" % (rang, tour)
				self._nomChange(12, rang)
			else:
				fenetre.menu = not fenetre.menu
			document._selection = (hasard.randrange(len(document._page.texte)),) * 2
			document._relireSiBesoin(hasard.choice(
				[self.surveillance.AGE_MAX_COMPLET, self.surveillance.AGE_MAX_COMPLET_AVANT_TOUCHE]))
			with self.subTest(tour=tour, geste=geste):
				self._comme_une_lecture_complete()
		# Les seules lectures complètes : le menu ouvert ou fermé.
		self.assertEqual(set(self.completes), {"première", "sonde"})


class NouveauxMessages(unittest.TestCase):
	"""Les messages qui arrivent dans le salon ouvert, dits d'eux-mêmes (demande du joueur, 28/12)."""

	MIDI = time.struct_time((2026, 12, 28, 12, 0, 0, 0, 362, 0))

	def setUp(self):
		_documentPhoenix()
		self.conversation = importlib.import_module("appModules._discordPhoenixConversation")
		surveillance = importlib.import_module("appModules._discordPhoenixSurveillance")
		zones = importlib.import_module("appModules._discordPhoenixZones")
		surveillance.braille.handler = types.SimpleNamespace(handleUpdate=lambda document: None)
		config = sys.modules["config"]
		self.addCleanup(setattr, config, "conf", config.conf)
		self.reglages = {"readNewMessages": True}
		config.conf = {"discordAppAccess": self.reglages}
		self.dits = []
		dire = unittest.mock.patch.object(sys.modules["ui"], "message", self.dits.append)
		dire.start()
		self.addCleanup(dire.stop)
		self.fenetre = fenetre = FenetreSimulee()

		class Document(self.conversation.Conversation, surveillance.Surveillance):
			pass

		document = self.document = Document()
		document._page, document._selection = pagePhoenix.Page(), (0, 0)
		document._mesurerChargement = lambda page: None
		document._lireElement = fenetre.lire

		def relire():
			document._zones = zones.Zones(fenetre.arbre())
			return document._refairePage()
		self.relire = relire
		relire()

	def _reveil(self):
		self.relire()
		self.document._direLaConversation()
		dits = list(self.dits)
		del self.dits[:]
		return dits

	def _arrive(self, numero, texte="salut"):
		self.fenetre.messages.append([numero, texte, None])

	def test_texte_dit(self):
		dire = self.conversation.texteADire
		for nom, court, long in (
			("Auteur , bonjour , 12:00", "Auteur, bonjour", "Auteur, bonjour, 12:00"),
			("Auteur , un, deux , trois , 28/12/2026 11:07 PM", "Auteur, un, deux , trois", "Auteur, un, deux , trois, 28/12/2026 11:07 PM"),
			("Auteur , ligne 1\nligne 2 , Hier à 11:37", "Auteur, ligne 1\nligne 2", "Auteur, ligne 1\nligne 2, Hier à 11:37"),
			("Auteur ,  , 12:00", "Auteur", "Auteur, 12:00"),
			("Personne a rejoint le salon.", "Personne a rejoint le salon.", "Personne a rejoint le salon."),
		):
			self.assertEqual((dire(nom), dire(nom, heure=True)), (court, long))

	def test_messages_arrives_dits_une_fois_dans_l_ordre(self):
		self.assertEqual(self._reveil(), [])
		self._arrive(20, "salut")
		self._arrive(21, "ça va ?")
		self.assertEqual(self._reveil(), ["Auteur, salut", "Auteur, ça va ?"])
		self.assertEqual(self._reveil(), [])

	def test_rien_si_ce_n_est_pas_choisi(self):
		self.reglages["readNewMessages"] = False
		self._reveil()
		self._arrive(20)
		self.assertEqual(self._reveil(), [])
		# Activé ensuite : ce qui est déjà là n'est pas récité, le prochain est dit.
		self.reglages["readNewMessages"] = True
		self.assertEqual(self._reveil(), [])
		self._arrive(21, "après")
		self.assertEqual(self._reveil(), ["Auteur, après"])
		self.reglages.clear()
		self.assertFalse(self.document.litLesNouveaux())

	def test_activee_sans_que_la_page_soit_refaite(self):
		# La page n'est refaite que si elle change : le premier message reçu ne doit pas servir de départ.
		self.document._oublierLesArrivees()
		self.document._direLaConversation()
		self._arrive(20)
		self.assertEqual(self._reveil(), ["Auteur, salut"])

	def test_anciens_messages_charges_en_haut(self):
		self._reveil()
		self.fenetre.messages.insert(0, [40, "vieux", None])
		self.assertEqual(self._reveil(), [])

	def test_message_modifie_supprime_ou_reaction(self):
		self._reveil()
		self.fenetre.messages[19][1] = "bonjour corrigé"
		del self.fenetre.messages[5]
		self.fenetre.messages[3][2] = "1 réaction"
		self.assertEqual(self._reveil(), [])

	def test_autre_salon(self):
		self._reveil()
		self._arrive(20)
		self.relire()
		# Changé avant d'avoir été dit : plus rien de l'ancien salon.
		self.fenetre.messages = [[n, "ailleurs %d" % n, None] for n in range(100, 120)]
		self.assertEqual(self._reveil(), [])
		self._arrive(120, "ici")
		self.assertEqual(self._reveil(), ["Auteur, ici"])

	def test_salon_qui_se_remplit(self):
		self.document._salonOuvertA = time.monotonic()
		self.relire()
		self._arrive(20)
		self.assertEqual(self._reveil(), [])
		self.document._salonOuvertA -= self.conversation.CALME_A_L_OUVERTURE
		self._arrive(21, "après")
		self.assertEqual(self._reveil(), ["Auteur, après"])

	def test_retour_dans_discord(self):
		self._reveil()
		self._arrive(20)
		self.relire()
		self.document._oublierLesArrivees()
		self._arrive(21)
		self.assertEqual(self._reveil(), [])
		self._arrive(22, "revenu")
		self.assertEqual(self._reveil(), ["Auteur, revenu"])

	def test_beaucoup_de_messages(self):
		self._reveil()
		for n in range(20, 28):
			self._arrive(n, "numéro %d" % n)
		self.assertEqual(self._reveil(), ["New messages: 8"] + ["Auteur, numéro %d" % n for n in range(23, 28)])

	def test_nombre_de_messages_choisi(self):
		self.reglages["newMessagesMax"] = 2
		self._reveil()
		for n in range(20, 23):
			self._arrive(n, "numéro %d" % n)
		self.assertEqual(self._reveil(), ["New messages: 3", "Auteur, numéro 21", "Auteur, numéro 22"])

	def test_auteur_seul_dit_une_fois(self):
		self.reglages["newMessageStyle"] = "author"
		dire = self.conversation.Conversation._direLesNouveaux
		dire(["Auteur , un , 12:00", "Auteur , deux , 12:00", "Personne , trois , 12:01", "Personne a rejoint le salon."])
		self.assertEqual(self.dits, ["Auteur", "Personne", "Personne a rejoint le salon."])

	def test_son_seul(self):
		self.reglages["newMessageStyle"] = "sound"
		sons = []
		_module("tones", beep=lambda hauteur, duree: sons.append(hauteur))
		self.addCleanup(sys.modules.pop, "tones")
		self._reveil()
		for n in range(20, 28):
			self._arrive(n)
		self.assertEqual((self._reveil(), len(sons)), ([], 1))

	def test_long_message_coupe(self):
		couper = self.conversation.couper
		self.assertEqual(couper("un deux trois", 0), "un deux trois")
		self.assertEqual(couper("un deux trois", 13), "un deux trois")
		self.assertEqual(couper("un deux trois", 9), "un deux")
		self.assertEqual(couper("un deux trois", 7), "un deux")
		# Une longue adresse après un mot court : coupée dedans.
		self.assertEqual(couper("un " + "x" * 50, 20), "un " + "x" * 17)
		self.reglages["newMessageLength"] = 100
		self.conversation.Conversation._direLesNouveaux(["Auteur , " + "mot " * 60 + ", 12:00", "Auteur , court , 12:00"])
		self.assertTrue(self.dits[0].endswith("mot, message cut"))
		self.assertLessEqual(len(self.dits[0]), 100 + len(", message cut"))
		self.assertEqual(self.dits[1], "Auteur, court")

	def test_heure_choisie(self):
		dire, nom = self.conversation.Conversation._direLesNouveaux, "Auteur , un , 12:00"
		zones = types.SimpleNamespace(liste=None)
		for choix, arrive, relu in (
			("never", "Auteur, un", "Auteur, un"), ("rereading", "Auteur, un", "Auteur, un, 12:00"),
			("always", "Auteur, un, 12:00", "Auteur, un, 12:00")):
			self.reglages["messageTime"] = choix
			del self.dits[:]
			dire([nom])
			self.document._zones, self.document._messageRelu = zones, None
			with unittest.mock.patch.object(self.conversation, "messagesDe", lambda liste: [(1, nom)]):
				self.document.relireMessage(True)
			self.assertEqual(self.dits, [arrive, relu], choix)

	def test_son_propre_message_n_est_pas_relu(self):
		self._reveil()
		self.document.messageEnvoye("Salut **tout** le monde !\n")
		self._arrive(20, "Salut tout le monde !")
		self._arrive(21, "Salut tout le monde !")
		# Un envoi ne tait qu'un message.
		self.assertEqual(self._reveil(), ["Auteur, Salut tout le monde !"])

	def test_message_d_un_autre_jamais_tu(self):
		arrivees = self.conversation.Arrivees()
		arrivees.noter([(1, "Auteur , bonjour , 12:00")])
		arrivees.envoyer("ok", 0)
		messages = [(1, "Auteur , bonjour , 12:00"), (2, "Personne , ok pour demain matin , 12:01"), (3, "Auteur , ok , 12:01")]
		self.assertEqual(arrivees.noter(messages, maintenant=1), ["Personne , ok pour demain matin , 12:01"])
		# Un envoi trop vieux, ou sans un mot, ne tait rien.
		arrivees.envoyer("oui", 0)
		arrivees.envoyer("🙂", 100)
		self.assertEqual(arrivees.noter(messages + [(4, "Personne , oui , 12:02")], maintenant=100), ["Personne , oui , 12:02"])

	def test_message_envoye_qui_change_d_identifiant(self):
		# Confirmé par Discord : le même message, un autre élément. Un autre arrive au même moment, avant lui.
		arrivees = self.conversation.Arrivees()
		arrivees.noter([(1, "Auteur , bonjour , 12:00"), (2, "Auteur , envoyé , 12:01")])
		self.assertEqual(arrivees.noter([(1, "Auteur , bonjour , 12:00"), (3, "Personne , salut , 12:01"),
			(4, "Auteur , envoyé , 12:02")]), ["Personne , salut , 12:01"])
		# Un ancien message retiré du haut de la liste ne tait pas le même, dit de nouveau.
		arrivees.noter([(n, "Auteur , ok , 12:03" if n == 10 else "Auteur , numéro %d , 12:03" % n) for n in range(10, 30)])
		self.assertEqual(arrivees.noter([(n, "Auteur , numéro %d , 12:03" % n) for n in range(11, 30)] + [(30, "Auteur , ok , 12:04")]),
			["Auteur , ok , 12:04"])

	def test_remonte_dans_les_messages(self):
		# Redescendu, Phoenix recharge les récents : ils ne viennent pas d'arriver. Un message de maintenant, si.
		arrivees = self.conversation.Arrivees()
		base = [(1, "Auteur , bonjour , 09:00")]
		arrivees.noter(base)
		with unittest.mock.patch.object(self.conversation.time, "localtime", lambda: self.MIDI):
			self.assertEqual(arrivees.noter(base + [(2, "Auteur , rechargé , 10:00"), (3, "Auteur , neuf , 12:01")], remonte=True),
				["Auteur , neuf , 12:01"])

	def _relu(self, plusAncien=True):
		self.document.relireMessage(plusAncien)
		return self.dits.pop()

	def test_relire_les_derniers_messages(self):
		dit = "Auteur, bonjour %d, 10:%02d"
		self.assertEqual([self._relu(), self._relu(), self._relu()], [dit % (n, n) for n in (19, 18, 17)])
		self.assertEqual([self._relu(False), self._relu(False), self._relu(False)], [dit % (n, n) for n in (18, 19, 19)])
		# Un message arrive : celui d'avant reste celui d'avant le dernier relu.
		self._arrive(20, "neuf")
		self.relire()
		self.assertEqual(self._relu(), dit % (18, 18))
		# Écrit ou navigué depuis, ou longtemps après : le dernier.
		self.document._derniereToucheVoulue = time.monotonic() + 1
		self.assertEqual(self._relu(), "Auteur, neuf, 10:20")
		self.document._derniereToucheVoulue = 0
		self.assertEqual(self._relu(), dit % (19, 19))
		self.document._reluA -= self.conversation.DUREE_DE_RELECTURE
		self.assertEqual(self._relu(False), "Auteur, neuf, 10:20")

	def test_relire_au_bout_ailleurs_et_sans_messages(self):
		del self.fenetre.messages[2:]
		self.relire()
		self.assertEqual([self._relu() for _ in range(4)][1:], ["Auteur, bonjour 0, 10:00"] + ["No older message loaded"] * 2)
		self.assertEqual(self._relu(False), "Auteur, bonjour 1, 10:01")
		# Autre salon : son dernier message.
		self.fenetre.messages = [[n, "ailleurs", None] for n in range(100, 103)]
		self.relire()
		self.assertEqual(self._relu(), "Auteur, ailleurs, 10:42")
		self.document._zones = types.SimpleNamespace(liste=None)
		self.assertEqual(self._relu(), "No messages here")

	def _etatDevient(self, *morceaux):
		"""La page n'est pas refaite : Phoenix ne signale rien, seule la zone d'état est relue."""
		self.fenetre.etat = list(morceaux)
		self.document._direLaConversation()
		dits = list(self.dits)
		del self.dits[:]
		return dits

	def test_qui_ecrit(self):
		self.fenetre.avis = True
		self.relire()
		self.assertEqual(self._etatDevient(), [])
		self.assertEqual(self._etatDevient("Personne", " est en train d'écrire…"), ["Personne est en train d'écrire…"])
		self.assertEqual(self._etatDevient("Personne", " est en train d'écrire…"), [])
		self.assertEqual(self._etatDevient("Personne", " et ", "Auteur", " écrivent…"), ["Personne et Auteur écrivent…"])
		self.assertEqual(self._etatDevient(), [])
		# Arrêt d'un instant : pas redit ; plus tard, redit.
		self.assertEqual(self._etatDevient("Personne", " et ", "Auteur", " écrivent…"), [])
		self._etatDevient()
		self.document._etatDitA -= self.conversation.PAS_DEUX_FOIS
		self.assertEqual(self._etatDevient("Personne", " et ", "Auteur", " écrivent…"), ["Personne et Auteur écrivent…"])

	def test_qui_ecrit_seulement_si_voulu(self):
		config = sys.modules["config"]
		self._etatDevient()
		self.reglages["reportTyping"] = False
		self.assertEqual(self._etatDevient("Personne écrit"), [])
		self.reglages["reportTyping"] = True
		# Réactivé, ou de retour dans Discord : ce qui y est déjà sert de départ.
		self.assertEqual(self._etatDevient("Personne écrit"), [])
		self.assertEqual(self._etatDevient("Auteur écrit"), ["Auteur écrit"])
		# NVDA réglé pour taire le contenu dynamique : l'ancienne application se tait aussi.
		config.conf["presentation"] = {"reportDynamicContentChanges": False}
		self.assertEqual(self._etatDevient("Personne écrit encore"), [])
		config.conf["presentation"]["reportDynamicContentChanges"] = True
		self._etatDevient()
		self.assertEqual(self._etatDevient("Personne revient"), ["Personne revient"])

	def test_qui_ecrit_a_la_demande(self):
		self.reglages["reportTyping"] = False
		for etat, attendu in (([], "Nobody is typing"), (["Personne", " écrit"], "Personne écrit"), (None, "No messages here")):
			self.fenetre.etat = etat
			self.relire()
			self.document.direQuiEcrit()
			self.assertEqual(self.dits.pop(), attendu)

	def test_texte_de_la_zone_d_etat(self):
		zone = Noeud(Role.STATUSBAR, "Début: ", enfants=[Noeud(Role.STATICTEXT, "Début:"), Noeud(Role.STATICTEXT, "la suite \ufffc")])
		self.assertEqual(self.conversation.texteDEtat(zone), "Début: la suite")
		self.assertEqual(self.conversation.texteDEtat(Noeud(Role.STATUSBAR, "Personne écrit")), "Personne écrit")

	def test_messages_dits_meme_si_la_zone_d_etat_est_illisible(self):
		def illisible(element):
			raise OSError("élément disparu")
		self._reveil()
		self.document._lireElement = illisible
		self._arrive(20)
		self.assertEqual(self._reveil(), ["Auteur, salut"])

	def _annonce(self, texte, rid=(90,), parent=None):
		return types.SimpleNamespace(name=texte, parent=parent, windowClassName="Zed::Window",
			UIAElement=types.SimpleNamespace(GetRuntimeId=lambda: rid))

	def _attendre(self):
		self.document._annonces = tuple(
			(texte, quand - self.conversation.ATTENTE_D_UNE_ANNONCE) for texte, quand in self.document._annonces)

	def test_qui_ecrit_dit_une_seule_fois(self):
		# Joueur, 28/12 : NVDA disait aussi le texte que Discord lui annonce, en plus de l'extension.
		etat = self._annonce(None, rid=(25,))
		for reglage in (True, False):
			self.reglages["reportTyping"] = reglage
			self.assertTrue(self.document.annonceDeDiscord(etat))
			self.assertTrue(self.document.annonceDeDiscord(self._annonce("Personne écrit", rid=(26, 0), parent=etat)))
		self.assertEqual(self.document._annonces, ())

	def test_qui_ecrit_annonce_depuis_un_autre_element(self):
		ecrit = "Personne est en train d'écrire..."
		# La zone d'état est déjà remplie : l'extension s'en charge.
		self._reveil()
		self.fenetre.etat = [ecrit]
		self.assertTrue(self.document.annonceDeDiscord(self._annonce(ecrit)))
		self.assertEqual(self._reveil(), [ecrit])
		self.assertEqual(self._reveil(), [])
		# Pas encore remplie, nouveaux messages lus : l'annonce attend, puis se tait.
		self.fenetre.etat = []
		self._reveil()
		autre = "Quelqu'un est en train d'écrire..."
		self.assertTrue(self.document.annonceDeDiscord(self._annonce(autre)))
		self.fenetre.etat = [autre]
		self._attendre()
		self.assertEqual(self._reveil(), [autre])
		# Pas encore remplie, nouveaux messages non lus : NVDA le dit, l'extension ne le redit pas.
		self.reglages["readNewMessages"] = False
		self.fenetre.etat = []
		self._reveil()
		self.assertFalse(self.document.annonceDeDiscord(self._annonce(ecrit)))
		self.fenetre.etat = [ecrit]
		self.assertEqual(self._reveil(), [])

	def test_annonce_d_un_message_dit_une_seule_fois(self):
		self._reveil()
		self._arrive(20, "ça va ?")
		for annonce in ("Auteur , ça va ? , 10:20", "Auteur a dit : ça va ?", "ça va ?"):
			self.assertTrue(self.document.annonceDeDiscord(self._annonce(annonce)))
		self.assertTrue(self.document.annonceDeDiscord(self._annonce("Micro coupé")))
		self.assertEqual(self._reveil(), ["Auteur, ça va ?"])
		self._attendre()
		# Ce que Discord annonce d'autre est toujours dit, une fois.
		self.assertEqual(self._reveil(), ["Micro coupé"])
		self.assertEqual(self._reveil(), [])

	def test_annonces_laissees_a_nvda(self):
		self.reglages["readNewMessages"] = False
		self.assertFalse(self.document.annonceDeDiscord(self._annonce("Auteur a dit : bonjour")))
		self.fenetre.etat = None
		self.relire()
		self.assertFalse(self.document.annonceDeDiscord(self._annonce("Personne écrit", rid=(26, 0))))

	def test_annonce_comparee_a_un_message(self):
		dit = self.conversation.annonceUnMessage
		self.assertTrue(dit("Auteur a envoyé 🙂", "Auteur , 🙂 , 10:00"))
		self.assertFalse(dit("Micro coupé", "Auteur , 🙂 , 10:00"))
		self.assertFalse(dit("Auteur", "Auteur ,  , 10:00"))
		self.assertFalse(dit("ok : votre signalement a bien été reçu et sera traité", "Auteur , ok , 10:00"))

	def test_evenement_d_annonce(self):
		module, suites = phoenix.PartiePhoenix(), []
		obj = self._annonce("Micro coupé")
		focus = types.SimpleNamespace(treeInterceptor=None)
		with unittest.mock.patch.object(sys.modules["api"], "getFocusObject", lambda: focus):
			module.event_liveRegionChange(obj, lambda: suites.append("nvda"))
			reponse = [True]
			focus.treeInterceptor = types.SimpleNamespace(casesACocher=None, annonceDeDiscord=lambda obj: reponse[0])
			module.event_liveRegionChange(obj, lambda: suites.append("double"))
			reponse[0] = False
			module.event_liveRegionChange(obj, lambda: suites.append("laissée"))
			obj.windowClassName = "Chrome_WidgetWin_1"
			reponse[0] = True
			module.event_liveRegionChange(obj, lambda: suites.append("ancien"))
		self.assertEqual(suites, ["nvda", "laissée", "ancien"])

	def test_heure_de_maintenant(self):
		for fin, attendu in (("12:02", True), ("11:57", True), ("11:56", False), ("12:01 AM", True), ("28/12/2026 11:59", True),
				("23:59", True), ("18:00", False), ("sans heure", None)):
			self.assertIs(self.conversation.estDeMaintenant("Auteur , bonjour , " + fin, self.MIDI), attendu, fin)

	def test_envoi_note_seulement_si_la_lecture_est_activee(self):
		sys.modules["textInfos"].POSITION_ALL = "all"
		notes, zone = [], ZoneDEcriture("mon message", 0)
		zone.windowHandle = None
		zone.treeInterceptor = types.SimpleNamespace(litLesNouveaux=lambda: self.reglages["readNewMessages"], messageEnvoye=notes.append)
		ecriture.noterLEnvoi(zone)
		self.reglages["readNewMessages"] = False
		ecriture.noterLEnvoi(zone)
		zone.treeInterceptor = None
		ecriture.noterLEnvoi(zone)
		self.assertEqual(notes, ["mon message"])

	def test_touche(self):
		module = phoenix.PartiePhoenix()
		focus = types.SimpleNamespace(windowClassName="Zed::Window", windowHandle=None, treeInterceptor=None)
		with unittest.mock.patch.object(sys.modules["api"], "getFocusObject", lambda: focus):
			# Mode navigation désactivé : aucune page ne suit Discord, la commande dit pourquoi elle ne fait rien.
			module.script_lireLesNouveaux(None)
			self.assertTrue(self.reglages["readNewMessages"])
			focus.treeInterceptor = types.SimpleNamespace(casesACocher=None)
			module.script_lireLesNouveaux(None)
			self.assertFalse(self.reglages["readNewMessages"])
			module.script_lireLesNouveaux(None)
		self.assertTrue(self.reglages["readNewMessages"])
		self.assertEqual(self.dits, ["Browse mode off in Discord, Discord keyboard navigation",
			"New messages are not read automatically", "New messages are read automatically"])


class RelectureLegere(unittest.TestCase):
	"""Sonde légère : tout l'arbre n'est relu que si la fenêtre ou la liste des messages a changé (joueur, 16/12)."""

	def setUp(self):
		self.module, _ = _documentPhoenix()
		self.surveillance = importlib.import_module("appModules._discordPhoenixSurveillance")
		self.document = self.module.DocumentPhoenix.__new__(self.module.DocumentPhoenix)
		self.relectures = []
		self.document._relire = lambda raison="autre": self.relectures.append(raison) or True
		self.sonde = False
		self.document._sondeVoitUnChangement = lambda: self.sonde

	def test_une_seule_relecture_apres_un_changement_de_salon(self):
		document, mis = self.document, []
		self.surveillance.braille.handler = types.SimpleNamespace(handleUpdate=lambda document: None)
		type(document).isAlive = True
		self.addCleanup(delattr, type(document), "isAlive")
		document._page = pagePhoenix.Page()
		document._discordRepond = lambda: True
		document._focusDansLaZone = lambda: mis.append(1) or True
		document._lectureContinue = lambda: False
		document._peutPrendreLeFocus = lambda: True
		document._focusAEcrire = True
		document._relireSiVivant()
		self.assertEqual((self.relectures, mis, document._focusAEcrire), (["salon"], [1], False))
		document._lectureContinue = lambda: True
		# Zone déjà trouvée, lecture continue en cours : rien.
		document._relireSiVivant()
		self.assertEqual((self.relectures, mis), (["salon"], [1]))

	def _salonOuvert(self, zoneAuBoutDe, avis=False):
		"""Relectures après l'ouverture d'un salon dont le champ arrive au bout de tant de relectures (None : jamais)."""
		document = self.document
		self.surveillance.braille.handler = types.SimpleNamespace(handleUpdate=lambda document: None)
		type(document).isAlive = True
		self.addCleanup(lambda: type(document).__dict__.get("isAlive") and delattr(type(document), "isAlive"))
		document._discordRepond = lambda: True
		document._lectureContinue = lambda: False
		document._programmerApresChangement = lambda: self.programmes.append(1)
		self.programmes = []

		def relire(raison="autre"):
			self.relectures.append(raison)
			suite = []
			if zoneAuBoutDe is not None and len(self.relectures) >= zoneAuBoutDe:
				suite = [Noeud(Role.EDITABLETEXT, "Écrire", focalisable=True, rid=(9,), element=types.SimpleNamespace(
					SetFocus=lambda: self.mis.append(1)))]
			elif avis:
				suite = [Noeud(Role.STATUSBAR, "Suis ce salon", enfants=[_texte("Suis ce salon")])]
			document._page = pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[
				Noeud(Role.LIST, "Messages", enfants=[Noeud(Role.LISTITEM, "Auteur, bonjour", rid=(1,), enfants=[
					Noeud(Role.GROUPING, "Auteur, bonjour", focalisable=True, roleWeb="article", enfants=[
						Noeud(Role.GROUPING, "", roleWeb="paragraph", enfants=[_texte("bonjour")])])])])] + suite))
			return False
		self.mis, self.lus = [], []
		document._allerEtLire = lambda decalage: self.lus.append(document._page.texte[decalage:].split("\n")[0])
		document.passThrough = document.disableAutoPassThrough = False
		self.focus = "message"
		for cible, nom, faux in (
			(self.surveillance.api, "getFocusObject", lambda: self.focus),
			(type(document), "__contains__", lambda document, obj: obj == "message"),
		):
			remplacement = unittest.mock.patch.object(cible, nom, faux, create=True)
			remplacement.start()
			self.addCleanup(remplacement.stop)
		document._relire = relire
		document._page = pagePhoenix.Page()
		document.rootNVDAObject = types.SimpleNamespace(windowHandle=1)
		document._derniereTouche = 0
		document._relireApresChangement()
		return document

	def test_champ_pour_ecrire_arrive_tard(self):
		# Joueur, 26/12 : le focus n'allait plus toujours dans le champ.
		document = self._salonOuvert(4)
		while self.programmes:
			self.programmes.pop()
			document._relireSiVivant()
		self.assertEqual((len(self.relectures), len(self.mis)), (4, 1))

	def test_discord_fige_a_l_ouverture_le_focus_attend(self):
		# Relecture du 27/12 : figé au moment de la relecture différée, le focus n'allait jamais dans le champ.
		document, reponses = self._salonOuvert(2), [False] * 4
		document._discordRepond = lambda: reponses.pop() if reponses else True
		while self.programmes:
			self.programmes.pop()
			document._relireSiVivant()
		self.assertEqual((len(self.relectures), len(self.mis), reponses), (2, 1, []))
		# Parti dans une autre application pendant ce temps : rien n'est reprogrammé.
		self.relectures.clear()
		document = self._salonOuvert(2)
		self.programmes.clear()
		self.focus, document._discordRepond = "autre fenêtre", lambda: False
		document._relireSiVivant()
		self.assertEqual((self.programmes, self.mis), ([], []))

	def test_champ_jamais_la_on_s_arrete(self):
		document = self._salonOuvert(None)
		while self.programmes:
			self.programmes.pop()
			document._relireSiVivant()
		self.assertEqual((len(self.relectures), self.mis), (2 + self.surveillance.ESSAIS_ZONE, []))

	def test_salon_ou_l_on_n_ecrit_pas_pas_de_nouvel_essai(self):
		document = self._salonOuvert(None, avis=True)
		while self.programmes:
			self.programmes.pop()
			document._relireSiVivant()
		self.assertEqual(len(self.relectures), 2)
		# Demande du joueur : le curseur sur le dernier message, lu, pour lire facilement les derniers.
		self.assertEqual(self.lus, ["bonjour"])

	def _choisir(self, arrivee):
		config = sys.modules["config"]
		self.addCleanup(setattr, config, "conf", config.conf)
		config.conf = {"discordAppAccess": {"channelFocus": arrivee}}

	def test_arrivee_sur_le_dernier_message(self):
		# Joueur, 31/12 : au choix. Le champ est là dès le début, le focus n'y va pas ; lu une fois, à la relecture différée.
		self._choisir("message")
		document = self._salonOuvert(1)
		self.assertEqual((self.mis, self.lus, len(self.programmes)), ([], [], 1))
		while self.programmes:
			self.programmes.pop()
			document._relireSiVivant()
		self.assertEqual((self.mis, self.lus, len(self.relectures)), ([], ["bonjour"], 2))

	def test_arrivee_sur_le_dernier_message_pas_apres_une_touche(self):
		self._choisir("message")
		document = self._salonOuvert(1)
		document._derniereToucheVoulue = document._salonOuvertA + 1
		document._relireSiVivant()
		self.assertEqual((self.mis, self.lus), ([], []))

	def test_arrivee_laissee_a_discord(self):
		self._choisir("discord")
		document = self._salonOuvert(1)
		document._relireSiVivant()
		self.assertEqual((self.mis, self.lus, document._focusAEcrire), ([], [], False))

	def test_dernier_message_pas_lu_hors_de_discord(self):
		document = self._salonOuvert(None, avis=True)
		self.focus = "autre fenêtre"
		document._relireSiVivant()
		self.assertEqual(self.lus, [])

	def test_dernier_message_mode_formulaire_choisi(self):
		document = self._salonOuvert(None, avis=True)
		document.passThrough = document.disableAutoPassThrough = True
		document._relireSiVivant()
		self.assertEqual((self.lus, document.passThrough), ([], True))

	def test_touche_pendant_l_attente_du_champ(self):
		# Le joueur lit déjà les messages : le focus ne lui prend plus sa place.
		document = self._salonOuvert(4)
		document._derniereToucheVoulue = document._salonOuvertA + 1
		while self.programmes:
			self.programmes.pop()
			document._relireSiVivant()
		self.assertEqual((len(self.relectures), self.mis, self.lus), (2, [], []))

	def test_champ_arrive_mais_le_joueur_est_deja_ailleurs(self):
		# Audit 1.4.2 : la relecture différée mettait le focus dans le champ sans regarder où en était le joueur.
		for cas in ("touche", "autre fenêtre", "lecture continue"):
			with self.subTest(cas):
				self.relectures.clear()
				document = self._salonOuvert(2)
				if cas == "touche":
					document._derniereToucheVoulue = document._salonOuvertA + 1
				elif cas == "autre fenêtre":
					self.focus = cas
				else:
					document._lectureContinue = lambda: True
				self.programmes.clear()
				document._relireSiVivant()
				self.assertEqual((len(self.relectures), self.mis, self.lus, self.programmes), (2, [], [], []))

	def test_changement_de_salon_jamais_manque(self):
		# Une lecture faite pour une autre raison juste après le changement prenait le nouveau titre : plus vu.
		document, titre = self.document, ["#salon-1 - Discord"]
		self.surveillance.braille.handler = types.SimpleNamespace(handleUpdate=lambda document: None)
		document._titreDeFenetre = lambda: titre[0]
		document._discordRepond = lambda: True
		document._programmerApresChangement = lambda: None
		focus = []
		document._focusDansLaZone = lambda: focus.append(titre[0]) or True

		def relire(raison="autre"):
			self.relectures.append(raison)
			document._titreLu, document._derniereLectureComplete = titre[0], self.module.time.monotonic()
			return False
		document._relire = relire
		document._titre = titre[0]
		self.assertFalse(document._salonChange())
		titre[0] = "#salon-2 - Discord"
		document._relire("absent")
		self.assertTrue(document._salonChange())
		document._relireApresChangement()
		# Page déjà lue à l'instant : une seule lecture en tout.
		self.assertEqual((self.relectures, focus), (["absent"], ["#salon-2 - Discord"]))
		self.assertFalse(document._salonChange())
		# Lue il y a plus longtemps : relue.
		titre[0] = "#salon-3 - Discord"
		document._relire("filet")
		document._derniereLectureComplete -= 1
		document._relireApresChangement()
		self.assertEqual(self.relectures, ["absent", "filet", "autre"])
		# Discord figé : rien n'est lu, le changement reste à voir.
		titre[0], document._relire = "#salon-4 - Discord", lambda raison="autre": False
		document._relireApresChangement()
		self.assertTrue(document._salonChange())

	def test_salon_ouvert_avec_le_serveur_d_une_ancre(self):
		"""Joueur, 31/12 : arrivé sur un salon vocal d'un autre serveur, le focus partait dans le champ du salon écrit."""
		for duree, attendu in ((2, []), (0, ["champ"])):
			document, focus = self._salonOuvert(None), []
			document._focusDansLaZone = lambda: focus.append("champ") or True
			document.arriveeSansFocus(duree)
			document._relireApresChangement()
			self.assertEqual((focus, document._focusAEcrire), (attendu, False))

	def test_encore_un_autre_salon_a_la_relecture_differee(self):
		document = self._salonOuvert(None)
		changes = []
		document._salonChange = lambda: True
		document._relireApresChangement = lambda: changes.append(1)
		document._relireSiVivant()
		self.assertEqual((changes, len(self.relectures), self.mis), ([1], 1, []))

	def test_compteur_de_non_lus_pas_un_changement_de_salon(self):
		for titre, attendu in (("(3) #salon-1 | Serveur - Discord", "#salon-1 | Serveur - Discord"), ("• Amis", "Amis"),
				("(12+) Amis", "Amis"), ("Amis (3)", "Amis (3)"), ("", None), (None, None)):
			self.assertEqual(communModule.titreSansCompteur(titre), attendu)

	def test_touches_qui_ne_font_rien_dans_discord(self):
		# Ctrl pour faire taire la voix, NVDA+T : le focus va quand même dans le champ (joueur, 26/12).
		touche = lambda modifieurs, seule=False: types.SimpleNamespace(isModifier=seule, modifierNames=modifieurs)
		for geste, attendu in ((touche([], True), True), (touche(["NVDA"]), True), (touche([]), False),
				(touche(["control"]), False), (None, False)):
			self.assertEqual(self.module.sansEffetDansDiscord(geste), attendu)

	def test_changement_d_etat_seul_vu(self):
		# Audit 1.3.4 : micro coupé, même texte, l'afficheur braille gardait l'ancien état.
		def page(etats):
			return pagePhoenix.construirePage(Noeud(Role.WINDOW, "Discord", enfants=[
				Noeud(Role.SWITCH, "Rendre muet", focalisable=True, etats=etats)]))
		avant, apres = page(set()), page({State.ON})
		self.assertEqual(avant.texte, apres.texte)
		self.assertNotEqual(self.surveillance._etats(avant), self.surveillance._etats(apres))
		self.assertEqual(self.surveillance._etats(avant), self.surveillance._etats(page(set())))

	def test_liste_des_messages_trouvee_dans_l_arbre(self):
		liste = Noeud(Role.LIST, "Messages", enfants=[_message((1,), "Auteur, bonjour")])
		racine = Noeud(Role.WINDOW, enfants=[Noeud(Role.LIST, "Serveurs", enfants=[Noeud(Role.LISTITEM, "Serveur")]),
			Noeud(Role.GROUPING, enfants=[liste])])
		self.assertIs(reperes.noeudListeDesMessages(racine), liste)
		self.assertIsNone(reperes.noeudListeDesMessages(Noeud(Role.WINDOW)))

	def test_signature_change_pour_un_message_recu_modifie_ou_charge(self):
		liste = Noeud(Role.LIST, enfants=[_message((1,), "a"), _message((2,), "b")])
		avant = reperes.signature(liste)
		self.assertEqual(avant, reperes.signatureDesEnfants([((1,), "a"), ((2,), "b")]))
		liste.enfants.append(_message((3,), "c"))
		self.assertNotEqual(reperes.signature(liste), avant)
		liste.enfants.pop()
		liste.enfants[-1] = _message((2,), "b modifié")
		self.assertNotEqual(reperes.signature(liste), avant)
		# Un ancien chargé en haut et un récent retiré : même nombre, autre premier.
		self.assertNotEqual(
			reperes.signatureDesEnfants([((0,), "z"), ((1,), "a")]),
			reperes.signatureDesEnfants([((1,), "a"), ((2,), "b")]),
		)
		self.assertEqual(reperes.signatureDesEnfants([]), (0, None, None))

	def test_sonde_ne_lit_que_le_premier_et_le_dernier(self):
		"""Même signature que la liste complète, mais seuls les deux bouts sont lus (50 messages ou plus)."""
		lecture = importlib.import_module("appModules._discordPhoenixLecture")
		lus = []

		class Enfant:
			def __init__(self, rang):
				self.rang = rang

			def GetCachedPropertyValueEx(self, propriete, ignorer):
				lus.append(self.rang)
				return [self.rang] if propriete == lecture.UIA_RUNTIME_ID else "message %d" % self.rang

		class Tableau:
			def __init__(self, nombre):
				self.Length = nombre

			def GetElement(self, rang):
				return Enfant(rang)

		class Element:
			def __init__(self, nombre):
				self.nombre = nombre

			def GetCachedChildren(self):
				return Tableau(self.nombre) if self.nombre is not None else None

		complete = reperes.signatureDesEnfants([((rang,), "message %d" % rang) for rang in range(60)])
		self.assertEqual(lecture.signatureUIA(Element(60)), complete)
		self.assertEqual(sorted(set(lus)), [0, 59])
		self.assertEqual(lecture.signatureUIA(Element(1)), reperes.signatureDesEnfants([((0,), "message 0")]))
		self.assertEqual(lecture.signatureUIA(Element(0)), (0, None, None))
		self.assertEqual(lecture.signatureUIA(Element(None)), (0, None, None))

	def test_infobulle_ne_fait_pas_relire_la_page(self):
		"""L'infobulle du bouton sous la souris est le dernier enfant de la fenêtre : même signature avec ou sans elle."""
		lecture = importlib.import_module("appModules._discordPhoenixLecture")

		def element(enfants):
			lus = [types.SimpleNamespace(GetCachedPropertyValueEx=lambda propriete, ignorer, e=e: {
				lecture.UIA_RUNTIME_ID: list(e.rid), lecture.UIA_NAME: e.brut,
				lecture.UIA_CONTROL_TYPE: 50022 if e.role == Role.TOOLTIP else 50026}[propriete]) for e in enfants]
			return types.SimpleNamespace(GetCachedChildren=lambda: types.SimpleNamespace(Length=len(lus), GetElement=lus.__getitem__))

		page = [Noeud(Role.GROUPING, "un", rid=(1,)), Noeud(Role.GROUPING, "deux", rid=(2,))]
		bulle = Noeud(Role.TOOLTIP, "Aide", rid=(3,))
		attendue = reperes.signature(Noeud(Role.WINDOW, enfants=page))
		self.assertEqual(attendue, (2, (1,), ((2,), "deux")))
		self.assertEqual(reperes.signature(Noeud(Role.WINDOW, enfants=page + [bulle])), attendue)
		self.assertEqual(lecture.signatureUIA(element(page)), attendue)
		self.assertEqual(lecture.signatureUIA(element(page + [bulle])), attendue)
		self.assertEqual(lecture.signatureUIA(element([bulle])), (0, None, None))
		self.assertEqual(reperes.signature(Noeud(Role.WINDOW, enfants=[bulle])), (0, None, None))

	def test_duree_d_appel_ne_fait_pas_relire_la_page(self):
		"""Nom du focus où seuls les nombres changent (durée de l'appel, toutes les 15 s) : ni lu ni relu."""
		signaux, suites = [], []
		focus = types.SimpleNamespace(name="Durée de l'appel 0 minute, 15 secondes",
			treeInterceptor=types.SimpleNamespace(changementSignale=lambda obj: signaux.append(1)))
		anciens = (phoenix.estPhoenix, phoenix.api.getFocusObject)
		phoenix.estPhoenix = lambda obj: True
		phoenix.api.getFocusObject = lambda: focus
		try:
			partie = phoenix.PartiePhoenix()
			partie._nomDuFocus = (focus, "Durée de l'appel 0 minute, 0 seconde")
			partie.event_nameChange(focus, lambda: suites.append(1))
			self.assertEqual((signaux, suites), ([], []))
			# Un vrai changement de nom est signalé à la page et lu.
			focus.name = "Salon vocal, 2 personnes"
			partie.event_nameChange(focus, lambda: suites.append(1))
			self.assertEqual((signaux, suites), ([1], [1]))
		finally:
			phoenix.estPhoenix, phoenix.api.getFocusObject = anciens

	def test_discord_fige_rien_n_est_lu(self):
		"""Discord ne répond plus : ni minuteur ni touche ne l'interrogent (NVDA restait bloqué avec lui)."""
		wx, api = self.surveillance.wx, self.surveillance.api
		anciens = (getattr(wx, "CallLater", None), api.getFocusObject, self.surveillance.repond,
			self.surveillance.log.info)
		delais, notes, reponse = [], [], [False]
		wx.CallLater = lambda delai, fonction: delais.append(delai)
		api.getFocusObject = lambda: types.SimpleNamespace(windowHandle=1)
		self.surveillance.repond = lambda fenetre: reponse[0]
		self.surveillance.log.info = notes.append
		self.document.rootNVDAObject = types.SimpleNamespace(windowHandle=1)
		self.document.isAlive = True
		self.document._lectureContinue = lambda: False
		self.document._salonChange = lambda: self.fail("titre lu pendant le blocage")
		self.document._sondeVoitUnChangement = lambda: self.fail("sonde pendant le blocage")
		try:
			self.document._tic()
			self.document._tic()
			self.assertEqual(self.relectures, [])
			self.assertEqual(delais, [self.surveillance.DELAI_DISCORD_FIGE] * 2)
			# Avant une touche non plus.
			base = self.module.browseMode.BrowseModeDocumentTreeInterceptor
			base.getAlternativeScript = lambda self, gesture, script: script
			self.document.passThrough = False
			self.document._derniereLecture = 0
			self.assertEqual(self.document.getAlternativeScript(None, "script"), "script")
			self.assertEqual(self.relectures, [])
			# Une ligne au début, une à la fin du blocage ; puis rythme normal.
			reponse[0] = True
			self.document._salonChange = lambda: False
			self.document._derniereTouche = 0
			self.document._tic()
			self.assertEqual(len(notes), 2)
			self.assertIn("ne répond pas", notes[0])
			self.assertIn("répond de nouveau", notes[1])
			self.assertEqual(delais[-1], self.surveillance.DELAI_RELECTURE)
		finally:
			(wx.CallLater, api.getFocusObject, self.surveillance.repond, self.surveillance.log.info) = anciens

	def test_une_seule_relecture_differee_par_changement_de_salon(self):
		"""Salons changés vite : une relecture tout de suite à chaque fois, la relecture différée de l'ancien
		salon est annulée (elles s'empilaient, trois relectures complètes par salon)."""
		wx = self.surveillance.wx
		ancien = getattr(wx, "CallLater", None)
		minuteurs = []

		class Minuteur:
			def __init__(self, delai, fonction):
				self.delai, self.arrete = delai, False
				minuteurs.append(self)

			def Stop(self):
				self.arrete = True

		wx.CallLater = Minuteur
		self.surveillance.braille.handler = types.SimpleNamespace(handleUpdate=lambda document: None)
		try:
			self.document._relireApresChangement()
			self.document._relireApresChangement()
			self.assertEqual(self.relectures, ["autre", "autre"])
			self.assertEqual([m.delai for m in minuteurs], [self.surveillance.DELAI_APRES_CHANGEMENT] * 2)
			self.assertEqual([m.arrete for m in minuteurs], [True, False])
			# Arrêtée aussi quand Discord se ferme.
			self.module.browseMode.BrowseModeDocumentTreeInterceptor.terminate = lambda document: None
			self.document.terminate()
			self.assertTrue(minuteurs[-1].arrete)
		finally:
			wx.CallLater = ancien

	def test_rien_de_relu_si_la_sonde_ne_voit_rien(self):
		self.document._derniereLectureComplete = self.module.time.monotonic()
		self.assertFalse(self.document._relireSiBesoin())
		self.assertEqual(self.relectures, [])

	def test_relu_si_la_sonde_voit_un_changement(self):
		self.document._derniereLectureComplete = self.module.time.monotonic()
		self.sonde = True
		self.assertTrue(self.document._relireSiBesoin())
		self.assertEqual(self.relectures, ["sonde"])

	def test_relu_apres_un_changement_de_nom_sans_sonde(self):
		self.document._derniereLectureComplete = self.module.time.monotonic()
		self.document._nomChange = True
		self.document._sondeVoitUnChangement = lambda: self.fail("sonde inutile")
		self.document._relireSiBesoin()
		self.assertEqual(self.relectures, ["nom"])

	def test_filet_lecture_complete_trop_vieille(self):
		self.document._derniereLectureComplete = self.module.time.monotonic() - self.surveillance.AGE_MAX_COMPLET - 1
		self.document._relireSiBesoin()
		self.assertEqual(self.relectures, ["filet"])
		# Avant une touche, le filet est plus court.
		avant = self.surveillance.AGE_MAX_COMPLET_AVANT_TOUCHE
		self.assertLess(avant, self.surveillance.AGE_MAX_COMPLET)
		self.document._derniereLectureComplete = self.module.time.monotonic() - avant - 1
		self.document._relireSiBesoin(avant)
		self.assertEqual(self.relectures, ["filet", "filet"])

	def test_minuteur_espace_hors_de_discord_et_reveille_au_retour(self):
		"""Hors de Discord, rien n'est lu : réveil toutes les 5 s au lieu de 0,5 s (joueur, 16/12)."""
		wx, api = self.surveillance.wx, self.surveillance.api
		anciens = (getattr(wx, "CallLater", None), api.getFocusObject)
		delais = []

		class Minuteur:
			def __init__(self, delai, fonction):
				delais.append(delai)
				self.arrete = False

			def Stop(self):
				self.arrete = True

		wx.CallLater = Minuteur
		self.document.rootNVDAObject = types.SimpleNamespace(windowHandle=1)
		try:
			api.getFocusObject = lambda: types.SimpleNamespace(windowHandle=2)
			self.document._programmer()
			premier = self.document._minuteur
			self.assertEqual(delais, [self.surveillance.DELAI_HORS_DISCORD])
			self.document.reveiller()
			self.assertTrue(premier.arrete)
			self.assertEqual(delais[-1], self.surveillance.DELAI_RETOUR)
			# Dans Discord, rythme normal, et le réveil ne fait rien.
			api.getFocusObject = lambda: types.SimpleNamespace(windowHandle=1)
			self.document._programmer()
			self.assertEqual(delais[-1], self.surveillance.DELAI_RELECTURE)
			self.document.reveiller()
			self.assertEqual(len(delais), 3)
		finally:
			wx.CallLater, api.getFocusObject = anciens

	def test_lecture_lente_notee_au_journal(self):
		"""Ligne lue par comparer_blocages.py : même forme des deux côtés."""
		lecture = importlib.import_module("appModules._discordPhoenixLecture")
		comparer = importlib.import_module("comparer_blocages")
		notes = []
		ancien = lecture.log.info
		lecture.log.info = notes.append
		try:
			lecture.noterSiLente("sonde", 0.2)
			lecture.noterSiLente("complète", 10.8)
		finally:
			lecture.log.info = ancien
		self.assertEqual(len(notes), 1)
		trouve = comparer.LECTURE_LENTE.search(notes[0])
		self.assertEqual(trouve.groups(), ("complète", "10800"))

	def test_bilan_au_journal(self):
		lecture = importlib.import_module("appModules._discordPhoenixLecture")
		self.document._lectures = None
		self.document._compter("complete", 0.030, "sonde")
		self.document._compter("sonde", 0.002)
		self.document._compter("uia", 0.010)
		self.document._compter("noeuds", 0.015)
		self.document._compter("page", 0.005)
		bilan = self.document._lectures
		self.assertIsNone(bilan.ligne())
		bilan.debut -= lecture.BILAN_TOUTES_LES
		ligne = bilan.ligne()
		self.assertIn("1 complètes (30 ms en moyenne : uia 10 ms, noeuds 15 ms, page 5 ms ; sonde 1), 1 sondes (2.0 ms", ligne)
		# Remis à zéro après chaque ligne ; une minute sans lecture n'écrit rien.
		self.assertEqual(bilan.compteurs, {})
		bilan.debut -= lecture.BILAN_TOUTES_LES
		self.assertIsNone(bilan.ligne())

	def test_document_assemble_ses_pieces(self):
		"""Chaque pièce du mode navigation est dans son module ; le document les assemble sans les recopier."""
		lecture = importlib.import_module("appModules._discordPhoenixLecture")
		self.assertIs(self.surveillance.noeudDe, lecture.noeudDe)
		self.assertFalse(hasattr(self.module, "PROPRIETES"))
		bases = [classe.__name__ for classe in self.module.DocumentPhoenix.__mro__]
		for piece in ("Surveillance", "Defilement", "Actions"):
			self.assertIn(piece, bases)
		# Les touches de toutes les pièces sont dans la table du document (NVDA n'en lit qu'une par classe).
		touches = self.module.DocumentPhoenix._DocumentPhoenix__gestures
		for script in touches.values():
			self.assertTrue(hasattr(self.module.DocumentPhoenix, "script_" + script), script)


class EssaisAncres(unittest.TestCase):
	"""Ancres sur des salons et des serveurs (joueur, 31/12), contre un Discord simulé : rail des serveurs, liste des salons
	dont seule une partie est dans l'arbre, serveur qui met du temps à s'ouvrir."""

	class Element:
		def __init__(self, nom="", auto="", type_=50000, enfants=(), parent=None, **proprietes):
			self.CurrentName, self.CurrentAutomationId, self.CurrentControlType = nom, auto, type_
			self.enfants, self.parent, self.proprietes, self.faire = list(enfants), parent, proprietes, None

		def GetCurrentPropertyValue(self, numero):
			return {30011: self.CurrentAutomationId, 30003: self.CurrentControlType, 30045: self.proprietes.get("valeur", ""),
				30079: self.proprietes.get("choisi", False), 30102: self.proprietes.get("aria", "")}[numero]

		def FindAll(self, portee, condition):
			trouves = [e for e in self.descendants(portee) if e.GetCurrentPropertyValue(condition[0]) == condition[1]]
			return types.SimpleNamespace(Length=len(trouves), GetElement=trouves.__getitem__)

		def descendants(self, portee):
			for enfant in self.enfants:
				yield enfant
				if portee == 4:
					yield from enfant.descendants(portee)

		def GetCurrentPattern(self, numero):
			return types.SimpleNamespace(QueryInterface=lambda interface: types.SimpleNamespace(**{interface: self.faire}))

		def SetFocus(self):
			self.discord.focus = self

		@property
		def CurrentBoundingRectangle(self):
			return types.SimpleNamespace(left=0, top=0, right=300, bottom=300)

	class Discord:
		"""serveurs : nom -> (numéro, [(genre, nom, numéro du salon)]). vue : salons visibles à la fois."""
		vue = 4

		def __init__(self, serveurs, ouvert, salon):
			self.serveurs, self.ouvert, self.salon = serveurs, ouvert, salon
			self.attente, self.haut, self.focus, self.actions = 0, 0, None, []
			self.montre = ouvert

		def choisir(self, nom):
			self.actions.append(("serveur", nom))
			self.ouvert, self.attente, self.haut = nom, 3, 0

		def ouvrir(self, salon):
			self.actions.append(("salon", salon[1]))
			self.salon = salon[2]

		def defiler(self, fenetre, messages):
			for _message, w, _l in messages:
				crans = ((w >> 16) ^ 0x8000) - 0x8000
				reste = len(self.serveurs[self.montre][1]) - self.vue
				self.haut = max(0, min(max(0, reste), self.haut - crans // 120))

		def racine(self):
			Element = EssaisAncres.Element
			if self.attente:
				self.attente -= 1
			else:
				self.montre = self.ouvert
			rail = []
			for nom in self.serveurs:
				if nom:
					rail.append(Element("Message non lu, " + nom, "rail-guild", 50024, choisi=nom == self.ouvert))
				else:
					rail.append(Element("Messages privés", "rail-home", 50024, choisi=nom == self.ouvert))
				rail[-1].faire = lambda nom=nom: self.choisir(nom)
			guilde, salons = self.serveurs[self.montre]
			liste = Element("Salons", type_=50008)
			for salon in salons[self.haut:self.haut + self.vue]:
				genre, nom, numero = salon
				vocal = genre == "vocal"
				lien = Element("%s (salon %s)" % (nom, genre), "sidebar-channel", 50000 if vocal else 50005,
					[Element("Salon " + genre, type_=50020), Element(nom, type_=50020)],
					valeur="" if vocal else "/channels/%s/%s" % (guilde, numero),
					aria="current=page" if numero == self.salon else "")
				lien.faire = lambda salon=salon: self.ouvrir(salon)
				liste.enfants.append(lien)
			titre = next((nom for _g, nom, numero in salons if numero == self.salon), "Accueil")
			messages = Element("Messages", type_=50008, enfants=[
				Element(type_=50007, enfants=[Element("Message", "chat-messages-%s-77" % self.salon, 50026)]), Element("Zone", type_=50004)])
			racine = Element("(3) #%s | %s - Discord" % (titre, self.ouvert), type_=50032, enfants=rail + [liste, messages])
			pile = [racine]
			while pile:
				element = pile.pop()
				element.discord = self
				for enfant in element.enfants:
					enfant.parent = element
				pile.extend(element.enfants)
			self.derniere = racine
			return racine

	def setUp(self):
		self.ancres = importlib.import_module("appModules._discordPhoenixAncres")
		self.dossier = tempfile.TemporaryDirectory()
		self.addCleanup(self.dossier.cleanup)
		grand = [("textuel", "salon-%d" % n, str(100 + n)) for n in range(30)]
		self.discord = self.Discord({
			"": ("@me", [("privé", "Personne", "900")]),
			"Serveur Un": ("1", [("textuel", "général", "11"), ("vocal", "Vocal", "12"), ("textuel", "aide", "13")]),
			"Serveur | Deux": ("2", grand),
		}, "Serveur Un", "11")
		self.dits, self.file, self.devant, self.horloge = [], [], True, 0.0
		client = types.SimpleNamespace(
			ElementFromHandle=lambda fenetre: self.discord.racine(),
			CreatePropertyCondition=lambda propriete, valeur: (propriete, valeur),
			CompareElements=lambda a, b: a.CurrentName == b.CurrentName,
			RawViewWalker=types.SimpleNamespace(GetParentElement=lambda element: element.parent))
		uia = types.SimpleNamespace(handler=types.SimpleNamespace(clientObject=client), UIA_SelectionItemPatternId=1,
			IUIAutomationSelectionItemPattern="Select", UIA_InvokePatternId=2, IUIAutomationInvokePattern="Invoke")
		self.objet = types.SimpleNamespace(UIAElement=None)
		def annoncerLeFocus(element, fenetre):
			pass
		actions = types.SimpleNamespace(DUREE_SANS_FORMULAIRE=1.5, annoncerLeFocus=annoncerLeFocus)

		def plusTard(delai, fonction, *arguments):
			self.file.append((delai, fonction, arguments))
		for correctif in (
			unittest.mock.patch.dict(sys.modules, {"UIAHandler": uia, "winUser": types.SimpleNamespace(setForegroundWindow=self._rappeler),
				"appModules._discordPhoenixActions": actions}),
			unittest.mock.patch.object(sys.modules["appModules"], "_discordPhoenixActions", actions, create=True),
			unittest.mock.patch.object(sys.modules["globalVars"].appArgs, "configPath", self.dossier.name),
			unittest.mock.patch.object(self.ancres.ui, "message", self.dits.append),
			unittest.mock.patch.object(self.ancres.core, "callLater", plusTard),
			unittest.mock.patch.object(self.ancres.api, "getFocusObject", lambda: self.objet),
			unittest.mock.patch.object(self.ancres, "auPremierPlan", lambda fenetre: self.devant),
			unittest.mock.patch.object(self.ancres, "repond", lambda fenetre: True),
			unittest.mock.patch.object(self.ancres, "posterMessages", self.discord.defiler),
			unittest.mock.patch.object(self.ancres, "time", types.SimpleNamespace(monotonic=lambda: self.horloge)),
			unittest.mock.patch.object(self.ancres, "_derniere", None),
			unittest.mock.patch.object(self.ancres, "_trajet", None),
		):
			correctif.start()
			self.addCleanup(correctif.stop)

	def _rappeler(self, fenetre):
		self.devant = True

	def _derouler(self):
		"""Fait passer le temps jusqu'à la fin du trajet. L'annonce du focus (module Actions) est laissée de côté."""
		for _tour in range(1000):
			if not self.file:
				return
			delai, fonction, arguments = self.file.pop(0)
			self.horloge += delai / 1000
			if not fonction.__name__ == "annoncerLeFocus":
				fonction(*arguments)
		self.fail("trajet sans fin")

	def _aller(self, ancre, ouvrir=True):
		self.ancres.Trajet(1, ancre, ouvrir).partir()
		self._derouler()

	def _ancre(self, auto=None, nom=""):
		"""L'ancre de l'élément de ce nom, comme si le curseur y était."""
		fenetre = self.ancres.Fenetre(1)
		element = next((e for e in fenetre.racine.descendants(4) if e.CurrentAutomationId == auto and nom in e.CurrentName), None)
		return self.ancres.ancreIci(fenetre, element)

	def test_ancre_du_salon_ouvert(self):
		ancre = self._ancre()
		self.assertEqual(ancre, {
			"genre": "channel", "nom": "général", "serveur": "Serveur Un", "guilde": "1", "adresse": "/channels/1/11"})
		self.assertEqual(self.ancres.libelle(ancre), "général, Serveur Un")

	def test_ancre_du_curseur(self):
		self.assertEqual(self._ancre("sidebar-channel", "aide")["adresse"], "/channels/1/13")
		vocal = self._ancre("sidebar-channel", "Vocal")
		self.assertEqual((vocal["genre"], vocal["nom"], vocal["adresse"], vocal["guilde"]), ("voice", "Vocal", None, "1"))
		self.assertEqual(self.ancres.libelle(self._ancre("rail-guild", "Un")), "Serveur Un, server")
		# Un serveur fermé : son nom sans les non lus n'est pas connu.
		self.assertRaises(self.ancres.ServeurFerme, self._ancre, "rail-guild", "Deux")

	def test_salon_ouvert_hors_de_la_vue(self):
		self.discord.ouvert = self.discord.montre = "Serveur | Deux"
		self.discord.salon = "120"
		self.assertEqual(self._ancre(), {
			"genre": "channel", "nom": "salon-20", "serveur": "Serveur | Deux", "guilde": "2", "adresse": "/channels/2/120"})

	def test_message_prive(self):
		self.discord.ouvert = self.discord.montre = ""
		self.discord.salon = "900"
		ancre = self._ancre()
		self.assertEqual((ancre["serveur"], ancre["guilde"], ancre["adresse"]), ("", "@me", "/channels/@me/900"))
		self.assertEqual(self.ancres.libelle(ancre), "Personne, direct messages")
		self.discord.ouvert = self.discord.montre = "Serveur Un"
		self.discord.salon = "11"
		self._aller(ancre)
		self.assertEqual((self.discord.ouvert, self.discord.salon), ("", "900"))

	def test_ajouter_puis_retirer(self):
		self.ancres.commandeAncrer(1)
		self.assertEqual(len(self.ancres.charger()), 1)
		self.ancres.commandeAncrer(1)
		self.assertEqual(self.ancres.charger(), [])
		self.assertEqual(self.dits, ["Anchor added: général, Serveur Un", "Anchor removed: général, Serveur Un"])

	def test_salon_renomme_meme_ancre(self):
		ancre = self._ancre()
		self.assertEqual(self.ancres.cle(ancre), self.ancres.cle(dict(ancre, nom="autre nom")))

	def test_fichier_abime_garde_a_cote(self):
		chemin = os.path.join(self.dossier.name, self.ancres.FICHIER)
		with open(chemin, "w", encoding="utf-8") as f:
			f.write("{abîmé")
		self.assertEqual(self.ancres.charger(), [])
		self.assertTrue(os.path.exists(chemin + ".bad"))
		self.ancres.enregistrer([self._ancre(), {"genre": "inconnu"}])
		self.assertEqual(len(self.ancres.charger()), 1)

	def test_ouvrir_un_salon_du_meme_serveur(self):
		self._aller(self._ancre("sidebar-channel", "aide"))
		self.assertEqual((self.discord.actions, self.dits), ([("salon", "aide")], []))

	def test_vocal_jamais_ouvert(self):
		self._aller(self._ancre("sidebar-channel", "Vocal"))
		self.assertEqual((self.discord.actions, self.discord.focus.CurrentName), ([], "Vocal (salon vocal)"))

	def test_vocal_d_un_autre_serveur_garde_le_focus(self):
		durees = []
		document = types.SimpleNamespace(arriveeSansFocus=durees.append, passThrough=False)
		vocal, aide = self._ancre("sidebar-channel", "Vocal"), self._ancre("sidebar-channel", "aide")
		objets = importlib.import_module("appModules._discordPhoenixObjets")
		with unittest.mock.patch.object(objets, "documentPhoenixDuFocus", lambda: document):
			# Déjà sur ce serveur : aucun salon ne s'ouvre, rien à empêcher.
			self._aller(vocal)
			self.assertEqual(durees, [])
			self.discord.ouvert = self.discord.montre = "Serveur | Deux"
			self._aller(vocal)
			self.assertEqual((self.discord.focus.CurrentName, durees), (
				"Vocal (salon vocal)", [self.ancres.SANS_ARRIVEE_TRAJET, self.ancres.SANS_ARRIVEE_ANCRE]))
			# Salon écrit : il s'ouvre, le focus y arrive selon le réglage.
			del durees[:]
			self.discord.ouvert = self.discord.montre = "Serveur | Deux"
			self._aller(aide)
			self.assertEqual((self.discord.actions[-1], durees), (("salon", "aide"), []))
			# Introuvable : l'arrivée redevient normale.
			self._aller(dict(vocal, nom="parti", serveur="Serveur | Deux", guilde="2"))
			self.assertEqual(durees[-1], 0)

	def test_autre_serveur_et_salon_hors_de_la_vue(self):
		ancre = {"genre": "channel", "nom": "salon-25", "serveur": "Serveur | Deux", "guilde": "2", "adresse": "/channels/2/125"}
		self.devant = False
		self._aller(ancre)
		self.assertEqual(self.discord.actions, [("serveur", "Serveur | Deux"), ("salon", "salon-25")])
		self.assertEqual(self.dits, [])

	def test_salon_disparu(self):
		self._aller({"genre": "channel", "nom": "parti", "serveur": "Serveur | Deux", "guilde": "2", "adresse": "/channels/2/9"})
		self.assertEqual(self.discord.actions, [("serveur", "Serveur | Deux")])
		self.assertEqual(self.dits, ["Anchor not found: its category may be collapsed, or it no longer exists"])

	def test_serveur_disparu(self):
		for genre in ("server", "channel"):
			self._aller({"genre": genre, "nom": "x", "serveur": "Serveur Trois", "guilde": "3", "adresse": None})
		self.assertEqual((self.discord.actions, len(self.dits)), ([], 2))

	def test_joueur_parti_ailleurs(self):
		self.ancres.Trajet(1, {"genre": "channel", "nom": "salon-2", "serveur": "Serveur | Deux", "guilde": "2",
			"adresse": "/channels/2/102"}, True).partir()
		self.devant = False
		self._derouler()
		self.assertEqual((self.discord.actions, self.dits), ([("serveur", "Serveur | Deux")], []))

	def test_salon_que_discord_n_ouvre_pas(self):
		self.discord.ouvrir = lambda salon: None
		self._aller(self._ancre("sidebar-channel", "aide"))
		self.assertEqual(self.discord.focus.CurrentName, "aide (salon textuel)")

	def _tour(self, *sens):
		"""Les éléments où le focus arrive, appui après appui."""
		vus = []
		for un in sens:
			self.ancres.commandeVoisine(1, un)
			self._derouler()
			vus.append(self.discord.focus and self.discord.focus.CurrentName)
		return vus

	def test_d_ancre_en_ancre_sur_le_serveur_ouvert(self):
		"""Joueur, 31/12 : q et w restent sur le serveur ouvert, seule la liste des ancres en change."""
		autre = {"genre": "channel", "nom": "salon-2", "serveur": "Serveur | Deux", "guilde": "2", "adresse": "/channels/2/102"}
		serveur = {"genre": "server", "nom": "Serveur | Deux", "serveur": "Serveur | Deux", "guilde": "2", "adresse": None}
		ici = {"genre": "server", "nom": "Serveur Un", "serveur": "Serveur Un", "guilde": "1", "adresse": None}
		self.ancres.enregistrer([autre, serveur, self._ancre(), self._ancre("sidebar-channel", "Vocal"), ici])
		un, vocal, rail = "général (salon textuel)", "Vocal (salon vocal)", "Message non lu, Serveur Un"
		self.assertEqual(self._tour(1, 1, 1, 1, -1), [rail, un, vocal, rail, vocal])
		self.assertEqual((self.discord.actions, self.dits), ([], []))
		# Le joueur change de serveur : ce sont les ancres de celui-là.
		self.discord.ouvert = self.discord.montre = "Serveur | Deux"
		deux, salon = "Message non lu, Serveur | Deux", "salon-2 (salon textuel)"
		self.assertEqual(self._tour(1, 1, 1), [deux, salon, deux])
		self.assertEqual((self.discord.actions, self.dits), ([], []))

	def test_aucune_ancre_sur_ce_serveur(self):
		self.ancres.enregistrer([{"genre": "channel", "nom": "salon-2", "serveur": "Serveur | Deux", "guilde": "2", "adresse": "/channels/2/102"}])
		self.assertEqual((self._tour(1), self.discord.actions, self.dits), ([None], [], ["No anchors on this server"]))

	def test_une_ancre_introuvable_n_arrete_pas_le_tour(self):
		perdue = {"genre": "channel", "nom": "b", "serveur": "Serveur Un", "guilde": "1", "adresse": "/channels/1/99"}
		self.ancres.enregistrer([self._ancre("sidebar-channel", "aide"), perdue, self._ancre()])
		self.assertEqual(self._tour(1, 1, 1), ["aide (salon textuel)", "aide (salon textuel)", "général (salon textuel)"])
		self.assertEqual(len(self.dits), 1)

	def test_serveur_avec_un_appel_vocal(self):
		"""Relevé du 31/12 au soir : « NOM, Appel vocal actif » dans la liste, l'ancre était enregistrée sans son serveur."""
		a = self.ancres
		self.assertEqual(a.nomDuServeurOuvert("Messages non lus, Mon | Serveur, Appel vocal actif", "#aide | Mon | Serveur - Discord"), "Mon | Serveur")
		self.assertEqual(a.rangDuServeur(["Mon Un", "Un, Appel vocal actif"], "Un"), 1)
		self.assertFalse(a.porteLeNom("Un autre", "Un"))
		# Les ancres déjà enregistrées ainsi retrouvent leur serveur ; celles d'un autre ne changent pas.
		ailleurs = {"genre": "voice", "nom": "x", "serveur": "Serveur | Deux", "guilde": "2", "adresse": None}
		a.enregistrer([dict(self._ancre(), serveur=""), ailleurs])
		self._tour(1)
		self.assertEqual([ancre["serveur"] for ancre in a.charger()], ["Serveur Un", "Serveur | Deux"])

	def test_nom_de_serveur_pas_corrige_pendant_un_changement(self):
		self.ancres.enregistrer([self._ancre()])
		# Le titre et le serveur choisi sont les nouveaux, la liste montre encore les salons d'avant.
		self.discord.ouvert, self.discord.attente = "Serveur | Deux", 50
		racine = self.discord.racine()
		racine.CurrentName = "#salon-0 | Serveur | Deux - Discord"
		self.discord.racine = lambda: racine
		_ancres, lieu = self.ancres._ancresEtLieu(1, self.ancres.charger())
		self.assertEqual((lieu, self.ancres.charger()[0]["serveur"]), (("Serveur | Deux", "1"), "Serveur Un"))

	def test_ancre_qui_a_deja_le_focus_est_dite(self):
		self.ancres.enregistrer([self._ancre()])
		self.objet.UIAElement = types.SimpleNamespace(CurrentName="général (salon textuel)")
		self.ancres.commandeVoisine(1, 1)
		self.assertEqual((self.dits, self.discord.focus), (["général, Serveur Un"], None))

	def test_aucune_ancre(self):
		self.ancres.commandeVoisine(1, 1)
		self.ancres.commandeListe(1)
		self.assertEqual(self.dits, ["No anchors on this server", "No anchors saved"])

	def test_ordre_de_la_boite(self):
		def ancre(genre, nom, serveur, guilde):
			return {"genre": genre, "nom": nom, "serveur": serveur, "guilde": guilde, "adresse": None}
		ancres = [ancre("channel", "b", "Autre", "3"), ancre("channel", "z", "Ici", "1"), ancre("server", "Autre", "Autre", "3"),
			ancre("channel", "a", "Ici", "1")]
		self.assertEqual([a["nom"] for a in self.ancres.rangees(ancres, "Ici", "1")], ["a", "z", "Autre", "b"])

	def test_arborescence_de_la_boite(self):
		"""Joueur, 31/12 : le serveur, et ses salons dessous."""
		a = self.ancres
		def ancre(genre, nom, serveur, guilde):
			return {"genre": genre, "nom": nom, "serveur": serveur, "guilde": guilde, "adresse": None}
		ancres = [ancre("voice", "z", "Ici", "1"), ancre("server", "Autre", "Autre", None), ancre("channel", "b", "Autre", "3"),
			ancre("channel", "a", "Ici", "1"), ancre("channel", "Personne", "", "@me"), ancre("channel", "c", "", "7"),
			ancre("channel", "d", "", "3")]
		vu = [(a.libelleDeBranche(tete, marque), [a.libelleDeFeuille(s) for s in salons]) for tete, marque, salons in
			a.branches(ancres, "Ici", "1")]
		self.assertEqual(vu[0], ("Ici", ["a", "z, voice channel"]))
		self.assertEqual(sorted(vu[1:]), [("Autre, anchored server", ["b", "d"]), ("Direct messages", ["Personne"]), ("Unknown server", ["c"])])
		# Le nom du serveur passe aux salons qui ne l'avaient pas, sans toucher aux ancres données.
		autre = next(b for b in a.branches(ancres, "Ici", "1") if b[1])
		self.assertEqual(([s["serveur"] for s in autre[2]], ancres[-1]["serveur"]), (["Autre", "Autre"], ""))

	def test_entree_sur_un_serveur_pas_marque(self):
		autre = {"genre": "channel", "nom": "salon-2", "serveur": "Serveur | Deux", "guilde": "2", "adresse": "/channels/2/102"}
		prive = {"genre": "channel", "nom": "Personne", "serveur": "", "guilde": "@me", "adresse": "/channels/@me/900"}
		for tete, marque, _salons in self.ancres.branches([autre, prive], "Serveur Un", "1"):
			self.assertFalse(marque)
			self._aller(tete)
		self.assertEqual((sorted(self.discord.actions), self.dits), ([("serveur", ""), ("serveur", "Serveur | Deux")], []))

	def test_boite_toujours_regroupee_par_serveur(self):
		"""Joueur, 31/12. Nom du serveur manquant, changé, absent du numéro, ou le même pour deux serveurs ; messages privés."""
		def ancre(nom, serveur, guilde, genre="channel"):
			return {"genre": genre, "nom": nom, "serveur": serveur, "guilde": guilde, "adresse": None}
		ancres = [
			ancre("a", "Même", "1"), ancre("b", "Même", "2"), ancre("c", "Même", "1"), ancre("d", "Même", "2"),
			ancre("e", "", "3"), ancre("f", "Zoo", "3"), ancre("g", "Avant", "4"), ancre("h", "Après", "4"), ancre("i", "Bar", "5"),
			ancre("j", "", "@me"), ancre("k", "", "6"), ancre("l", "", "@me"), ancre("m", "", "6"),
			ancre("Zoo", "Zoo", None, "server")]
		for ouvert in ((None, None), ("Même", "2"), ("Zoo", "3"), ("", "@me")):
			for liste in (ancres, ancres[::-1], ancres[7:] + ancres[:7]):
				groupes = [a["guilde"] or "3" for a in self.ancres.rangees(liste, *ouvert)]
				suite = [g for rang, g in enumerate(groupes) if rang == 0 or groupes[rang - 1] != g]
				self.assertEqual(sorted(suite), ["1", "2", "3", "4", "5", "6", "@me"])
				if ouvert[1]:
					self.assertEqual(suite[0], ouvert[1])

	def test_noms(self):
		a = self.ancres
		self.assertEqual(a.nomDuSalon("non lu, général (salon textuel)", ["Salon textuel", "général"]), "général")
		self.assertEqual(a.nomDuSalon("雑談（テキストチャンネル）", ["テキスト", "雑談"]), "雑談")
		self.assertEqual(a.nomDuSalon("Personne", []), "Personne")
		# « Un » n'est pas « Quelqu'Un » collé, et le nom exact passe avant celui qui finit pareil.
		self.assertFalse(a.porteLeNom("ServeurUn", "Un"))
		self.assertEqual(a.rangDuServeur(["Message non lu, Mon, Un", "2\xa0mentions, Un"], "Un"), 1)
		self.assertIsNone(a.rangDuServeur(["Deux"], "Un"))

	def test_touches_sans_le_reglage(self):
		partie = object.__new__(phoenix.PartiePhoenix)
		focus = types.SimpleNamespace(windowClassName="Zed::Window", windowHandle=1)
		appels = []
		with unittest.mock.patch.object(phoenix.api, "getFocusObject", lambda: focus), \
			unittest.mock.patch.object(phoenix.ui, "message", self.dits.append), \
			unittest.mock.patch.object(phoenix, "_discordRepondOuLeDit", lambda obj: True), \
			unittest.mock.patch.object(self.ancres, "commandeVoisine", lambda *a: appels.append(a)):
			with unittest.mock.patch.object(phoenix, "reglage", lambda cle: False):
				partie.script_ancreSuivante(None)
			self.assertEqual((appels, len(self.dits)), ([], 1))
			with unittest.mock.patch.object(phoenix, "reglage", lambda cle: True):
				partie.script_ancreSuivante(None)
				partie.script_ancrePrecedente(None)
			self.assertEqual(appels, [(1, 1), (1, -1)])


if __name__ == "__main__":
	unittest.main()

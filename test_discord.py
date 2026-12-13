# -*- coding: utf-8 -*-
"""Essais de la logique de l'extension, avec de faux modules NVDA."""

import builtins
import enum
import importlib.util
import os
import sys
import tempfile
import types
import unittest

Role = enum.Enum("Role", "MENU POPUPMENU MENUITEM CHECKMENUITEM RADIOMENUITEM SLIDER STATICTEXT GROUPING DOCUMENT BUTTON TOGGLEBUTTON TREEVIEW SECTION GRAPHIC")


def _module(nom, **contenu):
	module = types.ModuleType(nom)
	module.__dict__.update(contenu)
	sys.modules[nom] = module


class _Base:
	def terminate(self):
		pass


ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "boite a outils", "nvda"))
import construire_extension  # noqa: E402

# Les essais parlent français : _() lit la traduction française, comme NVDA le fera.
FRANCAIS = construire_extension.lire_po(os.path.join(ICI, "extension", "locale", "fr", "LC_MESSAGES", "nvda.po"))


def _initTranslation():
	builtins._ = lambda texte: FRANCAIS.get(texte, texte)


_module("addonHandler", initTranslation=_initTranslation, getCodeAddon=lambda: None)
_module("api")


class FieldCommand:
	def __init__(self, command, field):
		self.command, self.field = command, field


_module("textInfos", FieldCommand=FieldCommand)
_module("core", callLater=lambda delai, fonction: fonction())
signales = []
_module("browseMode", reportPassThrough=signales.append)
_module("appModuleHandler", AppModule=_Base)
_module("controlTypes", Role=Role, OutputReason=enum.Enum("OutputReason", "FOCUS CARET"))
_module("globalVars", appArgs=types.SimpleNamespace(configPath=tempfile.mkdtemp(prefix="essai-discord-"), secure=False))
_module("config", conf=types.SimpleNamespace(spec={}))
_module("globalPluginHandler", GlobalPlugin=_Base)
dits = []
_module("ui", message=dits.append)
_module("logHandler", log=types.SimpleNamespace(debug=lambda *a, **k: None, debugWarning=lambda *a, **k: None))
_module("NVDAObjects", NVDAObject=_Base)
_module("scriptHandler", script=lambda **kw: (lambda f: f))

def _charger(nom, *chemin):
	spec = importlib.util.spec_from_file_location(nom, os.path.join(ICI, "extension", *chemin))
	module = importlib.util.module_from_spec(spec)
	spec.loader.exec_module(module)
	return module


discord = _charger("discordAppAccess", "appModules", "discord.py")
maj = _charger("discordAppAccessUpdate", "globalPlugins", "discordAppAccessUpdate.py")


class Faux:
	def __init__(self, role, name="", children=(), parent=None):
		self.role, self.name, self.children, self.parent = role, name, list(children), parent


class Essais(unittest.TestCase):
	def test_ajoute_seulement_les_textes_absents(self):
		self.assertEqual(discord.completer("Volume", ["volume", "80 %"]), "Volume, 80 %")

	def test_nom_vide(self):
		self.assertEqual(discord.completer(None, ["Profil"]), "Profil")

	def test_textes_imbriques(self):
		obj = Faux(Role.MENUITEM, children=[
			Faux(Role.GROUPING, children=[Faux(Role.STATICTEXT, "Rôles")]),
			Faux(Role.STATICTEXT, "3"),
		])
		self.assertEqual(discord.textesInternes(obj), ["Rôles", "3"])

	def test_surcouche_sur_les_elements_de_menu_seulement(self):
		module = discord.AppModule()
		for role, attendu in ((Role.MENUITEM, [discord.ElementDeMenu]), (Role.SLIDER, [discord.CurseurDeMenu, discord.ElementDeMenu]), (Role.GROUPING, [])):
			classes = []
			module.chooseNVDAObjectOverlayClasses(Faux(role), classes)
			self.assertEqual(classes, attendu)

	def test_rapport_contient_tout_le_menu(self):
		premier = Faux(Role.MENUITEM, "Profil")
		menu = Faux(Role.MENU, "Actions", [premier, Faux(Role.MENUITEM, "Mentionner")])
		texte = discord.texteDuRapport(premier, [menu])
		self.assertIn("nom='Mentionner'", texte)

	def test_menu_force_le_mode_formulaire(self):
		document = types.SimpleNamespace(passThrough=False)
		item = Faux(Role.MENUITEM, "Statut")
		item.treeInterceptor = document
		suite = []
		signales.clear()
		discord.AppModule().event_gainFocus(item, lambda: suite.append(1))
		self.assertEqual((document.passThrough, signales, suite), (True, [document], [1]))

	def _option(self, place):
		item = Faux(Role.MENUITEM, "Volume")
		item.treeInterceptor, item.location, item.appels = None, place, 0

		def setFocus():
			item.appels += 1

		item.setFocus = setFocus
		return item

	def test_retour_dans_le_menu_quand_le_focus_tombe_sur_la_page(self):
		module, item = discord.AppModule(), self._option((1, 1, 100, 20))
		module.event_gainFocus(item, lambda: None)
		module.event_gainFocus(Faux(Role.DOCUMENT), lambda: None)
		module.event_gainFocus(Faux(Role.DOCUMENT), lambda: None)
		self.assertEqual(item.appels, 1)

	def test_pas_de_retour_si_le_menu_est_ferme(self):
		module, item = discord.AppModule(), self._option(None)
		module.event_gainFocus(item, lambda: None)
		module.event_gainFocus(Faux(Role.DOCUMENT), lambda: None)
		self.assertEqual(item.appels, 0)

	def test_bas_sur_le_volume_rend_la_fleche_au_menu(self):
		suite = []
		curseur = discord.CurseurDeMenu()
		curseur.appModule = discord.AppModule()
		menu = Faux(Role.MENU, "Actions")
		menu.treeInterceptor = None
		menu.setFocus = lambda: suite.append("menu")
		discord.api.getFocusAncestors = lambda: [menu]
		discord.api.getFocusObject = lambda: menu
		curseur.script_optionSuivante(types.SimpleNamespace(send=lambda: suite.append("flèche")))
		self.assertEqual((suite, dits[-1]), (["menu", "flèche"], "Menu, refais la flèche"))
		lus = []
		curseur.appModule.event_gainFocus(menu, lambda: lus.append(1))
		self.assertEqual(lus, [])

	def test_nom_dit_quand_le_focus_saute_sur_un_menu_sans_nom(self):
		module, lus = discord.AppModule(), []
		item = Faux(Role.MENUITEM, "Rôles")
		item.treeInterceptor, item.states = None, [types.SimpleNamespace(name="HASPOPUP")]
		module.event_gainFocus(item, lambda: lus.append("item"))
		for _ in range(2):
			module.event_gainFocus(Faux(Role.POPUPMENU, ""), lambda: lus.append("menu"))
		self.assertEqual((lus, dits[-2:]), (["item"], ["Rôles, sous-menu"] * 2))
		simple = Faux(Role.MENUITEM, "Muet")
		simple.treeInterceptor = None
		module.event_gainFocus(simple, lambda: None)
		module.event_gainFocus(Faux(Role.POPUPMENU, ""), lambda: None)
		self.assertEqual(dits[-1], "Muet")

	def test_bouton_sans_nom_prend_la_phrase_invisible_qui_suit(self):
		phrase = Faux(Role.GROUPING, children=[Faux(Role.STATICTEXT, "Partage ton écran")])
		phrase.IA2Attributes = {"class": "hiddenVisually_FX8kaC"}
		bouton = Faux(Role.BUTTON)
		bouton.next = phrase
		self.assertEqual(discord.etiquetteCachee(bouton), "Partage ton écran")
		phrase.IA2Attributes = {"class": "wrapper"}
		self.assertIsNone(discord.etiquetteCachee(bouton))
		phrase.IA2Attributes = {"class": "hiddenVisually_FX8kaC"}
		bouton.next, bouton.parent = None, Faux(Role.GROUPING, children=[bouton, phrase])
		self.assertEqual(discord.etiquetteCachee(bouton), "Partage ton écran")

	def test_phrase_ecrite_dans_le_bouton_vide_seulement(self):
		def bouton(texte, **champ):
			champ.setdefault("role", Role.BUTTON)
			return [FieldCommand("controlStart", champ), texte, FieldCommand("controlEnd", None)]

		def textes(champs):
			return [m for m in champs if isinstance(m, str)]

		champs = bouton(" ", role=Role.TOGGLEBUTTON) + bouton("Déconnecter") + bouton(" ", name="Krisp")
		self.assertEqual(textes(discord.nommerBoutons(champs, lambda c: "Caméra non disponible")),
			["Caméra non disponible", "Déconnecter", " "])
		self.assertEqual(textes(discord.nommerBoutons(bouton(" "), lambda c: None)), [" "])

	def _serveurs(self):
		def faux(role, classe="", enfants=(), etats=()):
			obj = Faux(role, children=enfants)
			obj.IA2Attributes = {"class": classe}
			obj.states = [types.SimpleNamespace(name=e) for e in etats]
			for enfant in obj.children:
				enfant.parent = obj
			return obj

		serveur = faux(Role.SECTION, "wrapper_x", etats=["FOCUSABLE"])
		infobulle = faux(Role.GRAPHIC, etats=["FOCUSABLE"])
		cache = faux(Role.GROUPING, "hiddenVisually_x", [infobulle])
		entree = faux(Role.GROUPING, "listItem_x", [cache, serveur])
		liste = faux(Role.TREEVIEW, "tree_x", [entree], ["FOCUSABLE"])
		return liste, serveur, infobulle

	def _tampon(self):
		class Base:
			passThrough = False
			_selection = None

			def shouldPassThrough(self, obj, reason=None):
				return False

			def _get_selection(self):
				return self._selection

			def _set_selection(self, info):
				self._selection = info

		return discord.completerTampon(Base, object)()

	def test_mode_formulaire_tant_que_le_focus_est_dans_les_serveurs(self):
		liste, serveur, _ = self._serveurs()
		tampon, raison = self._tampon(), discord.controlTypes.OutputReason
		self.assertTrue(tampon.shouldPassThrough(serveur, reason=raison.FOCUS))
		self.assertFalse(tampon.shouldPassThrough(serveur, reason=raison.CARET))
		self.assertFalse(tampon.shouldPassThrough(Faux(Role.BUTTON), reason=raison.FOCUS))

	def test_curseur_qui_arrive_dans_les_serveurs(self):
		liste, serveur, infobulle = self._serveurs()
		appels = []
		serveur.setFocus = lambda: appels.append(1)
		dehors = types.SimpleNamespace(NVDAObjectAtStart=Faux(Role.BUTTON))
		dedans = types.SimpleNamespace(NVDAObjectAtStart=infobulle)
		tampon = self._tampon()
		# Au chargement du document, rien ne bouge.
		tampon._set_selection(dedans)
		self.assertEqual((appels, tampon.passThrough), ([], False))
		tampon._set_selection(dehors)
		tampon._set_selection(dedans)
		self.assertEqual((appels, tampon.passThrough, signales[-1]), ([1], True, tampon))
		# Revenu en navigation (NVDA+espace) sans quitter la liste : on ne le reprend pas.
		tampon.passThrough = False
		tampon._set_selection(dedans)
		self.assertEqual((appels, tampon.passThrough), ([1], False))

	def test_versions_comparees_en_nombres(self):
		self.assertTrue(maj.plusRecente("v1.10.0", "1.9.3"))
		self.assertTrue(maj.plusRecente("1.1", "1.0.0"))
		self.assertFalse(maj.plusRecente("v1.0", "1.0.0"))
		self.assertFalse(maj.plusRecente("dernière", "1.0.0"))

	def test_seul_un_fichier_du_depot_est_telecharge(self):
		bon = "https://github.com/Naxedim/DiscordAppAccess/releases/download/v1.1.0/discordAppAccess-1.1.0.nvda-addon"
		autre = "https://exemple.org/discordAppAccess-1.1.0.nvda-addon"
		self.assertEqual(maj.fichierDeLaVersion({"assets": [{"browser_download_url": autre}, {"browser_download_url": bon}]}), bon)
		self.assertIsNone(maj.fichierDeLaVersion({"assets": [{"browser_download_url": autre}]}))

	def test_une_recherche_par_jour(self):
		jour = maj.JOUR
		self.assertTrue(maj.doitChercher(10 * jour, 0, 0))
		self.assertFalse(maj.doitChercher(10 * jour, 10 * jour - 3600, 0))
		self.assertTrue(maj.doitChercher(10 * jour, 9 * jour, 0))
		# Horloge reculée : on ne reste pas bloqué.
		self.assertTrue(maj.doitChercher(10 * jour, 20 * jour, 0))

	def test_report_de_sept_jours(self):
		maintenant = 100 * maj.JOUR
		report = maj.apresLaReponse(maj.SEPT_JOURS, maintenant)
		self.assertEqual(report, maintenant + 7 * maj.JOUR)
		self.assertFalse(maj.doitChercher(maintenant + 6 * maj.JOUR, 0, report))
		self.assertTrue(maj.doitChercher(maintenant + 7 * maj.JOUR, 0, report))
		# « Demain » ne reporte pas : la recherche du lendemain repose la question.
		self.assertIsNone(maj.apresLaReponse(maj.DEMAIN, maintenant))
		self.assertIsNone(maj.apresLaReponse(maj.INSTALLER, maintenant))

	def test_boutons_traduits_en_francais(self):
		self.assertEqual(FRANCAIS["Remind me in &7 days"], "Me le rappeler dans &7 jours")

	def test_installation_par_le_store_reconnue(self):
		self.assertFalse(maj.installeeParLeStore("discordAppAccess"))

	def test_arbre_limite(self):
		menu = Faux(Role.MENU, children=[Faux(Role.MENUITEM, "x") for _ in range(1000)])
		self.assertLessEqual(len(discord.arbre(menu)), discord.ELEMENTS_MAX)


if __name__ == "__main__":
	unittest.main()

# -*- coding: utf-8 -*-
"""Essais de la logique de l'extension, avec de faux modules NVDA."""

import enum
import importlib.util
import os
import sys
import types
import unittest

Role = enum.Enum("Role", "MENU POPUPMENU MENUITEM CHECKMENUITEM RADIOMENUITEM SLIDER STATICTEXT GROUPING DOCUMENT BUTTON TOGGLEBUTTON")


def _module(nom, **contenu):
	module = types.ModuleType(nom)
	module.__dict__.update(contenu)
	sys.modules[nom] = module


class _Base:
	def terminate(self):
		pass


_module("api")


class FieldCommand:
	def __init__(self, command, field):
		self.command, self.field = command, field


_module("textInfos", FieldCommand=FieldCommand)
_module("core", callLater=lambda delai, fonction: fonction())
signales = []
_module("browseMode", reportPassThrough=signales.append)
_module("appModuleHandler", AppModule=_Base)
_module("controlTypes", Role=Role)
_module("globalVars")
dits = []
_module("ui", message=dits.append)
_module("logHandler", log=types.SimpleNamespace(debug=lambda *a, **k: None, debugWarning=lambda *a, **k: None))
_module("NVDAObjects", NVDAObject=_Base)
_module("scriptHandler", script=lambda **kw: (lambda f: f))

chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extension", "appModules", "discord.py")
spec = importlib.util.spec_from_file_location("discordAccess", chemin)
discord = importlib.util.module_from_spec(spec)
spec.loader.exec_module(discord)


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

	def test_arbre_limite(self):
		menu = Faux(Role.MENU, children=[Faux(Role.MENUITEM, "x") for _ in range(1000)])
		self.assertLessEqual(len(discord.arbre(menu)), discord.ELEMENTS_MAX)


if __name__ == "__main__":
	unittest.main()

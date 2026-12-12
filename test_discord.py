# -*- coding: utf-8 -*-
"""Essais de la logique de l'extension, avec de faux modules NVDA."""

import enum
import importlib.util
import os
import sys
import types
import unittest

Role = enum.Enum("Role", "MENU POPUPMENU MENUITEM CHECKMENUITEM RADIOMENUITEM SLIDER STATICTEXT GROUPING DOCUMENT")


def _module(nom, **contenu):
	module = types.ModuleType(nom)
	module.__dict__.update(contenu)
	sys.modules[nom] = module


class _Base:
	def terminate(self):
		pass


_module("api")
inscrits = []
_module("inputCore", decide_executeGesture=types.SimpleNamespace(register=inscrits.append, unregister=inscrits.remove))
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

	def test_bas_sur_le_volume_passe_a_l_option_suivante(self):
		appels = []
		curseur = discord.CurseurDeMenu()
		curseur.role, curseur.name, curseur.children = Role.SLIDER, "Volume", []
		premier = Faux(Role.MENUITEM, "Profil")
		suivant = Faux(Role.MENUITEM, "Couper le micro")
		premier.setFocus = lambda: appels.append("premier")
		suivant.setFocus = lambda: appels.append("suivant")
		menu = Faux(Role.MENU, children=[premier, Faux(Role.GROUPING, children=[curseur]), suivant])
		discord.api.getFocusAncestors = lambda: [menu]
		curseur.script_optionSuivante(None)
		curseur.script_optionPrecedente(None)
		self.assertEqual(appels, ["suivant", "premier"])

	def test_reconnait_le_volume_meme_si_l_objet_differe(self):
		options = [Faux(Role.MENUITEM, "Profil"), Faux(Role.SLIDER, "Volume")]
		self.assertEqual(discord.rangDe(Faux(Role.SLIDER, "Volume"), options), 1)
		options[0].IA2UniqueID, options[1].IA2UniqueID = -1, -2
		autre = Faux(Role.SLIDER, "Volume 80 %")
		autre.IA2UniqueID = -2
		self.assertEqual(discord.rangDe(autre, options), 1)

	def test_nom_dit_quand_le_focus_saute_sur_le_sous_menu(self):
		module, lus = discord.AppModule(), []
		item = Faux(Role.MENUITEM, "Rôles")
		item.treeInterceptor = None
		module.event_gainFocus(item, lambda: lus.append("item"))
		module.event_gainFocus(Faux(Role.POPUPMENU, ""), lambda: lus.append("menu"))
		self.assertEqual((lus, dits[-1]), (["item"], "Rôles, sous-menu"))
		module.event_gainFocus(Faux(Role.POPUPMENU, ""), lambda: lus.append("menu"))
		self.assertEqual(lus, ["item", "menu"])

	def test_volume_range_dans_une_option(self):
		haut, boite, bas = Faux(Role.MENUITEM, "Muet"), Faux(Role.MENUITEM, "Boîte"), Faux(Role.MENUITEM, "Rôles")
		curseur = Faux(Role.SLIDER, "Volume", parent=boite)
		self.assertIs(discord.voisineDuVolume(curseur, [haut, boite, bas], 1, None), bas)

	def test_volume_absent_de_la_liste(self):
		haut, bas = Faux(Role.MENUITEM, "Muet"), Faux(Role.MENUITEM, "Rôles")
		curseur = Faux(Role.SLIDER, "Volume")
		self.assertIs(discord.voisineDuVolume(curseur, [haut, bas], 1, haut), bas)
		self.assertIs(discord.voisineDuVolume(curseur, [haut, bas], -1, haut), haut)
		self.assertIsNone(discord.voisineDuVolume(curseur, [haut, bas], 1, None))

	def test_touche_notee_sans_etre_bloquee(self):
		module, notes = discord.AppModule(), []
		item = Faux(Role.MENUITEM, "Muet")
		item.appModule = module
		discord.api.getFocusObject = lambda: item
		ancien, discord.tracer = discord.tracer, notes.append
		try:
			self.assertTrue(module.noterTouche(types.SimpleNamespace(mainKeyName="downArrow")))
			self.assertTrue(module.noterTouche(types.SimpleNamespace(mainKeyName="a")))
		finally:
			discord.tracer = ancien
		self.assertEqual(notes, ["touche downArrow sur 'Muet'"])
		module.terminate()
		self.assertNotIn(module.noterTouche, inscrits)

	def test_arbre_limite(self):
		menu = Faux(Role.MENU, children=[Faux(Role.MENUITEM, "x") for _ in range(1000)])
		self.assertLessEqual(len(discord.arbre(menu)), discord.ELEMENTS_MAX)


if __name__ == "__main__":
	unittest.main()

# -*- coding: utf-8 -*-
"""Essais de la logique de l'extension, avec de faux modules NVDA."""

import builtins
import collections
import enum
import json
import importlib.util
import os
import re
import shutil
import sys
import tempfile
import time
import types
import unittest
import unittest.mock

Role = enum.Enum("Role", "MENU POPUPMENU MENUITEM CHECKMENUITEM RADIOMENUITEM SLIDER STATICTEXT GROUPING DOCUMENT BUTTON TOGGLEBUTTON TREEVIEW SECTION GRAPHIC CHECKBOX WINDOW DIALOG PANE LIST")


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
FRANCAIS = construire_extension.lire_po(os.path.join(ICI, "addon", "locale", "fr", "LC_MESSAGES", "nvda.po"))


def _initTranslation():
	builtins._ = lambda texte: FRANCAIS.get(texte, texte)


_module("addonHandler", initTranslation=_initTranslation, getCodeAddon=lambda: None)
_module("api")


class FieldCommand:
	def __init__(self, command, field):
		self.command, self.field = command, field


_module("textInfos", FieldCommand=FieldCommand)
_module("core", callLater=lambda delai, fonction, *arguments: fonction(*arguments))
signales = []
_module("browseMode", reportPassThrough=signales.append)
_module("appModuleHandler", AppModule=_Base)
_module("controlTypes", Role=Role, State=enum.Enum("State", "FOCUSABLE"), OutputReason=enum.Enum("OutputReason", "FOCUS CARET"))
_module("globalVars", appArgs=types.SimpleNamespace(configPath=tempfile.mkdtemp(prefix="essai-discord-"), secure=False))
_module("config", conf=types.SimpleNamespace(spec={}))
_module("globalPluginHandler", GlobalPlugin=_Base)
dits = []
_module("ui", message=dits.append)
_rien = lambda *a, **k: None
_module("logHandler", log=types.SimpleNamespace(debug=_rien, debugWarning=_rien, info=_rien, warning=_rien, error=_rien))
_module("appModules", __path__=[os.path.join(ICI, "addon", "appModules")])
_module("NVDAObjects", NVDAObject=_Base)


def _script(**reglages):
	"""Comme script() de NVDA : la description, la catégorie et les touches restent sur la commande."""
	def poser(commande):
		commande.reglages = reglages
		return commande
	return poser


_module("scriptHandler", getLastScriptRepeatCount=lambda: 0, script=_script)

def _charger(nom, *chemin):
	spec = importlib.util.spec_from_file_location(nom, os.path.join(ICI, "addon", *chemin))
	module = importlib.util.module_from_spec(spec)
	spec.loader.exec_module(module)
	return module


discord = _charger("discordAppAccess", "appModules", "discord.py")
ancien = discord.ancien
maj = _charger("discordAppAccessUpdate", "globalPlugins", "discordAppAccessUpdate.py")


class Faux:
	def __init__(self, role, name="", children=(), parent=None):
		self.role, self.name, self.children, self.parent = role, name, list(children), parent


class SalonDeLAncien(unittest.TestCase):
	"""Changement de salon dans l'ancien Discord : focus dans le champ, pas sur la liste des membres (joueur, 26/12)."""

	def setUp(self):
		self.module = sys.modules["appModules._discordAncienSalon"]
		self.attente, self.fait, self.titre = [], [], "#salon-1 | Serveur"
		nom = collections.namedtuple("Nom", "name")
		self.nom = nom
		# Comme dans le vrai Discord : la recherche du serveur, avant le champ, a aussi plusieurs lignes (joueur, 27/12).
		self.recherche = types.SimpleNamespace(role=nom("COMBOBOX"), states={nom("FOCUSABLE"), nom("MULTILINE")},
			setFocus=lambda: self.fait.append("recherche"))
		self.champ = types.SimpleNamespace(role=nom("EDITABLETEXT"), states={nom("MULTILINE")},
			setFocus=lambda: self.fait.append("champ"))
		self.edits = [self.recherche, self.champ]
		self.tampon = types.SimpleNamespace(derniereTouche=0, passThrough=False,
			_iterNodesByType=lambda genre, *a: [types.SimpleNamespace(obj=o) for o in self.edits])
		self.salon = type("S", (self.module.ChangementDeSalon,), {
			"_lireLeDernierMessage": lambda s, tampon: self.fait.append("dernier message")})()
		for cible, attribut, faux in (
			(self.module.core, "callLater", lambda delai, f, *a: self.attente.append((delai, f, a))),
			(self.module.api, "getFocusObject", lambda: self.focus),
			(self.module, "titreDuSalon", lambda obj: self.titre),
		):
			remplace = unittest.mock.patch.object(cible, attribut, faux, create=True)
			remplace.start()
			self.addCleanup(remplace.stop)
		self._focus("EDITABLETEXT")
		self._attendre()

	def _focus(self, role):
		self.focus = types.SimpleNamespace(role=self.nom(role), treeInterceptor=self.tampon, windowClassName="Chrome")
		self.salon.suivreLeSalon(self.focus)

	def _attendre(self):
		tours = 0
		while self.attente:
			_delai, fonction, arguments = self.attente.pop(0)
			fonction(*arguments)
			tours += 1
		return tours

	def test_membres_apres_un_changement_de_salon(self):
		self.titre = "#salon-2 | Serveur"
		self._focus("SECTION")
		self._attendre()
		self.assertEqual(self.fait, ["champ"])

	def test_membres_dans_le_meme_salon_on_n_y_touche_pas(self):
		self._focus("SECTION")
		self._attendre()
		self.assertEqual(self.fait, [])

	def _choisir(self, arrivee, messages=True):
		config = sys.modules["config"]
		self.addCleanup(setattr, config, "conf", config.conf)
		config.conf = {"discordAppAccess": {"channelFocus": arrivee}}
		remplace = unittest.mock.patch.object(self.module, "dernierMessage", lambda tampon: messages or None)
		remplace.start()
		self.addCleanup(remplace.stop)

	def test_arrivee_sur_le_dernier_message(self):
		self._choisir("message")
		self.titre = "#salon-2 | Serveur"
		self._focus("SECTION")
		self.assertEqual(self._attendre(), self.module.ESSAIS_DU_MESSAGE)
		# Discord met lui-même le focus dans le champ (message privé) : le dernier message aussi.
		self.titre = "@ami"
		self._champFocalise()
		self._attendre()
		self.assertEqual(self.fait, ["dernier message"] * 2)
		# Même salon : Tab vers le champ, on n'y touche pas.
		self._champFocalise()
		self._attendre()
		self.assertEqual(len(self.fait), 2)

	def test_arrivee_laissee_a_discord(self):
		self._choisir("discord")
		self.titre = "#salon-2 | Serveur"
		self._focus("SECTION")
		self._attendre()
		self.assertEqual((self.fait, self.salon._titreNote), ([], self.titre))

	def test_titre_qui_suit_le_focus(self):
		self._focus("SECTION")
		_delai, fonction, arguments = self.attente.pop(0)
		fonction(*arguments)
		self.titre = "#salon-2 | Serveur"
		self._attendre()
		self.assertEqual(self.fait, ["champ"])

	def test_salon_sans_champ_dernier_message(self):
		self.edits, self.titre = [self.recherche], "#salon-2 | Serveur"
		self._focus("DOCUMENT")
		self.assertEqual(self._attendre(), self.module.ESSAIS)
		self.assertEqual(self.fait, ["dernier message"])

	def test_une_touche_ou_un_autre_focus_arrete(self):
		self.titre = "#salon-2 | Serveur"
		self._focus("SECTION")
		self.tampon.derniereTouche = float("inf")
		self._attendre()
		self.tampon.derniereTouche, self.titre = 0, "#salon-3 | Serveur"
		self._focus("SECTION")
		self._focus("BUTTON")
		self._attendre()
		self.assertEqual(self.fait, [])

	def test_salon_change_juste_avant_que_le_titre_soit_retenu(self):
		# Journal du 27/12 : Ctrl+7 une seconde après le salon d'avant. Le titre, retenu en retard, était déjà le nouveau :
		# le focus restait sur les membres.
		self._focus("EDITABLETEXT")
		self.tampon.titreALaTouche, self.titre = self.titre, "#salon-2 | Serveur"
		self._attendre()
		self._focus("SECTION")
		self._attendre()
		self.assertEqual(self.fait, ["champ"])

	def test_aller_aux_membres_apres_une_touche_dans_le_nouveau_salon(self):
		# Salon ouvert par Discord dans le champ, puis F6 vers les membres avant la fin de la seconde : rien à reprendre.
		self.titre = "#salon-2 | Serveur"
		self._focus("EDITABLETEXT")
		self.tampon.titreALaTouche = self.titre
		self._focus("SECTION")
		self._attendre()
		self.assertEqual(self.fait, [])

	def _formulaire(self, obj):
		"""Ce que fait NVDA quand obj reçoit le focus : le mode formulaire est-il mis ?"""
		class Base:
			def shouldPassThrough(self, obj, reason=None):
				return True
		tampon = ancien.completerTampon(Base, object)()
		tampon.__dict__.update(vars(self.tampon))
		return tampon.shouldPassThrough(obj, reason=ancien.controlTypes.OutputReason.FOCUS)

	def _champFocalise(self):
		"""Discord met lui-même le focus dans le champ (message privé)."""
		self.focus = types.SimpleNamespace(role=self.nom("EDITABLETEXT"), states={self.nom("MULTILINE")},
			treeInterceptor=self.tampon, windowClassName="Chrome")
		self.salon.suivreLeSalon(self.focus)

	def _curseur(self, *absent):
		"""La page de NVDA, où le champ n'est pas encore pendant len(absent) essais ; rend les places du curseur."""
		absent, places = list(absent), []

		def makeTextInfo(obj):
			if absent:
				raise LookupError(absent.pop())
			return types.SimpleNamespace(collapse=lambda: None, compareEndPoints=lambda autre, comment: 1)
		self.tampon.makeTextInfo, self.tampon.selection = makeTextInfo, None
		self.tampon._set_selection = lambda info, reason: places.append(reason.name)
		return places

	def test_mode_navigation_garde_dans_le_champ(self):
		# Joueur, 27/12 : pas de mode formulaire au changement de salon.
		self.assertTrue(self._formulaire(self.champ))
		self.titre = "#salon-2 | Serveur"
		self._focus("SECTION")
		self._attendre()
		self.assertEqual(self.fait, ["champ"])
		self.assertFalse(self._formulaire(self.champ))
		# Ailleurs que dans le champ, comme avant.
		self.assertTrue(self._formulaire(self.recherche))
		# Une touche (Tab, Entrée, F6...) : NVDA fait comme d'habitude.
		self.tampon.derniereTouche = self.module.time.monotonic() + 1
		self.assertTrue(self._formulaire(self.champ))

	def test_mode_formulaire_choisi_garde(self):
		self.tampon.disableAutoPassThrough = self.tampon.passThrough = True
		self.titre = "@ami"
		places = self._curseur()
		self._champFocalise()
		self.assertTrue(self._formulaire(self.focus))
		self._attendre()
		self.assertEqual((self.tampon.passThrough, places), (True, []))

	def test_champ_focalise_par_discord(self):
		# Journal du 27/12, Ctrl+1 : Discord met lui-même le focus dans le champ d'un message privé.
		self.titre = "@ami"
		places = self._curseur("pas encore lu", "pas encore lu")
		self._champFocalise()
		self.assertFalse(self._formulaire(self.focus))
		self._attendre()
		self.assertEqual((self.tampon.passThrough, places), (False, ["FOCUS"]))

	def test_champ_focalise_avant_le_nouveau_titre(self):
		places = self._curseur()
		self._champFocalise()
		self.assertTrue(self._formulaire(self.focus))
		self.titre, self.tampon.passThrough = "@ami", True
		self._attendre()
		self.assertEqual((self.tampon.passThrough, signales[-1], places), (False, self.tampon, ["FOCUS"]))

	def test_champ_du_meme_salon_comme_avant(self):
		places = self._curseur()
		self.tampon.passThrough = True
		self._champFocalise()
		self.assertTrue(self._formulaire(self.focus))
		self._attendre()
		self.assertEqual((self.tampon.passThrough, places), (True, []))

	def test_entree_dans_le_champ_juste_apres_l_ouverture(self):
		self.titre = "@ami"
		places = self._curseur()
		self._champFocalise()
		self.tampon.derniereTouche, self.tampon.passThrough = self.module.time.monotonic() + 1, True
		self._attendre()
		self.assertEqual((self.tampon.passThrough, places), (True, []))

	def test_nouvelle_application_laissee(self):
		commun = sys.modules["appModules._discordCommun"]
		self.titre = "#salon-2 | Serveur"
		self.salon.suivreLeSalon(types.SimpleNamespace(role=self.nom("SECTION"), treeInterceptor=self.tampon,
			windowClassName=commun.CLASSE_FENETRE_PHOENIX))
		self.assertEqual(self.attente, [])

	def test_messages_non_lus_pas_un_changement(self):
		for titre in ("(3) #salon-1", "• #salon-1", "#salon-1"):
			self.assertEqual(self.module.titreSansCompteur(titre), "#salon-1")


class Essais(unittest.TestCase):
	def test_ajoute_seulement_les_textes_absents(self):
		self.assertEqual(ancien.completer("Volume", ["volume", "80 %"]), "Volume, 80 %")

	def test_nom_vide(self):
		self.assertEqual(ancien.completer(None, ["Profil"]), "Profil")

	def test_textes_imbriques(self):
		obj = Faux(Role.MENUITEM, children=[
			Faux(Role.GROUPING, children=[Faux(Role.STATICTEXT, "Rôles")]),
			Faux(Role.STATICTEXT, "3"),
		])
		self.assertEqual(ancien.textesInternes(obj), ["Rôles", "3"])

	def test_surcouche_sur_les_elements_de_menu_seulement(self):
		module = discord.AppModule()
		for role, attendu in ((Role.MENUITEM, [ancien.ElementDeMenu]), (Role.SLIDER, [ancien.CurseurDeMenu, ancien.ElementDeMenu]), (Role.GROUPING, [])):
			classes = []
			module.chooseNVDAObjectOverlayClasses(Faux(role), classes)
			self.assertEqual(classes, attendu)

	def test_rapport_contient_tout_le_menu(self):
		premier = Faux(Role.MENUITEM, "Profil")
		menu = Faux(Role.MENU, "Actions", [premier, Faux(Role.MENUITEM, "Mentionner")])
		texte = ancien.texteDuRapport(premier, [menu])
		# Tout le menu est là, textes masqués : rien de personnel dans un rapport (demande du joueur, 16/12).
		numeros = re.findall(r"rôle=MENUITEM ; nom='(m\d+)'", texte)
		# L'élément en cours, puis les deux options du menu : on y retrouve l'élément en cours par son numéro.
		self.assertEqual((len(numeros), numeros[0] == numeros[1], numeros[1] == numeros[2]), (3, True, False))
		self.assertNotIn("Mentionner", texte)

	def test_erreur_au_journal_une_fois_par_minute(self):
		# Audit 1.3.4 : échecs de relecture visibles au journal normal, sans le remplir toutes les 500 ms.
		commun = sys.modules["appModules._discordCommun"]
		vus = []
		ancien = commun.log
		commun.log = types.SimpleNamespace(warning=lambda texte, **k: vus.append("warning"),
			debugWarning=lambda texte, **k: vus.append("debug"))
		try:
			for _ in range(3):
				commun.avertir("essai : relecture impossible")
		finally:
			commun.log = ancien
		self.assertEqual(vus, ["warning", "debug", "debug"])

	def test_rapport_sans_rien_de_personnel(self):
		commun = sys.modules["appModules._discordCommun"]
		masquer = commun.masquer
		commun._numeros.clear()
		self.assertIsNone(masquer(None))
		self.assertEqual(masquer("Auteur , bonjour 🙂 , 12:05"), "m1 , m2 * , 0:0")
		# Le même mot garde son numéro, avec ou sans signe autour : une répétition se voit.
		self.assertEqual(masquer("@Auteur: (bonjour)\nle 26/12/2026"), "m1: m2\nm3 0/0/0")
		self.assertEqual(masquer(" serveur-secret "), " m4 ")
		self.assertEqual([masquer(t) for t in ("", " ", "\ufffc", "...", "1 234 €", "+33612345678")],
			["", " ", "\ufffc", "*", "0 0 *", "0"])
		ia2 = commun.masquerIA2({"tag": "div", "id": "message-content-1234", "setsize": "136",
			"src": "https://cdn.discordapp.com/avatars/42/a.png"})
		self.assertEqual((ia2["tag"], ia2["setsize"]), ("div", "0"))
		for cle in ("id", "src"):
			self.assertRegex(ia2[cle], r"^m\d+$")

	def test_masquage_sans_longueur_ni_signe(self):
		# Demande du joueur (26/12) : « anonymise complètement ». La longueur des mots, la ponctuation ou les émojis d'un
		# pseudo ne doivent pas le trahir : seul le numéro distingue deux noms.
		masquer = sys.modules["appModules._discordCommun"].masquer
		formes = {re.sub(r"\d+", "N", masquer(nom)) for nom in (
			"Bo", "PersonneAuNomTresLong", "xX_Per.sonne-42_Xx", "~*[Personne]*~", "🦊Personne🦊", "Пример", "名前")}
		self.assertEqual(formes, {"mN"})
		# Ni celle d'un message : au-delà de six mots ou de quatre lignes, le milieu disparaît.
		messages = {re.sub(r"\d+", "N", masquer(" ".join(["mot"] * n))) for n in (7, 30, 2000)}
		self.assertEqual(messages, {"mN mN mN … mN mN mN"})
		self.assertEqual(masquer("\n".join("abcdefgh")).count("\n"), masquer("\n".join("abcdefghijkl")).count("\n"))

	def test_trace_annonce_la_seance(self):
		commun = sys.modules["appModules._discordCommun"]
		commun._seanceNotee = False
		chemin = os.path.join(commun.dossierRapports(), "trace.txt")
		if os.path.exists(chemin):
			os.remove(chemin)
		commun.tracer("focus BUTTON 'm1'")
		commun.tracer("focus BUTTON 'm2'")
		with open(chemin, encoding="utf-8") as f:
			lignes = f.read().splitlines()
		self.assertEqual((len(lignes), "nouvelle séance" in lignes[0]), (3, True))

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
		curseur = ancien.CurseurDeMenu()
		curseur.appModule = discord.AppModule()
		menu = Faux(Role.MENU, "Actions")
		menu.treeInterceptor = None
		menu.setFocus = lambda: suite.append("menu")
		ancien.api.getFocusAncestors = lambda: [menu]
		ancien.api.getFocusObject = lambda: menu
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
		self.assertEqual(ancien.etiquetteCachee(bouton), "Partage ton écran")
		phrase.IA2Attributes = {"class": "wrapper"}
		self.assertIsNone(ancien.etiquetteCachee(bouton))
		phrase.IA2Attributes = {"class": "hiddenVisually_FX8kaC"}
		bouton.next, bouton.parent = None, Faux(Role.GROUPING, children=[bouton, phrase])
		self.assertEqual(ancien.etiquetteCachee(bouton), "Partage ton écran")

	def test_phrase_ecrite_dans_le_bouton_vide_seulement(self):
		def bouton(texte, **champ):
			champ.setdefault("role", Role.BUTTON)
			return [FieldCommand("controlStart", champ), texte, FieldCommand("controlEnd", None)]

		def textes(champs):
			return [m for m in champs if isinstance(m, str)]

		champs = bouton(" ", role=Role.TOGGLEBUTTON) + bouton("Déconnecter") + bouton(" ", name="Krisp")
		self.assertEqual(textes(ancien.nommerBoutons(champs, lambda c: "Caméra non disponible")),
			["Caméra non disponible", "Déconnecter", " "])
		self.assertEqual(textes(ancien.nommerBoutons(bouton(" "), lambda c: None)), [" "])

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

		return ancien.completerTampon(Base, object)()

	def test_touche_d_une_autre_extension_notee(self):
		# Audit 1.4.2 : une commande de Discord Message Hotkeys, juste après un changement de salon, n'arrêtait pas le focus.
		suivis = []
		decideur = types.SimpleNamespace(register=suivis.append, unregister=suivis.remove)
		with unittest.mock.patch.dict(sys.modules, inputCore=types.SimpleNamespace(decide_executeGesture=decideur)):
			module = discord.AppModule()
			self.assertEqual(len(suivis), 1)
			notees = []
			tampon = types.SimpleNamespace(noterLaTouche=lambda: notees.append(1))
			for focus, attendu in (
				(types.SimpleNamespace(appModule=module, treeInterceptor=tampon), 1),
				# Une autre application, la nouvelle, aucun focus : rien, et la touche passe toujours.
				(types.SimpleNamespace(appModule=object(), treeInterceptor=tampon), 0),
				(types.SimpleNamespace(appModule=module, treeInterceptor=types.SimpleNamespace()), 0),
				(types.SimpleNamespace(appModule=module, treeInterceptor=None), 0), (None, 0),
			):
				del notees[:]
				with unittest.mock.patch.object(ancien.api, "getFocusObject", lambda: focus, create=True):
					self.assertIs(suivis[0](gesture=None), True)
				self.assertEqual(len(notees), attendu)
			module.terminate()
			self.assertEqual(suivis, [])

	def test_touche_notee_avec_le_titre_d_avant(self):
		tampon = self._tampon()
		tampon.rootNVDAObject = object()
		with unittest.mock.patch.object(ancien, "titreDuSalon", lambda obj: "#salon-1"):
			tampon.noterLaTouche()
		self.assertEqual(tampon.titreALaTouche, "#salon-1")
		self.assertGreater(tampon.derniereTouche, 0)

	def test_mode_formulaire_tant_que_le_focus_est_dans_les_serveurs(self):
		liste, serveur, _ = self._serveurs()
		tampon, raison = self._tampon(), ancien.controlTypes.OutputReason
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

	def test_preversions_seulement_si_demandees(self):
		def publication(tag, preversion=False, brouillon=False, fichier=True):
			adresse = "https://github.com/Naxedim/DiscordAppAccess/releases/download/%s/discordAppAccess.nvda-addon" % tag
			return {"tag_name": tag, "prerelease": preversion, "draft": brouillon,
				"assets": [{"browser_download_url": adresse}] if fichier else []}
		# Ordre de GitHub : les plus récentes d'abord, mais un numéro plus grand peut venir plus loin.
		liste = [publication("v1.4.0", brouillon=True), publication("v1.3.8", fichier=False),
			publication("v1.3.7", preversion=True), publication("v1.3.1"), publication("v1.3.10", preversion=True)]
		self.assertEqual(maj.meilleurePublication(liste, True)["tag_name"], "v1.3.10")
		self.assertEqual(maj.meilleurePublication(liste, False)["tag_name"], "v1.3.1")
		self.assertIsNone(maj.meilleurePublication({"message": "Not Found"}, True))
		self.assertIsNone(maj.meilleurePublication([], True))

	def test_empreinte_du_fichier_verifiee(self):
		import hashlib
		bon = "https://github.com/Naxedim/DiscordAppAccess/releases/download/v1.1.0/discordAppAccess-1.1.0.nvda-addon"
		empreinte = hashlib.sha256(b"paquet").hexdigest()
		publication = {"assets": [{"browser_download_url": bon, "digest": "sha256:" + empreinte}]}
		self.assertEqual(maj.empreinteDuFichier(publication, bon), empreinte)
		self.assertTrue(maj.fichierIntact(b"paquet", empreinte))
		self.assertFalse(maj.fichierIntact(b"paquet abime", empreinte))
		# GitHub sans empreinte (anciennes publications) : on n'empêche rien.
		self.assertIsNone(maj.empreinteDuFichier({"assets": [{"browser_download_url": bon}]}, bon))
		self.assertTrue(maj.fichierIntact(b"paquet", None))

	def test_vieux_telechargements_effaces_seulement_les_notres(self):
		temp = tempfile.mkdtemp(prefix="essai-temp-")
		def dossier(nom, fichiers, age):
			chemin = os.path.join(temp, nom)
			os.mkdir(chemin)
			for f in fichiers:
				open(os.path.join(chemin, f), "w").close()
			os.utime(chemin, (1000 - age, 1000 - age))
			return chemin
		vieux = dossier("discordAppAccess-abc", ["discordAppAccess-1.3.4.nvda-addon"], 2 * maj.JOUR)
		recent = dossier("discordAppAccess-def", ["discordAppAccess-1.3.5.nvda-addon"], 60)
		autreFichier = dossier("discordAppAccess-ghi", ["note.txt"], 2 * maj.JOUR)
		autreNom = dossier("autreChose-abc", ["x.nvda-addon"], 2 * maj.JOUR)
		self.assertEqual(maj.effacerVieuxTelechargements(temp, 1000), 1)
		self.assertEqual([os.path.isdir(d) for d in (vieux, recent, autreFichier, autreNom)], [False, True, True, True])

	def test_recherche_au_demarrage_puis_toutes_les_trois_heures(self):
		jour, heure = maj.JOUR, 3600
		self.assertTrue(maj.doitChercher(10 * jour, 0, 0))
		self.assertFalse(maj.doitChercher(10 * jour, 10 * jour - 2 * heure, 0))
		self.assertTrue(maj.doitChercher(10 * jour, 10 * jour - 3 * heure, 0))
		# Au démarrage : même juste après une autre recherche, mais jamais pendant un report.
		self.assertTrue(maj.doitChercher(10 * jour, 10 * jour - 60, 0, demarrage=True))
		self.assertFalse(maj.doitChercher(10 * jour, 0, 10 * jour + 1, demarrage=True))
		# Horloge reculée : on ne reste pas bloqué.
		self.assertTrue(maj.doitChercher(10 * jour, 20 * jour, 0))

	def test_toutes_les_trois_heures_avec_un_reveil_par_heure(self):
		# Audit 1.4.2 : l'heure notée quelques secondes après le réveil faisait attendre le 4e.
		debut, cherches, derniere = 100 * maj.JOUR, [], 0
		for rang in range(13):
			reveil = debut + rang * (maj.DELAI_REVEIL / 1000 + 0.1)
			if maj.doitChercher(reveil, derniere, 0):
				cherches.append(rang)
				derniere = reveil + 20
		self.assertEqual(cherches, [0, 3, 6, 9, 12])

	def test_reports_d_un_trois_et_sept_jours(self):
		maintenant = 100 * maj.JOUR
		for reponse, jours in ((maj.DEMAIN, 1), (maj.TROIS_JOURS, 3), (maj.SEPT_JOURS, 7)):
			report = maj.apresLaReponse(reponse, maintenant)
			self.assertEqual(report, maintenant + jours * maj.JOUR)
			self.assertFalse(maj.doitChercher(report - 1, 0, report))
			self.assertTrue(maj.doitChercher(report, 0, report))
		self.assertIsNone(maj.apresLaReponse(maj.INSTALLER, maintenant))

	def test_boite_de_nvda_quatre_choix_et_fermeture_d_une_journee(self):
		# Joueur, 27/12 : bouton de 3 jours ; fermer la fenêtre reporte d'une journée.
		boutons = []

		class Boite:
			def __init__(self, *arguments, **options):
				pass

			def addButton(self, code, texte, callback, defaultFocus=False, fallbackAction=False):
				boutons.append((code, texte, callback, fallbackAction, defaultFocus))

			def Show(self):
				pass

		_module("gui", mainFrame=types.SimpleNamespace(prePopup=lambda: None, postPopup=lambda: None))
		_module("gui.message", MessageDialog=Boite, DialogType=types.SimpleNamespace(STANDARD=1),
			ReturnCode=enum.Enum("ReturnCode", "CUSTOM_1 CUSTOM_2 CUSTOM_3 CUSTOM_4"))
		try:
			reponses = []
			for rang in range(4):
				del boutons[:]
				maj.boiteDeNVDA("titre", "question", reponses.append)
				boutons[rang][2](None)
			# Question venue d'elle-même : Entrée ne doit rien installer (audit 1.4.2). Demandée : « Installer » d'abord.
			parDefaut, tous = [b[1] for b in boutons if b[4]], [b[1] for b in boutons]
			del boutons[:]
			maj.boiteDeNVDA("titre", "question", reponses.append, True)
			self.assertEqual((parDefaut, [b[1] for b in boutons if b[4]]), (["&Demain"], ["&Installer maintenant"]))
		finally:
			del sys.modules["gui.message"], sys.modules["gui"]
		# Pas de lettre sur « Installer » quand la question vient d'elle-même : un « i » tapé à ce moment l'activerait.
		self.assertEqual(tous, ["Installer maintenant", "&Demain", "Me le rappeler dans &3 jours", "Me le rappeler dans &7 jours"])
		with unittest.mock.patch.object(maj, "_", lambda texte: "今すぐインストール (&I)", create=True):
			self.assertEqual(maj.libelleInstaller(False), "今すぐインストール")
		self.assertEqual([b[1] for b in boutons],
			["&Installer maintenant", "&Demain", "Me le rappeler dans &3 jours", "Me le rappeler dans &7 jours"])
		self.assertEqual(reponses, [maj.INSTALLER, maj.DEMAIN, maj.TROIS_JOURS, maj.SEPT_JOURS])
		self.assertEqual(len({b[0] for b in boutons}), 4)
		# Échap et le bouton de fermeture : le choix de repli de NVDA.
		self.assertEqual([b[1] for b in boutons if b[3]], ["&Demain"])

	def test_reveil_du_demarrage_puis_des_heures(self):
		extension = maj.GlobalPlugin()
		cherches, reveils = [], []
		extension.chercher = cherches.append
		avant = maj.core.callLater, maj.lireEtat, sys.modules["config"].conf
		maj.core.callLater = lambda delai, fonction, *arguments: reveils.append(delai)
		maj.lireEtat = lambda chemin: {"lastCheck": time.time() - 60, "postponedUntil": 0}
		sys.modules["config"].conf = {"discordAppAccess": {"autoCheck": True}}
		try:
			extension._reveil()
			extension._reveil()
			maj.lireEtat = lambda chemin: {"lastCheck": time.time() - maj.INTERVALLE, "postponedUntil": 0}
			extension._reveil()
		finally:
			maj.core.callLater, maj.lireEtat, sys.modules["config"].conf = avant
		self.assertEqual((cherches, reveils), ([False, False], [maj.DELAI_REVEIL] * 3))

	def test_fermeture_notee_dans_l_etat(self):
		extension = maj.GlobalPlugin()
		notes = []
		extension._noter = lambda cle, valeur: notes.append((cle, round((valeur - time.time()) / maj.JOUR)))
		extension._repondre(maj.DEMAIN, "9.0.0", "adresse")
		extension._repondre(maj.TROIS_JOURS, "9.0.0", "adresse")
		self.assertEqual(notes, [("postponedUntil", 1), ("postponedUntil", 3)])
		# NVDA s'arrête avec la question ouverte : il ferme la fenêtre lui-même, ce n'est pas une réponse.
		maj.core._hasShutdownBeenTriggered = True
		try:
			extension._repondre(maj.DEMAIN, "9.0.0", "adresse")
		finally:
			del maj.core._hasShutdownBeenTriggered
		self.assertEqual(len(notes), 2)

	def test_fermer_ne_raccourcit_pas_un_report(self):
		# Audit 1.4.2 : report de 7 jours, recherche par le bouton, Échap : la question revenait le lendemain.
		extension = maj.GlobalPlugin()
		extension._chemin = os.path.join(tempfile.mkdtemp(prefix="essai-etat-"), maj.FICHIER_ETAT)

		def joursApres(reponse):
			extension._repondre(reponse, "9.0.0", "adresse")
			return round((maj.lireEtat(extension._chemin)["postponedUntil"] - time.time()) / maj.JOUR)
		self.assertEqual([joursApres(r) for r in (maj.DEMAIN, maj.SEPT_JOURS, maj.DEMAIN)], [1, 7, 7])
		# 3 jours, choisi : c'est ce que le joueur veut.
		self.assertEqual(joursApres(maj.TROIS_JOURS), 3)
		# Une date impossible ne compte pas.
		extension._noter("postponedUntil", time.time() + 400 * maj.JOUR)
		self.assertEqual(joursApres(maj.DEMAIN), 1)

	def test_etat_garde_dans_un_fichier_a_nous(self):
		chemin = os.path.join(tempfile.mkdtemp(prefix="essai-etat-"), maj.FICHIER_ETAT)
		self.assertEqual(maj.lireEtat(chemin), {"lastCheck": 0.0, "postponedUntil": 0.0})
		maj.ecrireEtat(chemin, {"lastCheck": 12.0, "postponedUntil": 34.0})
		self.assertEqual(maj.lireEtat(chemin), {"lastCheck": 12.0, "postponedUntil": 34.0})
		with open(chemin, "w", encoding="utf-8") as f:
			f.write("abîmé")
		self.assertEqual(maj.lireEtat(chemin)["lastCheck"], 0.0)

	def test_date_de_report_impossible(self):
		# Audit 1.4.2 : horloge fausse ou fichier abîmé, la recherche automatique ne se faisait plus jamais.
		chemin = os.path.join(tempfile.mkdtemp(prefix="essai-etat-"), maj.FICHIER_ETAT)
		maintenant = 100 * maj.JOUR
		for report in ("NaN", "Infinity", "1e400", "1" + "0" * 400, str(maintenant + 400 * maj.JOUR), "true", "[]", '"demain"'):
			with open(chemin, "w", encoding="utf-8") as f:
				f.write('{"lastCheck": 0, "postponedUntil": %s}' % report)
			etat = maj.lireEtat(chemin)
			self.assertTrue(maj.doitChercher(maintenant, etat["lastCheck"], etat["postponedUntil"]), report)
		# Un vrai report, le plus long, compte toujours.
		self.assertFalse(maj.doitChercher(maintenant, 0, maintenant + 7 * maj.JOUR, demarrage=True))

	def test_jamais_de_boite_native_de_windows(self):
		with open(os.path.join(ICI, "addon", "globalPlugins", "discordAppAccessUpdate.py"), encoding="utf-8") as f:
			source = f.read()
		# La MessageDialog de NVDA (gui.message) est permise : c'est une fenêtre wx, montrée sans ShowModal.
		for interdit in ("wx.MessageDialog(", "MessageBox(", "messageBox(", "ShowModal(", "SetYesNoCancelLabels("):
			self.assertNotIn(interdit, source)

	def test_question_dite_en_entrant_dans_la_boite(self):
		_module("winUser", GA_ROOT=2, getAncestor=lambda fenetre, mode: {11: 10, 21: 20}.get(fenetre, fenetre))
		extension = maj.GlobalPlugin()
		extension._hwndBoite, extension._question = 10, "La version v1.2.0 est disponible."
		suite = []
		ailleurs = types.SimpleNamespace(windowHandle=21)
		bouton = types.SimpleNamespace(windowHandle=11)
		extension.event_gainFocus(ailleurs, lambda: suite.append("ailleurs"))
		self.assertNotEqual(dits[-1:], ["La version v1.2.0 est disponible."])
		extension.event_gainFocus(bouton, lambda: suite.append("bouton"))
		# La question passe avant que NVDA dise le bouton, et pas à chaque bouton.
		self.assertEqual(dits[-1], "La version v1.2.0 est disponible.")
		avant = len(dits)
		extension.event_gainFocus(bouton, lambda: suite.append("bouton"))
		self.assertEqual((len(dits), suite), (avant, ["ailleurs", "bouton", "bouton"]))
		# Sorti (session verrouillée, autre fenêtre) puis revenu : redite (audit 1.4.2).
		extension.event_gainFocus(ailleurs, lambda: None)
		extension.event_gainFocus(bouton, lambda: None)
		self.assertEqual((len(dits), dits[-1]), (avant + 1, "La version v1.2.0 est disponible."))
		# Annonce de secours : seulement si le focus n'est jamais entré ; la question reste à dire en entrant.
		extension._boite = object()
		extension._annonceDeSecours("Mise à jour")
		self.assertEqual(len(dits), avant + 1)
		extension._focusDedans = extension._questionDite = False
		extension._annonceDeSecours("Mise à jour")
		self.assertEqual(dits[-1], "Mise à jour. La version v1.2.0 est disponible.")
		extension.event_gainFocus(bouton, lambda: None)
		self.assertEqual((len(dits), dits[-1]), (avant + 3, "La version v1.2.0 est disponible."))
		# Répondu : plus rien à dire.
		extension._noter = lambda cle, valeur: None
		extension._repondre(maj.DEMAIN, "9.0.0", "adresse")
		extension.event_gainFocus(bouton, lambda: None)
		self.assertEqual(len(dits), avant + 3)

	def test_nouvel_essai_inutile_si_une_recherche_a_reussi(self):
		extension, cherches = maj.GlobalPlugin(), []
		extension._chercherSiVoulu = cherches.append
		for derniere, attendu in ((-60, [True]), (60, [])):
			del cherches[:]
			extension._minuteurEssai, extension._essaisFaits = None, 0
			with unittest.mock.patch.object(maj.core, "callLater", lambda delai, fonction: object()):
				extension._programmerUnEssai()
			with unittest.mock.patch.object(maj, "lireEtat", lambda chemin: {"lastCheck": extension._echecLe + derniere}):
				extension._nouvelEssai()
			self.assertEqual(cherches, attendu)

	def test_terminate_arrete_le_nouvel_essai(self):
		extension = maj.GlobalPlugin()
		arrets = []
		extension._minuteurEssai = types.SimpleNamespace(Stop=lambda: arrets.append(1))
		extension.terminate()
		self.assertEqual((arrets, extension._minuteurEssai), ([1], None))
		extension._chercherSiVoulu = lambda demarrage: self.fail("essai après terminate")
		extension._nouvelEssai()
		extension._programmerUnEssai()
		self.assertIsNone(extension._minuteurEssai)

	def test_terminate_arrete_tout(self):
		# Audit 1.3.4 : après NVDA+ctrl+F3, l'ancienne instance cherchait encore chaque heure.
		extension = maj.GlobalPlugin()
		arrets, fermetures = [], []
		extension._minuteur = types.SimpleNamespace(Stop=lambda: arrets.append(1))
		extension._boite = types.SimpleNamespace(Close=lambda: fermetures.append(1))
		extension.chercher = lambda demande: self.fail("recherche après terminate")
		extension.terminate()
		self.assertEqual((arrets, fermetures), ([1], [1]))
		extension._reveil()
		extension._boite = None
		extension._proposer("v9.0.0", "1.0.0", "adresse")
		self.assertIsNone(extension._boite)
		# La boîte fermée avec l'extension ne reporte pas la question (relecture du 16/12).
		notes = []
		extension._noter = lambda cle, valeur: notes.append(cle)
		extension._repondre(maj.DEMAIN, "9.0.0", "adresse")
		self.assertEqual(notes, [])

	def test_installation_par_nvda_lui_meme(self):
		# Audit 1.3.4 : installation par NVDA (pas l'association de fichiers de Windows), échec dit.
		extension = maj.GlobalPlugin()
		installes = []
		_module("gui")
		_module("gui.addonGui", handleRemoteAddonInstall=installes.append)
		gui = sys.modules["gui"]
		gui.addonGui = sys.modules["gui.addonGui"]
		try:
			extension._installer("chemin.nvda-addon")
			self.assertEqual(installes, ["chemin.nvda-addon"])
			gui.addonGui.handleRemoteAddonInstall = lambda chemin: 1 / 0
			ancien, maj.os.startfile = getattr(maj.os, "startfile", None), lambda chemin: 1 / 0
			try:
				extension._installer("chemin.nvda-addon")
			finally:
				maj.os.startfile = ancien
			self.assertIn("chemin.nvda-addon", dits[-1])
		finally:
			sys.modules.pop("gui", None)
			sys.modules.pop("gui.addonGui", None)

	def _telecharger(self, donnees, empreinte):
		"""Télécharge ce fichier, annoncé avec cette empreinte. Rend le contenu installé (ou None) et ce qui est dit."""
		extension, installes = maj.GlobalPlugin(), []
		extension._empreintes = {"adresse": empreinte}
		extension._installer = installes.append
		del dits[:]
		with unittest.mock.patch.object(maj, "_lireAdresse", lambda adresse: donnees), \
				unittest.mock.patch.dict(sys.modules, wx=types.SimpleNamespace(CallAfter=lambda f, *a: f(*a))):
			extension._telecharger("v1.5.0", "adresse")
		if not installes:
			return None, dits[:]
		self.assertEqual(os.path.basename(installes[0]), "discordAppAccess-v1.5.0.nvda-addon")
		self.addCleanup(shutil.rmtree, os.path.dirname(installes[0]))
		with open(installes[0], "rb") as f:
			return f.read(), dits[:]

	def test_telechargement_installe_seulement_s_il_est_intact(self):
		import hashlib
		empreinte = hashlib.sha256(b"paquet").hexdigest()
		self.assertEqual(self._telecharger(b"paquet", empreinte), (b"paquet", []))
		self.assertEqual(self._telecharger(b"paquet remplace", empreinte),
			(None, ["Discord App Access : échec du téléchargement"]))

	def test_fichier_trop_gros_refuse(self):
		class Reponse:
			def __enter__(self):
				return self

			def __exit__(self, *erreur):
				return False

			def read(self, taille):
				return b"x" * min(taille, self.longueur)
		reponse = Reponse()
		with unittest.mock.patch.object(maj.urllib.request, "urlopen", lambda requete, timeout: reponse):
			reponse.longueur = 10
			self.assertEqual(maj._lireAdresse("https://exemple.org"), b"x" * 10)
			reponse.longueur = maj.TAILLE_MAX + 1
			with self.assertRaises(ValueError):
				maj._lireAdresse("https://exemple.org")

	def test_boutons_traduits_en_francais(self):
		self.assertEqual(FRANCAIS["Remind me in &7 days"], "Me le rappeler dans &7 jours")

	def test_notre_module_passe_devant_celui_des_autres(self):
		chemins = [r"C:\nvda\addons\discordMessageHotkeys\appModules", r"C:\nvda\addons\discordAppAccess\appModules", r"C:\nvda\appModules"]
		self.assertTrue(maj.mettreDevant(chemins, r"C:\NVDA\addons\discordAppAccess\appModules"))
		self.assertEqual(chemins[0], r"C:\nvda\addons\discordAppAccess\appModules")
		self.assertEqual(len(chemins), 3)
		self.assertFalse(maj.mettreDevant(chemins, r"C:\nvda\addons\discordAppAccess\appModules"))

	def test_heritage_du_module_de_l_autre_extension(self):
		dossier = tempfile.mkdtemp(prefix="essai-autre-")
		nous = os.path.join(ICI, "addon", "appModules")
		with open(os.path.join(dossier, "discord.py"), "w", encoding="utf-8") as f:
			f.write("import appModuleHandler\n"
				"class AppModule(appModuleHandler.AppModule):\n"
				"\tdef chooseNVDAObjectOverlayClasses(self, obj, clsList):\n"
				"\t\tclsList.append('autre')\n"
				"\tdef event_gainFocus(self, obj, nextHandler):\n"
				"\t\tself.vu = True\n"
				"\t\tnextHandler()\n")
		autre = discord.moduleDUneAutreExtension([nous, dossier], [nous], discord._chargerFichier)
		self.assertIsNotNone(autre)
		self.assertIsNone(discord.moduleDUneAutreExtension([nous], [nous], discord._chargerFichier))
		# Notre module rechargé alors que l'autre extension est installée : il hérite du sien.
		sys.modules["appModules"].__path__ = [nous, dossier]
		try:
			combine = _charger("discordAppAccessAvecAutre", "appModules", "discord.py")
		finally:
			sys.modules["appModules"].__path__ = [nous]
		# Ancienne application, puis nouvelle, puis l'autre extension.
		self.assertEqual([c.__module__ for c in combine.AppModule.__mro__[1:5]],
			["appModules._discordAncien", "appModules._discordAncienSalon", "appModules._discordPhoenix", autre.__name__])
		module, classes, suite = combine.AppModule(), [], []
		module.chooseNVDAObjectOverlayClasses(Faux(Role.BUTTON), classes)
		self.assertEqual(classes, [ancien.BoutonSansNom, "autre"])
		module.event_gainFocus(Faux(Role.BUTTON, "Déconnecter"), lambda: suite.append(1))
		self.assertEqual((getattr(module, "vu", False), suite), (True, [1]))
		# Menu sans nom (dit par nous) : l'autre extension reçoit quand même le focus, NVDA ne le dit pas (audit).
		module.vu, suite[:] = False, []
		item = Faux(Role.MENUITEM, "Rôles")
		item.treeInterceptor, item.states = None, []
		module.event_gainFocus(item, lambda: None)
		module.vu = False
		module.event_gainFocus(Faux(Role.POPUPMENU, ""), lambda: suite.append(1))
		self.assertEqual((module.vu, suite), (True, []))

	def test_ancienne_extension_phoenix_jamais_heritee(self):
		# Discord Phoenix Access (extension à part, réunie dans celle-ci) : son module ferait tout en double.
		racine = tempfile.mkdtemp(prefix="essai-reunie-")
		dossier = os.path.join(racine, "discordPhoenixAccess", "appModules")
		os.makedirs(dossier)
		with open(os.path.join(dossier, "discord.py"), "w", encoding="utf-8") as f:
			f.write("class AppModule: pass\n")
		self.assertIsNone(discord.moduleDUneAutreExtension([dossier], [], discord._chargerFichier))

	def test_rapport_selon_l_application(self):
		vus = []
		ancien.api.getFocusObject = lambda: Faux(Role.BUTTON, "Envoyer")
		ancien.api.getFocusAncestors = lambda: []
		ancien_ui = discord.ui.message
		discord.ui.message = vus.append
		try:
			discord.AppModule().script_rapport(None)
		finally:
			discord.ui.message = ancien_ui
		self.assertEqual(vus, [_("Discord report saved")])
		dossier = os.path.join(sys.modules["globalVars"].appArgs.configPath, "discordAppAccess-reports")
		self.assertTrue(any(n.startswith("rapport-") for n in os.listdir(dossier)))

	def test_installation_par_le_store_reconnue(self):
		self.assertFalse(maj.installeeParLeStore("discordAppAccess"))

	def test_duree_d_appel_non_relue(self):
		# Phoenix : seule la durée change dans le nom du salon vocal, NVDA ne le relit pas.
		sansNombres = discord.phoenix.sansNombres
		self.assertEqual(
			sansNombres("Salon (salon vocal), Personne, durée de l'appel 0\xa0minute, 15\xa0secondes"),
			sansNombres("Salon (salon vocal), Personne, durée de l'appel 1\xa0minute, 0\xa0seconde"))
		self.assertNotEqual(
			sansNombres("Salon (salon vocal), Personne, durée 1\xa0minute"),
			sansNombres("Salon (salon vocal), Personne, Autre, durée 1\xa0minute"))

	def test_arbre_limite(self):
		menu = Faux(Role.MENU, children=[Faux(Role.MENUITEM, "x") for _ in range(1000)])
		self.assertLessEqual(len(ancien.arbre(menu)), ancien.ELEMENTS_MAX)


class RechercheDepuisLesParametres(unittest.TestCase):
	"""Les boutons « Chercher une mise à jour stable » et « Chercher une préversion » du panneau (joueur, 27/12)."""

	def setUp(self):
		def publication(tag, preversion=False):
			adresse = "https://github.com/Naxedim/DiscordAppAccess/releases/download/%s/discordAppAccess.nvda-addon" % tag
			return {"tag_name": tag, "prerelease": preversion, "assets": [{"browser_download_url": adresse}]}

		stable, preversion = publication("v1.4.0"), publication("v1.4.1", True)
		self.reponses = {maj.API: stable, maj.API_TOUTES: [preversion, stable]}
		self.config = sys.modules["config"]
		self.conf, self.config.conf = self.config.conf, {"discordAppAccess": {"preReleases": False}}
		self.gardes = {nom: getattr(maj, nom) for nom in ("_extension", "_lireAdresse", "threading")}
		self.version = "1.3.1"
		self.lues, self.proposees, self.notes = [], [], []
		maj._extension = lambda: types.SimpleNamespace(version=self.version, name="discordAppAccess")
		maj._lireAdresse = self._lire
		maj.threading = types.SimpleNamespace(Thread=lambda target, args, daemon: types.SimpleNamespace(
			start=lambda: target(*args)))
		self.module = maj.GlobalPlugin.__new__(maj.GlobalPlugin)
		self.module._enCours, self.module._boite = False, None
		self.module._proposer = lambda version, locale, adresse, preversion, demande: self.proposees.append(
			(version, preversion, demande))
		self.module._noter = lambda cle, valeur: self.notes.append(cle)
		self.pendant = None
		del dits[:]

	def tearDown(self):
		self.config.conf = self.conf
		for nom, valeur in self.gardes.items():
			setattr(maj, nom, valeur)

	def _lire(self, adresse):
		self.lues.append(adresse)
		pendant, self.pendant = self.pendant, None
		if pendant is not None:
			pendant()
		return json.dumps(self.reponses[adresse]).encode("utf-8")

	def test_stable_ou_preversion_quelle_que_soit_la_case(self):
		for case in (False, True):
			self.config.conf["discordAppAccess"]["preReleases"] = case
			del self.lues[:], self.proposees[:]
			self.module.chercherMaintenant(False)
			self.module.chercherMaintenant(True)
			self.assertEqual(self.lues, [maj.API, maj.API_TOUTES])
			self.assertEqual(self.proposees, [("v1.4.0", False, True), ("v1.4.1", True, True)])

	def test_touche_selon_la_case(self):
		self.module.script_chercherMiseAJour(None)
		self.config.conf["discordAppAccess"]["preReleases"] = True
		self.module.script_chercherMiseAJour(None)
		self.assertEqual(self.lues, [maj.API, maj.API_TOUTES])

	def test_toujours_une_reponse(self):
		self.version = "1.4.1"
		self.module.chercherMaintenant(True)
		self.assertEqual(dits, ["Recherche d'une mise à jour", "Discord App Access est à jour (1.4.1)"])
		del self.reponses[maj.API], dits[:]
		self.module.chercherMaintenant(False)
		self.assertEqual(dits[1:], ["Discord App Access : impossible de chercher une mise à jour"])

	def test_sans_reseau_deux_nouveaux_essais(self):
		# Audit 1.4.2 : Wi-Fi pas prêt au démarrage de NVDA, une heure d'attente.
		import urllib.error
		appels, attentes = [], []
		erreurs = [urllib.error.URLError("pas de réseau")]

		def lire(adresse):
			appels.append(adresse)
			raise erreurs[0]
		maj._lireAdresse = lire
		self.module._chemin = os.path.join(tempfile.mkdtemp(prefix="essai-etat-"), maj.FICHIER_ETAT)
		self.config.conf["discordAppAccess"]["autoCheck"] = True

		def plusTard(delai, fonction, *arguments):
			if not delai:
				return fonction(*arguments)
			attentes.append((delai, fonction))
			return types.SimpleNamespace(Stop=lambda: None)

		def essais():
			nombre = 0
			while any(delai == maj.DELAI_NOUVEL_ESSAI for delai, _f in attentes):
				attentes.pop(next(n for n, a in enumerate(attentes) if a[0] == maj.DELAI_NOUVEL_ESSAI))[1]()
				nombre += 1
			return nombre
		avant, maj.core.callLater = maj.core.callLater, plusTard
		try:
			self.module._reveil()
			self.assertEqual((essais(), len(appels)), (2, 3))
			# Au réveil suivant, tout recommence.
			self.module._reveil()
			self.assertEqual((essais(), len(appels)), (2, 6))
			# GitHub refuse (trop de demandes) : pas d'insistance. Recherche demandée : la réponse est dite, sans suite.
			erreurs[0] = urllib.error.HTTPError("adresse", 403, "limite", None, None)
			self.module._reveil()
			erreurs[0] = urllib.error.URLError("pas de réseau")
			self.module.chercherMaintenant(False)
			self.assertEqual((essais(), len(appels)), (0, 8))
		finally:
			maj.core.callLater = avant

	def test_deja_installee_en_attente_de_relance(self):
		# Audit 1.4.2 : installée sans relancer NVDA, la même version était proposée à chaque recherche.
		addons = os.path.join(sys.modules["globalVars"].appArgs.configPath, "addons")
		dossiers = [os.path.join(addons, nom) for nom in ("discordAppAccess", "discordAppAccess.pendingInstall")]
		self.addCleanup(lambda: [shutil.rmtree(dossier) for dossier in dossiers])
		for dossier, version in zip(dossiers, ("1.3.1", '"1.4.0"')):
			os.makedirs(dossier)
			with open(os.path.join(dossier, "manifest.ini"), "w", encoding="utf-8") as f:
				f.write('name = discordAppAccess\nminimumNVDAVersion = 2025.1\nversion = %s\n' % version)
		self.assertEqual(maj.versionInstallee("discordAppAccess"), "1.4.0")
		self.module.chercher(False)
		self.assertEqual((self.proposees, dits), ([], []))
		self.module.chercherMaintenant(False)
		self.assertEqual((self.proposees, dits[1:]),
			([], ["Discord App Access 1.4.0 est déjà installée, relance NVDA pour l'utiliser"]))
		# Une version encore plus récente : proposée.
		self.module.chercherMaintenant(True)
		self.assertEqual([p[0] for p in self.proposees], ["v1.4.1"])
		self.assertIsNone(maj.versionInstallee("autreExtension"))

	def test_installee_par_le_store_jamais_github(self):
		# Audit 1.4.2 : avec une touche donnée à la recherche, l'extension du Store se mettait à jour par GitHub.
		addons = os.path.join(sys.modules["globalVars"].appArgs.configPath, "addons")
		os.makedirs(addons, exist_ok=True)
		marque = os.path.join(addons, "discordAppAccess.json")
		open(marque, "w").close()
		self.addCleanup(os.remove, marque)
		self.module.script_chercherMiseAJour(None)
		self.module.chercher(False)
		self.assertEqual((self.lues, dits), ([], ["Discord App Access est mis à jour par l'Add-on Store"]))

	def test_deux_boutons_coup_sur_coup(self):
		# Le second pendant la première recherche : les deux ont leur réponse.
		self.pendant = lambda: self.module.chercherMaintenant(True)
		self.module.chercherMaintenant(False)
		self.assertEqual([p[0] for p in self.proposees], ["v1.4.0", "v1.4.1"])

	def test_stable_seule_ne_remplace_pas_la_recherche_du_jour(self):
		self.config.conf["discordAppAccess"]["preReleases"] = True
		self.module.chercherMaintenant(False)
		self.assertEqual(self.notes, [])
		self.module.chercherMaintenant(True)
		self.assertEqual(self.notes, ["lastCheck"])

	def test_question_deja_ouverte_remise_devant_seulement_si_demande(self):
		del self.module._proposer
		devant = []
		self.module._boite = types.SimpleNamespace(Raise=lambda: devant.append(1))
		self.module.chercher(False)
		self.assertEqual(devant, [])
		self.module.chercherMaintenant()
		self.assertEqual(devant, [1])

	def _panneau(self, parStore):
		class Element:
			def __init__(self, parent=None, label=""):
				self.label = label

			def SetValue(self, valeur):
				pass

			def IsChecked(self):
				return True

			def Bind(self, evenement, fonction):
				self.cliquer = lambda: fonction(None)

		class Liste(Element):
			def __init__(self, label, choices=(), min=0, max=0, initial=None):
				self.label, self.textes, self.valeur = label, choices, initial

			def SetSelection(self, rang):
				self.valeur = rang

			def GetSelection(self):
				return self.valeur
			GetValue = GetSelection

		self.config.conf["discordAppAccess"].update(browseMode=True, autoCheck=True, readNewMessages=False, reportTyping=True)
		elements = []
		aide = types.SimpleNamespace(
			addItem=lambda element: elements.append(element) or element,
			addLabeledControl=lambda label, classe, **options: aide.addItem(classe(label, **options)))
		ancien = sys.modules.get("languageHandler")
		_module("languageHandler", getLanguageDescription=lambda code: {"fr_FR": "Français", "fr_CA": "Français", "en_US": "Anglais"}.get(code))
		windows = unittest.mock.patch.object(importlib.import_module("appModules._discordPhoenixCorrecteur"), "languesInstallees",
			lambda: ["fr-FR", "en-US", "fr-CA"])
		windows.start()
		_module("wx", CheckBox=Element, Choice=Liste, Button=type("Button", (Element,), {}), EVT_BUTTON=1)
		_module("gui", guiHelper=types.SimpleNamespace(BoxSizerHelper=lambda *a, **k: aide),
			nvdaControls=types.SimpleNamespace(SelectOnFocusSpinCtrl=Liste),
			settingsDialogs=types.SimpleNamespace(SettingsPanel=object))
		try:
			demandes = []
			self.panneau = maj.panneauDesReglages(parStore, demandes.append)()
			self.panneau.makeSettings(None)
		finally:
			windows.stop()
			del sys.modules["wx"], sys.modules["gui"], sys.modules["languageHandler"]
			if ancien is not None:
				sys.modules["languageHandler"] = ancien
		boutons = [e for e in elements if hasattr(e, "cliquer")]
		for bouton in boutons:
			bouton.cliquer()
		return len(elements), [b.label for b in boutons], demandes

	def test_boutons_du_panneau(self):
		self.assertEqual(self._panneau(False),
			(14, ["Chercher une mise à jour &stable", "&Chercher une préversion"], [False, True]))

	def test_pas_de_boutons_si_le_store_met_a_jour(self):
		self.assertEqual(self._panneau(True), (10, [], []))

	def test_langue_du_correcteur_dans_le_panneau(self):
		section = self.config.conf["discordAppAccess"]
		self._panneau(True)
		liste = self.panneau.listes[-1][2]
		self.assertEqual(liste.textes, ["Automatique (langue de NVDA)", "Anglais", "Français (fr-CA)", "Français (fr-FR)"])
		self.assertEqual(liste.valeur, 0)
		liste.SetSelection(1)
		self.panneau.onSave()
		self.assertEqual(section["spellingLanguage"], "en-US")
		# Langue retirée de Windows depuis : gardée dans la liste, sous son étiquette.
		section["spellingLanguage"] = "de-DE"
		self._panneau(True)
		liste = self.panneau.listes[-1][2]
		self.assertEqual(liste.textes[liste.valeur], "de-DE")

	def test_lecture_des_messages_dans_le_panneau(self):
		section = self.config.conf["discordAppAccess"]
		section.update(newMessageStyle="author", newMessagesMax=8, newMessageLength=200, messageTime="always", channelFocus="message")
		self._panneau(True)
		self.assertEqual([liste.textes[liste.valeur] for _cle, _valeurs, liste in self.panneau.listes],
			["Sur le dernier message", "Auteur seul", "Au plus 200 caractères", "Toujours", "Automatique (langue de NVDA)"])
		# Rien touché : rien ne change. Puis d'autres choix.
		self.panneau.onSave()
		self.assertEqual([section[c] for c in ("newMessageStyle", "newMessagesMax", "newMessageLength", "messageTime")],
			["author", 8, 200, "always"])
		for (_cle, _valeurs, liste), rang in zip(self.panneau.listes, (2, 2, 0, 0)):
			liste.SetSelection(rang)
		self.panneau.nombreMaximal.valeur = 3
		self.panneau.onSave()
		self.assertEqual([section[c] for c in ("newMessageStyle", "newMessagesMax", "newMessageLength", "messageTime")],
			["sound", 3, 0, "never"])
		self.assertEqual(section["channelFocus"], "discord")
		self.assertIs(section["anchors"], True)


class EssaisModeNavigation(unittest.TestCase):
	"""Mode navigation activé ou désactivé dans la nouvelle application (panneau des réglages et NVDA+alt+n)."""

	def setUp(self):
		self.config = sys.modules["config"]
		self.avant = self.config.conf
		self.config.conf = {"discordAppAccess": {"browseMode": True}}
		self.reglages = sys.modules["appModules._discordReglages"]
		self.appliques = []
		self.appliquer, self.reglages.appliquer = self.reglages.appliquer, lambda: self.appliques.append(1)
		del dits[:]
		self.focus = types.SimpleNamespace(windowClassName="Zed::Window")
		sys.modules["api"].getFocusObject = lambda: self.focus

	def tearDown(self):
		self.config.conf = self.avant
		self.reglages.appliquer = self.appliquer
		del sys.modules["api"].getFocusObject

	def test_actif_par_defaut_si_reglage_illisible(self):
		self.config.conf = types.SimpleNamespace(spec={})
		self.assertTrue(self.reglages.modeNavigation())

	def test_touche_bascule_et_applique(self):
		module = discord.AppModule()
		module.script_modeNavigation(None)
		self.assertFalse(self.config.conf["discordAppAccess"]["browseMode"])
		self.assertEqual(dits, ["Mode navigation désactivé dans Discord, navigation au clavier de Discord"])
		module.script_modeNavigation(None)
		self.assertTrue(self.config.conf["discordAppAccess"]["browseMode"])
		self.assertEqual(dits[-1], "Mode navigation activé dans Discord")
		self.assertEqual(self.appliques, [1, 1])

	def test_commandes_de_la_nouvelle_application_dans_l_ancienne(self):
		# Joueur, 27/12 : l'ancien Discord est déjà une page web, NVDA+alt+n n'y change rien. Audit 1.4.2 : NVDA+alt+n et
		# NVDA+alt+p y envoyaient aussi la touche NVDA ; Verr. Maj pouvait basculer.
		self.focus = types.SimpleNamespace(windowClassName="Chrome_WidgetWin_1")
		envois, touche = [], types.SimpleNamespace(send=lambda: envois.append(1))
		module = discord.AppModule()
		for commande in (module.script_modeNavigation, module.script_ping, module.script_lireLesNouveaux,
				module.script_messagePrecedent, module.script_messageSuivant, module.script_quiEcrit):
			commande(touche)
			self.assertEqual((envois, self.appliques, dits.pop(), dits),
				([], [], "Cette commande est pour la nouvelle application Discord", []))
		self.assertTrue(self.config.conf["discordAppAccess"]["browseMode"])

	def test_l_ancien_discord_garde_sa_page_si_desactive(self):
		class Page:
			TextInfo = object

		class Base:
			treeInterceptorClass = Page

		class Document(ancien.DocumentDiscord, Base):
			pass

		self.config.conf["discordAppAccess"]["browseMode"] = False
		self.assertTrue(issubclass(Document()._get_treeInterceptorClass(), Page))
		self.assertFalse(hasattr(ancien.DocumentDiscord, "_get_shouldCreateTreeInterceptor"))

	def test_desactiver_ne_ferme_que_les_pages_du_nouveau_discord(self):
		nouvelle, ancienne = (types.SimpleNamespace(rootNVDAObject=types.SimpleNamespace(windowClassName=nom))
			for nom in ("Zed::Window", "Chrome_WidgetWin_1"))
		fermees = []
		_module("treeInterceptorHandler", runningTable=[nouvelle, ancienne],
			killTreeInterceptor=fermees.append)
		self.config.conf["discordAppAccess"]["browseMode"] = False
		try:
			self.appliquer()
		finally:
			del sys.modules["treeInterceptorHandler"]
		self.assertEqual(fermees, [nouvelle])

	def test_reactiver_rend_la_page_au_focus(self):
		# Audit 1.4.2 : NVDA disait « activé », mais le focus gardait « pas de page » et les touches allaient à Discord.
		class Page(list):
			isReady, places = True, []

			def curseurSurLeFocus(self, obj):
				self.places.append(obj)

		class Objet(types.SimpleNamespace):
			__hash__ = object.__hash__

		bureau, racine = (Objet(windowClassName=nom, treeInterceptor=None) for nom in ("#32769", "Zed::Window"))
		self.focus = Objet(windowClassName="Zed::Window", treeInterceptor=None)
		page, brailles = Page([racine, self.focus]), []
		sys.modules["api"].getFocusAncestors = lambda: [bureau, racine]
		_module("treeInterceptorHandler", runningTable=[], update=lambda obj: page if obj is racine else None)
		braille = sys.modules.get("braille")
		_module("braille", handler=types.SimpleNamespace(handleGainFocus=brailles.append))
		try:
			self.appliquer()
		finally:
			del sys.modules["treeInterceptorHandler"], sys.modules["api"].getFocusAncestors
			if braille is not None:
				sys.modules["braille"] = braille
			else:
				del sys.modules["braille"]
		self.assertIs(self.focus.treeInterceptor, page)
		self.assertIs(racine.treeInterceptor, page)
		self.assertIsNone(bureau.treeInterceptor)
		self.assertEqual((page.places, brailles), ([self.focus], [page]))

	def test_touches_de_l_extension_modifiables(self):
		# Joueur, 27/12 : NVDA ne montre dans les Gestes de commandes que les commandes qui ont une description.
		touches = {}
		for classe in discord.AppModule.__mro__:
			for nom, commande in vars(classe).items():
				reglages = getattr(commande, "reglages", None)
				if nom.startswith("script_") and reglages and "NVDA+alt+" in reglages.get("gesture", ""):
					touches[reglages["gesture"]] = bool(reglages.get("description")) and reglages.get("category") == "Discord"
		self.assertEqual(touches, {"kb:NVDA+alt+%s" % lettre: True for lettre in "nrmfpaioedvqw"})

	def test_reglage_declare_sans_effacer_la_mise_a_jour(self):
		self.assertEqual(self.avant.spec["discordAppAccess"], {"autoCheck": "boolean(default=True)",
			"browseMode": "boolean(default=True)", "preReleases": "boolean(default=False)",
			"readNewMessages": "boolean(default=False)", "reportTyping": "boolean(default=True)",
			"newMessageStyle": "option(full, author, sound, default=full)", "newMessagesMax": "integer(default=5, min=1, max=20)",
			"newMessageLength": "integer(default=0, min=0)",
			"messageTime": "option(never, rereading, always, default=rereading)", "spellingLanguage": "string(default='')",
			"channelFocus": "option(field, message, discord, default=field)", "anchors": "boolean(default=False)"})


if __name__ == "__main__":
	unittest.main()

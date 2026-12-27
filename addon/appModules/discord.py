# -*- coding: utf-8 -*-
"""Discord App Access : le module Discord de NVDA, pour les deux applications Discord.

- _discordPhoenix.py (et _discordPhoenixPage.py, _discordPhoenixDocument.py) : la nouvelle application, écrite
  en Rust (« Phoenix », fenêtre Zed::Window) ; elle ne touche qu'aux éléments de cette fenêtre.
- _discordAncien.py : l'ancienne application (Chromium). Le jour où tout le monde est passé à la nouvelle,
  retirer ce fichier, son import et PartieAncienne ci-dessous (voir CLAUDE.md, « Retirer l'ancien Discord »).
- _discordCommun.py : trace et dossier des rapports.
"""

import importlib
import os
import time

import addonHandler
import api
import appModuleHandler
import ui
from logHandler import log
from scriptHandler import script

from appModules._discordCommun import dossierRapports, estPhoenix

addonHandler.initTranslation()

ancien = importlib.import_module("appModules._discordAncien")
phoenix = importlib.import_module("appModules._discordPhoenix")
reglages = importlib.import_module("appModules._discordReglages")

# Nom de l'ancienne extension à part pour la nouvelle application, réunie dans celle-ci : son module est ignoré.
EXTENSION_REUNIE = "discordPhoenixAccess"


def estDeLExtensionReunie(dossier):
	return os.path.basename(os.path.dirname(os.path.abspath(dossier))).lower() == EXTENSION_REUNIE.lower()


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
		if estDeLExtensionReunie(dossier):
			log.info("discordAppAccess : module de l'ancienne extension %s ignoré (réunie ici)" % EXTENSION_REUNIE)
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


# Ordre : la partie de l'ancienne application passe d'abord (comme quand les deux extensions étaient à part),
# puis celle de la nouvelle, puis le module d'une autre extension (Discord Message Hotkeys).
class AppModule(ancien.PartieAncienne, phoenix.PartiePhoenix, _baseDuModule()):
	@script(
		# Translators: input gesture description.
		description=_("Discord: turn browse mode on or off in Discord"),
		category="Discord",
		gesture="kb:NVDA+alt+n",
	)
	def script_modeNavigation(self, gesture):
		# Demande du joueur (16/12) : sans mode navigation, toutes les touches de Discord lui arrivent (q, r, e...).
		# Nouvelle application seulement (joueur, 27/12) : l'ancienne est déjà une page web, NVDA+espace y suffit.
		if not estPhoenix(api.getFocusObject()):
			# Dite, pas envoyée à Discord : la touche NVDA partait avec, et Verr. Maj peut en être une (audit 1.4.2).
			# Translators: a command of the new Discord app was used in the older one.
			ui.message(_("This command is for the new Discord app"))
			return
		actif = not reglages.modeNavigation()
		if actif:
			# Translators: announced when browse mode is turned on in Discord.
			ui.message(_("Browse mode on in Discord"))
		else:
			# Translators: announced when browse mode is turned off in Discord: Discord's own keys are used.
			ui.message(_("Browse mode off in Discord, Discord keyboard navigation"))
		try:
			reglages.changerModeNavigation(actif)
		except Exception:
			log.error("discordAppAccess : mode navigation non changé", exc_info=True)

	@script(
		# Translators: input gesture description.
		description=_("Discord: write a report about the current element and menu"),
		category="Discord",
		gesture="kb:NVDA+alt+r",
	)
	def script_rapport(self, gesture):
		try:
			focus, ancetres = api.getFocusObject(), api.getFocusAncestors()
			partie = phoenix if estPhoenix(focus) else ancien
			texte = partie.texteDuRapport(focus, ancetres)
			chemin = os.path.join(dossierRapports(), "rapport-%s.txt" % time.strftime("%Y%m%d-%H%M%S"))
			with open(chemin, "w", encoding="utf-8") as f:
				f.write(texte)
		except Exception:
			log.error("discordAppAccess : rapport impossible", exc_info=True)
			# Translators: the report file could not be written.
			ui.message(_("Discord report failed"))
			return
		# Translators: the report file was written.
		ui.message(_("Discord report saved"))

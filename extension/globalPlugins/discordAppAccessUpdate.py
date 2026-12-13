# -*- coding: utf-8 -*-
"""Discord App Access : cherche une nouvelle version sur GitHub et propose de l'installer.

Rien n'est installé sans l'accord de l'utilisateur. Une extension installée depuis l'Add-on Store
de NVDA est mise à jour par le Store : la recherche automatique ne se fait alors pas.
"""

import json
import os
import re
import tempfile
import threading
import urllib.request

import addonHandler
import config
import core
import globalPluginHandler
import globalVars
import ui
from logHandler import log
from scriptHandler import script

addonHandler.initTranslation()

DEPOT = "Naxedim/DiscordAppAccess"
API = "https://api.github.com/repos/%s/releases/latest" % DEPOT
# Seules les adresses de téléchargement de GitHub sont acceptées.
PREFIXES_SURS = ("https://github.com/%s/releases/download/" % DEPOT,)
DELAI_DEMARRAGE = 20000
DELAI_RESEAU = 20
TAILLE_MAX = 5 * 1024 * 1024
SECTION = "discordAppAccess"

config.conf.spec[SECTION] = {
	"autoCheck": "boolean(default=True)",
	"ignoredVersion": "string(default='')",
}


def versionEnNombres(texte):
	"""« v1.2 » → (1, 2, 0) ; un texte sans chiffre → None."""
	nombres = [int(n) for n in re.findall(r"\d+", texte or "")[:3]]
	if not nombres:
		return None
	return tuple(nombres + [0] * (3 - len(nombres)))


def plusRecente(distante, locale):
	d, l = versionEnNombres(distante), versionEnNombres(locale)
	return d is not None and l is not None and d > l


def fichierDeLaVersion(publication):
	"""L'adresse du .nvda-addon d'une publication GitHub, si elle est sûre."""
	for piece in publication.get("assets") or []:
		adresse = piece.get("browser_download_url") or ""
		if adresse.endswith(".nvda-addon") and adresse.startswith(PREFIXES_SURS):
			return adresse
	return None


def installeeParLeStore(nom):
	"""NVDA écrit addons/NOM.json pour une extension venue de l'Add-on Store."""
	return os.path.isfile(os.path.join(globalVars.appArgs.configPath, "addons", nom + ".json"))


def _lireAdresse(adresse):
	requete = urllib.request.Request(adresse, headers={"User-Agent": "discordAppAccess-update-check"})
	with urllib.request.urlopen(requete, timeout=DELAI_RESEAU) as reponse:
		donnees = reponse.read(TAILLE_MAX + 1)
	if len(donnees) > TAILLE_MAX:
		raise ValueError("fichier trop gros")
	return donnees


def _extension():
	try:
		return addonHandler.getCodeAddon()
	except Exception:
		return None


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	def __init__(self):
		super().__init__()
		self._enCours = False
		extension = _extension()
		if globalVars.appArgs.secure or extension is None:
			return
		if config.conf[SECTION]["autoCheck"] and not installeeParLeStore(extension.name):
			core.callLater(DELAI_DEMARRAGE, self.chercher, False)

	def chercher(self, demande):
		"""demande : l'utilisateur a lancé la recherche lui-même (il entend toujours une réponse)."""
		extension = _extension()
		if self._enCours or extension is None:
			return
		self._enCours = True
		threading.Thread(target=self._chercher, args=(extension, demande), daemon=True).start()

	def _chercher(self, extension, demande):
		try:
			publication = json.loads(_lireAdresse(API).decode("utf-8"))
			version = publication.get("tag_name") or ""
			adresse = fichierDeLaVersion(publication)
			locale = extension.version
			ignoree = config.conf[SECTION]["ignoredVersion"]
			if adresse and plusRecente(version, locale) and (demande or version != ignoree):
				core.callLater(0, self._proposer, version, locale, adresse)
			elif demande:
				# Translators: the add-on is already the latest version; {version} is its version.
				core.callLater(0, ui.message, _("Discord App Access is up to date ({version})").format(version=locale))
		except Exception:
			log.debugWarning("discordAppAccess : recherche de mise à jour impossible", exc_info=True)
			if demande:
				# Translators: the update check failed (no network, GitHub unreachable...).
				core.callLater(0, ui.message, _("Discord App Access: could not check for updates"))
		finally:
			self._enCours = False

	def _proposer(self, version, locale, adresse):
		import gui
		import wx

		# Translators: asks to install a new version. {new} and {old} are version numbers.
		question = _(
			"Discord App Access version {new} is available (installed: {old}).\n"
			"Download and install it now?"
		).format(new=version, old=locale)
		# Translators: title of the update dialog.
		titre = _("Discord App Access update")
		gui.mainFrame.prePopup()
		try:
			dialogue = wx.MessageDialog(gui.mainFrame, question, titre, wx.YES_NO | wx.ICON_QUESTION)
			reponse = dialogue.ShowModal()
			dialogue.Destroy()
		finally:
			gui.mainFrame.postPopup()
		if reponse != wx.ID_YES:
			config.conf[SECTION]["ignoredVersion"] = version
			return
		# Translators: the new version is being downloaded.
		ui.message(_("Downloading Discord App Access {version}").format(version=version))
		threading.Thread(target=self._telecharger, args=(version, adresse), daemon=True).start()

	def _telecharger(self, version, adresse):
		try:
			donnees = _lireAdresse(adresse)
			dossier = tempfile.mkdtemp(prefix="discordAppAccess-")
			chemin = os.path.join(dossier, "discordAppAccess-%s.nvda-addon" % re.sub(r"[^\w.]", "", version))
			with open(chemin, "wb") as f:
				f.write(donnees)
		except Exception:
			log.error("discordAppAccess : téléchargement impossible", exc_info=True)
			# Translators: the download of the new version failed.
			core.callLater(0, ui.message, _("Discord App Access: download failed"))
			return
		# NVDA ouvre alors sa propre fenêtre d'installation, où l'utilisateur confirme.
		core.callLater(0, os.startfile, chemin)

	@script(
		# Translators: input gesture description.
		description=_("Discord App Access: check for updates on GitHub"),
		category="Discord",
	)
	def script_chercherMiseAJour(self, gesture):
		# Translators: announced when the user starts an update check.
		ui.message(_("Checking for updates"))
		self.chercher(True)

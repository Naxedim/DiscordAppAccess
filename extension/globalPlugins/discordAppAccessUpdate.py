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
import time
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
# Tant que NVDA tourne, on regarde chaque heure si une journée est passée depuis la dernière recherche.
DELAI_REVEIL = 60 * 60 * 1000
JOUR = 24 * 60 * 60
REPORT = 7 * JOUR
DELAI_RESEAU = 20
TAILLE_MAX = 5 * 1024 * 1024
SECTION = "discordAppAccess"

config.conf.spec[SECTION] = {
	"autoCheck": "boolean(default=True)",
	# Heure (secondes depuis 1970) de la dernière recherche réussie.
	"lastCheck": "float(default=0)",
	# Bouton « dans 7 jours » : aucune recherche automatique avant cette heure.
	"postponedUntil": "float(default=0)",
}

# Réponses de la boîte de mise à jour.
INSTALLER, DEMAIN, SEPT_JOURS = "installer", "demain", "septJours"


def doitChercher(maintenant, derniere, reportee):
	"""Une recherche automatique par jour, sauf pendant un report."""
	return maintenant >= reportee and (maintenant - derniere >= JOUR or derniere > maintenant)


def apresLaReponse(reponse, maintenant):
	"""La valeur de postponedUntil après la réponse, ou None pour ne rien changer.

	« Demain » ne change rien : la recherche du lendemain reposera la question.
	"""
	if reponse == SEPT_JOURS:
		return maintenant + REPORT
	return None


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


def mettreDevant(chemins, notreDossier):
	"""Place notre dossier appModules en tête de chemins (la liste appModules.__path__ de NVDA).

	NVDA prend le module discord.py du premier dossier de la liste ; l'ordre dépend du nom des extensions.
	Le nôtre passe devant, et c'est lui qui reprend celui de l'autre extension (voir appModules/discord.py).
	Rend vrai si la liste a changé.
	"""
	cible = os.path.normcase(os.path.abspath(notreDossier))
	for rang, chemin in enumerate(chemins):
		if os.path.normcase(os.path.abspath(chemin)) == cible:
			if rang == 0:
				return False
			chemins.insert(0, chemins.pop(rang))
			return True
	return False


def _priorite():
	try:
		import sys
		import appModules

		extension = _extension()
		if extension is None:
			return
		if mettreDevant(appModules.__path__, os.path.join(extension.path, "appModules")):
			log.info("discordAppAccess : module Discord placé devant celui des autres extensions")
		if "appModules.discord" in sys.modules and not hasattr(sys.modules["appModules.discord"], "moduleDUneAutreExtension"):
			log.warning("discordAppAccess : un autre module Discord était déjà chargé ; relancer NVDA")
	except Exception:
		log.error("discordAppAccess : ordre des modules Discord impossible à régler", exc_info=True)


_priorite()


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	def __init__(self):
		super().__init__()
		self._enCours = False
		extension = _extension()
		if globalVars.appArgs.secure or extension is None:
			return
		if not installeeParLeStore(extension.name):
			core.callLater(DELAI_DEMARRAGE, self._reveil)

	def _reveil(self):
		try:
			reglages = config.conf[SECTION]
			if reglages["autoCheck"] and doitChercher(time.time(), reglages["lastCheck"], reglages["postponedUntil"]):
				self.chercher(False)
		except Exception:
			log.debugWarning("discordAppAccess : réveil de la recherche impossible", exc_info=True)
		core.callLater(DELAI_REVEIL, self._reveil)

	def _noter(self, cle, valeur):
		config.conf[SECTION][cle] = valeur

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
			core.callLater(0, self._noter, "lastCheck", time.time())
			if adresse and plusRecente(version, locale):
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
			dialogue = wx.MessageDialog(gui.mainFrame, question, titre, wx.YES_NO | wx.CANCEL | wx.ICON_QUESTION)
			dialogue.SetYesNoCancelLabels(
				# Translators: button of the update dialog.
				_("&Install now"),
				# Translators: button of the update dialog: ask again in 7 days.
				_("Remind me in &7 days"),
				# Translators: button of the update dialog (also Escape): ask again tomorrow.
				_("&Tomorrow"),
			)
			bouton = dialogue.ShowModal()
			dialogue.Destroy()
		finally:
			gui.mainFrame.postPopup()
		reponse = {wx.ID_YES: INSTALLER, wx.ID_NO: SEPT_JOURS}.get(bouton, DEMAIN)
		report = apresLaReponse(reponse, time.time())
		if report is not None:
			self._noter("postponedUntil", report)
		if reponse != INSTALLER:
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

# -*- coding: utf-8 -*-
"""Discord App Access : cherche une nouvelle version sur GitHub et propose de l'installer.

Rien n'est installé sans l'accord de l'utilisateur. Une extension installée depuis l'Add-on Store
de NVDA est mise à jour par le Store : la recherche automatique ne se fait alors pas.
"""

import hashlib
import json
import math
import os
import re
import tempfile
import threading
import time
import urllib.error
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
# Toutes les publications, préversions comprises (les plus récentes d'abord) : seulement si l'option est cochée.
API_TOUTES = "https://api.github.com/repos/%s/releases?per_page=30" % DEPOT
# Seules les adresses de téléchargement de GitHub sont acceptées.
PREFIXES_SURS = ("https://github.com/%s/releases/download/" % DEPOT,)
# Après le démarrage de NVDA : 5 s (20 s semblaient trop longues au joueur).
DELAI_DEMARRAGE = 5000
# Si le focus n'entre pas dans la boîte, on l'annonce quand même après ce délai (ms).
SECOURS_ANNONCE = 1500
# Tant que NVDA tourne, on regarde chaque heure si INTERVALLE est passé depuis la dernière recherche (joueur, 27/12 :
# avant, une recherche par jour). GitHub accepte 60 demandes par heure et par adresse.
DELAI_REVEIL = 60 * 60 * 1000
INTERVALLE = 3 * 60 * 60
# L'heure de la recherche est notée à sa fin, quelques secondes après le réveil : sans cette marge, le 3e réveil arrivait
# juste avant les 3 heures, et la recherche se faisait toutes les 4 heures (audit 1.4.2).
MARGE = 5 * 60
JOUR = 24 * 60 * 60
# Un report va jusqu'à 7 jours. Plus loin (horloge fausse ce jour-là, fichier abîmé), il est ignoré : la recherche restait
# bloquée sans rien dire (audit 1.4.2).
REPORT_MAX = 8 * JOUR
DELAI_RESEAU = 20
# Recherche automatique sans réseau (Wi-Fi pas encore prêt au démarrage) : nouvel essai après ce délai (ms), autant de fois
# au plus, puis au réveil suivant (audit 1.4.2 : une heure d'attente).
DELAI_NOUVEL_ESSAI = 5 * 60 * 1000
NOUVEAUX_ESSAIS = 2
TAILLE_MAX = 5 * 1024 * 1024
SECTION = "discordAppAccess"
# État de la recherche, dans un fichier à nous : nvda.ini n'est écrit qu'à la sortie de NVDA (et pas après un gel).
FICHIER_ETAT = "discordAppAccess-update.json"

# setdefault : le réglage du mode navigation (appModules/_discordReglages.py) est dans la même section.
config.conf.spec.setdefault(SECTION, {})
config.conf.spec[SECTION].setdefault("autoCheck", "boolean(default=True)")
config.conf.spec[SECTION].setdefault("browseMode", "boolean(default=True)")
config.conf.spec[SECTION].setdefault("readNewMessages", "boolean(default=False)")
config.conf.spec[SECTION].setdefault("reportTyping", "boolean(default=True)")
# Proposer aussi les préversions GitHub (demande du joueur, 20/12) ; décochée par défaut.
config.conf.spec[SECTION].setdefault("preReleases", "boolean(default=False)")

# Réponses de la boîte de mise à jour.
INSTALLER, DEMAIN, TROIS_JOURS, SEPT_JOURS = "installer", "demain", "troisJours", "septJours"


def reportEnCours(reportee, maintenant):
	"""La fin du report noté, ou 0 s'il est passé ou impossible."""
	return reportee if maintenant < reportee <= maintenant + REPORT_MAX else 0


def doitChercher(maintenant, derniere, reportee, demarrage=False):
	"""Une recherche automatique à chaque démarrage de NVDA, puis toutes les 3 heures, sauf pendant un report."""
	return not reportEnCours(reportee, maintenant) and (demarrage or maintenant - derniere >= INTERVALLE - MARGE or derniere > maintenant)


def lireEtat(chemin):
	"""{"lastCheck": heure de la dernière recherche réussie, "postponedUntil": fin du report}."""
	etat = {"lastCheck": 0.0, "postponedUntil": 0.0}
	try:
		with open(chemin, encoding="utf-8") as f:
			lu = json.load(f)
		for cle in etat:
			if isinstance(lu.get(cle), (int, float)) and math.isfinite(lu[cle]):
				etat[cle] = float(lu[cle])
	except (OSError, ValueError, AttributeError, OverflowError):
		pass
	return etat


def ecrireEtat(chemin, etat):
	provisoire = chemin + ".tmp"
	with open(provisoire, "w", encoding="utf-8") as f:
		json.dump(etat, f)
	os.replace(provisoire, chemin)


def apresLaReponse(reponse, maintenant):
	"""La valeur de postponedUntil après la réponse, ou None pour ne rien changer (installation).

	Fermer la fenêtre (Échap, bouton de fermeture) vaut « Demain » : une journée (joueur, 27/12).
	"""
	jours = {DEMAIN: 1, TROIS_JOURS: 3, SEPT_JOURS: 7}.get(reponse)
	return None if jours is None else maintenant + jours * JOUR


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


def meilleurePublication(publications, avecPreversions):
	"""La publication au plus grand numéro parmi celles qui ont un fichier sûr ; les préversions seulement si
	avecPreversions. Les brouillons sont toujours écartés. None s'il n'y en a aucune."""
	meilleure, sonNumero = None, None
	for publication in publications if isinstance(publications, list) else []:
		if not isinstance(publication, dict) or publication.get("draft"):
			continue
		if publication.get("prerelease") and not avecPreversions:
			continue
		numero = versionEnNombres(publication.get("tag_name"))
		if numero is None or fichierDeLaVersion(publication) is None:
			continue
		if sonNumero is None or numero > sonNumero:
			meilleure, sonNumero = publication, numero
	return meilleure


def empreinteDuFichier(publication, adresse):
	"""L'empreinte SHA-256 que GitHub donne pour ce fichier (champ digest, « sha256:... »), ou None."""
	for piece in publication.get("assets") or []:
		if piece.get("browser_download_url") == adresse:
			digest = piece.get("digest") or ""
			if digest.startswith("sha256:") and re.fullmatch(r"[0-9a-f]{64}", digest[7:]):
				return digest[7:]
	return None


def fichierIntact(donnees, empreinte):
	"""Vrai si le fichier téléchargé a l'empreinte annoncée par GitHub (aucune empreinte annoncée : vrai)."""
	return empreinte is None or hashlib.sha256(donnees).hexdigest() == empreinte


PREFIXE_TELECHARGEMENT = "discordAppAccess-"
# Téléchargements laissés dans le dossier temporaire : effacés au démarrage après ce délai (secondes).
AGE_TELECHARGEMENT = JOUR


def effacerVieuxTelechargements(dossierTemporaire, maintenant):
	"""Les dossiers laissés par les mises à jour d'avant (audit 1.3.4 : jamais effacés). Seulement les nôtres
	(préfixe, rien d'autre qu'un .nvda-addon dedans) et plus vieux qu'un jour. Rend le nombre de dossiers effacés."""
	effaces = 0
	for nom in os.listdir(dossierTemporaire):
		dossier = os.path.join(dossierTemporaire, nom)
		try:
			if not nom.startswith(PREFIXE_TELECHARGEMENT) or not os.path.isdir(dossier):
				continue
			if maintenant - os.path.getmtime(dossier) < AGE_TELECHARGEMENT:
				continue
			fichiers = os.listdir(dossier)
			if any(not f.endswith(".nvda-addon") or not os.path.isfile(os.path.join(dossier, f)) for f in fichiers):
				continue
			for f in fichiers:
				os.remove(os.path.join(dossier, f))
			os.rmdir(dossier)
			effaces += 1
		except OSError:
			log.debugWarning("discordAppAccess : téléchargement %s non effacé" % nom, exc_info=True)
	return effaces


def installeeParLeStore(nom):
	"""NVDA écrit addons/NOM.json pour une extension venue de l'Add-on Store."""
	return os.path.isfile(os.path.join(globalVars.appArgs.configPath, "addons", nom + ".json"))


def versionInstallee(nom):
	"""Le plus grand numéro de l'extension sur le disque, ou None. Une mise à jour installée attend la relance de NVDA dans
	addons/NOM.pendingInstall : pendant ce temps, l'ancienne tourne encore (audit 1.4.2 : la même version était
	reproposée)."""
	meilleure = None
	for dossier in (nom + ".pendingInstall", nom):
		try:
			with open(os.path.join(globalVars.appArgs.configPath, "addons", dossier, "manifest.ini"), encoding="utf-8") as f:
				lue = re.search(r"^version\s*=\s*[\"']?([^\"'\r\n]+)", f.read(), re.MULTILINE)
		except (OSError, ValueError):
			continue
		if lue and versionEnNombres(lue[1]) and (meilleure is None or plusRecente(lue[1], meilleure)):
			meilleure = lue[1].strip()
	return meilleure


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


def libelleInstaller(demande):
	"""Le bouton « Installer maintenant ». Dans une boîte, Windows prend une lettre seule pour le bouton qui la souligne : pas de
	lettre si la question vient d'elle-même, un « i » tapé dans un message lançait le téléchargement (relecture du 27/12)."""
	# Translators: button of the update dialog.
	texte = _("&Install now")
	return texte if demande else re.sub(r"\s*\(&\w\)|&", "", texte)


def boiteDeNVDA(titre, question, auChoix, demande=False):
	"""La boîte de message de NVDA lui-même (gui.message.MessageDialog, NVDA 2025.1 et plus), non modale.

	NVDA la lit comme ses propres boîtes : titre, texte, puis bouton. Rend None si elle n'existe pas.
	demande : la recherche a été demandée, le focus va sur « Installer maintenant ». Sinon sur « Demain » : la question vient
	alors d'elle-même et prend le focus, une Entrée tapée à ce moment lançait le téléchargement (audit 1.4.2).
	"""
	try:
		import gui
		from gui.message import DialogType, MessageDialog, ReturnCode
	except ImportError:
		return None
	fini = []

	def choisir(reponse):
		if fini:
			return
		fini.append(reponse)
		gui.mainFrame.postPopup()
		auChoix(reponse)

	boite = MessageDialog(gui.mainFrame, question, titre, DialogType.STANDARD, buttons=None)
	boite.addButton(ReturnCode.CUSTOM_1, libelleInstaller(demande), callback=lambda p: choisir(INSTALLER), defaultFocus=demande)
	# Translators: button of the update dialog (also Escape): ask again tomorrow.
	boite.addButton(ReturnCode.CUSTOM_2, _("&Tomorrow"), callback=lambda p: choisir(DEMAIN), fallbackAction=True,
		defaultFocus=not demande)
	# Translators: button of the update dialog: ask again in 3 days.
	boite.addButton(ReturnCode.CUSTOM_4, _("Remind me in &3 days"), callback=lambda p: choisir(TROIS_JOURS))
	# Translators: button of the update dialog: ask again in 7 days.
	boite.addButton(ReturnCode.CUSTOM_3, _("Remind me in &7 days"), callback=lambda p: choisir(SEPT_JOURS))
	# prePopup AVANT Show, comme le veut NVDA (il remonte sa fenêtre principale : après, il passerait devant la
	# boîte). Si Show échoue, postPopup aussitôt : la fenêtre de remplacement fera son propre prePopup, jamais
	# deux sans postPopup (audit 1.3.4, puis relecture du 16/12).
	gui.mainFrame.prePopup()
	try:
		boite.Show()
	except Exception:
		gui.mainFrame.postPopup()
		raise
	return boite


class BoiteFaiteMain:
	"""Remplaçante si la boîte de NVDA manque. Fenêtre wx ordinaire, non modale : jamais de boîte native de
	Windows, qui fige NVDA.

	(La 1.1.0 utilisait wx.MessageDialog avec des boutons renommés, c'est-à-dire une TaskDialog de Windows :
	le 13/12/2026, NVDA s'est figé 15 s, muet, à son ouverture.)
	"""

	def __init__(self, titre, question, auChoix, demande=False):
		import gui
		import wx

		self._auChoix, self._fini = auChoix, False
		self._titre, self._question = titre, question
		self._gui = gui
		self.fenetre = wx.Dialog(gui.mainFrame, title=titre)
		colonne = wx.BoxSizer(wx.VERTICAL)
		colonne.Add(wx.StaticText(self.fenetre, label=question), flag=wx.ALL, border=12)
		ligne = wx.BoxSizer(wx.HORIZONTAL)
		self.boutons = []
		for reponse, texte in (
			(INSTALLER, libelleInstaller(demande)),
			# Translators: button of the update dialog (also Escape): ask again tomorrow.
			(DEMAIN, _("&Tomorrow")),
			# Translators: button of the update dialog: ask again in 3 days.
			(TROIS_JOURS, _("Remind me in &3 days")),
			# Translators: button of the update dialog: ask again in 7 days.
			(SEPT_JOURS, _("Remind me in &7 days")),
		):
			bouton = wx.Button(self.fenetre, label=texte)
			bouton.Bind(wx.EVT_BUTTON, lambda evt, r=reponse: self.choisir(r))
			ligne.Add(bouton, flag=wx.ALL, border=6)
			self.boutons.append(bouton)
		colonne.Add(ligne, flag=wx.ALIGN_CENTER | wx.BOTTOM, border=6)
		self.fenetre.SetSizerAndFit(colonne)
		# Comme dans boiteDeNVDA : « Demain » si la question vient d'elle-même.
		self._premier = self.boutons[0 if demande else 1]
		self._premier.SetDefault()
		self.fenetre.Bind(wx.EVT_CLOSE, lambda evt: self.choisir(DEMAIN))
		self.fenetre.Bind(wx.EVT_CHAR_HOOK, self._touche)

	def montrer(self):
		self._gui.mainFrame.prePopup()
		self.fenetre.CentreOnScreen()
		self.fenetre.Show()
		self.fenetre.Raise()
		self._premier.SetFocus()

	def GetHandle(self):
		return self.fenetre.GetHandle()

	def _touche(self, evt):
		import wx

		if evt.GetKeyCode() == wx.WXK_ESCAPE:
			self.choisir(DEMAIN)
		else:
			evt.Skip()

	def choisir(self, reponse):
		if self._fini:
			return
		self._fini = True
		self.fenetre.Destroy()
		self._gui.mainFrame.postPopup()
		self._auChoix(reponse)


def languesDuCorrecteur(choisie):
	"""Les langues que Windows sait corriger, pour le panneau : [(étiquette, nom)], dans l'ordre des noms. La langue déjà
	choisie y reste, même si Windows ne l'a plus : enregistrer le panneau ne doit pas l'effacer."""
	import importlib
	import languageHandler
	try:
		etiquettes = set(importlib.import_module("appModules._discordPhoenixCorrecteur").languesInstallees())
	except Exception:
		log.warning("discordAppAccess : langues du correcteur de Windows illisibles", exc_info=True)
		etiquettes = set()
	if choisie:
		etiquettes.add(choisie)
	noms = {}
	for etiquette in etiquettes:
		try:
			noms[etiquette] = languageHandler.getLanguageDescription(etiquette.replace("-", "_")) or etiquette
		except Exception:
			noms[etiquette] = etiquette
	tous = list(noms.values())
	# Deux variantes de même nom : l'étiquette les distingue.
	return sorted(
		((e, "%s (%s)" % (nom, e) if tous.count(nom) > 1 else nom) for e, nom in noms.items()),
		key=lambda langue: langue[1].lower())


def panneauDesReglages(parStore, chercher):
	"""Le panneau « Discord App Access » des paramètres de NVDA (demande du joueur, 16/12). Fait à la demande :
	gui et wx ne sont pas là dans les essais. parStore : les cases et les boutons des mises à jour sont cachés, le
	Store s'en charge. chercher(preversions) : lancée par les deux boutons (joueur, 27/12)."""
	import importlib
	import wx
	from gui import guiHelper, nvdaControls, settingsDialogs
	# Déclare aussi les réglages de la nouvelle application, même si Discord n'a pas encore été ouvert.
	reglages = importlib.import_module("appModules._discordReglages")

	class PanneauDiscordAppAccess(settingsDialogs.SettingsPanel):
		# Nom de l'extension, pas traduit.
		title = "Discord App Access"

		def makeSettings(self, settingsSizer):
			aide = guiHelper.BoxSizerHelper(self, sizer=settingsSizer)
			# Translators: checkbox in the Discord App Access settings panel.
			self.caseNavigation = aide.addItem(wx.CheckBox(self, label=_("Use &browse mode in the new Discord app")))
			self.caseNavigation.SetValue(config.conf[SECTION]["browseMode"])
			# (réglage, valeurs dans l'ordre de la liste, liste) : enregistrés ensemble dans onSave.
			self.listes = []
			self._liste(
				# Translators: list in the Discord App Access settings panel: where NVDA goes when another channel is opened.
				aide, _("Focus when a channel &opens:"), reglages.CLE_ARRIVEE, reglages.ARRIVEES,
				# Translators: a choice for where the focus goes when a Discord channel opens.
				[_("In the message field"),
				# Translators: a choice for where the focus goes when a Discord channel opens.
				_("On the last message"),
				# Translators: a choice for where the focus goes when a Discord channel opens: the add-on does not move it.
				_("Where Discord puts it")])
			self.caseNouveaux = aide.addItem(wx.CheckBox(
				# Translators: checkbox in the Discord App Access settings panel (new Discord app).
				self, label=_("Read &new messages of the open channel automatically")))
			self.caseNouveaux.SetValue(config.conf[SECTION]["readNewMessages"])
			self._liste(
				# Translators: list in the Discord App Access settings panel: what NVDA does when a message arrives.
				aide, _("&Announce new messages as:"), reglages.CLE_ANNONCE, reglages.ANNONCES,
				# Translators: a choice for how new Discord messages are announced.
				[_("Author and text"),
				# Translators: a choice for how new Discord messages are announced.
				_("Author only"),
				# Translators: a choice for how new Discord messages are announced: a short beep, no speech.
				_("Sound only")])
			self.nombreMaximal = aide.addLabeledControl(
				# Translators: number field in the Discord App Access settings panel.
				_("&Maximum number of new messages read at once:"), nvdaControls.SelectOnFocusSpinCtrl,
				min=1, max=reglages.MAXIMUM_LE_PLUS_GRAND, initial=reglages.reglage(reglages.CLE_MAXIMUM))
			self._liste(
				# Translators: list in the Discord App Access settings panel: where long new messages are cut.
				aide, _("&Length of new messages:"), reglages.CLE_LONGUEUR, reglages.LONGUEURS,
				# Translators: a choice for the length of new messages: they are read in full.
				[_("Whole message")] + [
					# Translators: a choice for the length of new messages; {count} is a number such as 200.
					_("At most {count} characters").format(count=longueur) for longueur in reglages.LONGUEURS[1:]])
			self._liste(
				# Translators: list in the Discord App Access settings panel: when the time of a message is spoken.
				aide, _("Message t&ime:"), reglages.CLE_HEURE, reglages.HEURES,
				# Translators: a choice for when the time of a message is spoken.
				[_("Never"),
				# Translators: a choice for when the time of a message is spoken: with NVDA+alt+i and NVDA+alt+o.
				_("When reading messages again"),
				# Translators: a choice for when the time of a message is spoken: also when a new message is read.
				_("Always")])
			self.caseEcriture = aide.addItem(wx.CheckBox(
				# Translators: checkbox in the Discord App Access settings panel (new Discord app).
				self, label=_("Report who is &typing in the open conversation")))
			self.caseEcriture.SetValue(config.conf[SECTION]["reportTyping"])
			langues = languesDuCorrecteur(reglages.reglage(reglages.CLE_LANGUE))
			self._liste(
				# Translators: list in the Discord App Access settings panel; the choices after the first are language names.
				aide, _("Spell &checker language:"), reglages.CLE_LANGUE, [""] + [etiquette for etiquette, _nom in langues],
				# Translators: first choice of the spell checker language.
				[_("Automatic (NVDA's language)")] + [nom for _etiquette, nom in langues])
			self.caseAncres = aide.addItem(wx.CheckBox(
				# Translators: checkbox in the Discord App Access settings panel (new Discord app).
				self, label=_("Use anc&hors on channels and servers (experimental)")))
			self.caseAncres.SetValue(reglages.reglage(reglages.CLE_ANCRES))
			self.caseMiseAJour = None
			if not parStore:
				self.caseMiseAJour = aide.addItem(wx.CheckBox(
					# Translators: checkbox in the Discord App Access settings panel.
					self, label=_("Check for &updates on GitHub automatically")))
				self.caseMiseAJour.SetValue(config.conf[SECTION]["autoCheck"])
				self.casePreversions = aide.addItem(wx.CheckBox(
					# Translators: checkbox in the Discord App Access settings panel (GitHub test versions).
					self, label=_("Also offer &pre-release versions (test versions)")))
				self.casePreversions.SetValue(config.conf[SECTION]["preReleases"])
				# Translators: button in the Discord App Access settings panel: looks for a new stable version now.
				stable = aide.addItem(wx.Button(self, label=_("Check for a &stable update")))
				stable.Bind(wx.EVT_BUTTON, lambda evt: chercher(False))
				# Translators: button in the Discord App Access settings panel: looks for a new test version now.
				preversion = aide.addItem(wx.Button(self, label=_("Check for a pre-&release")))
				preversion.Bind(wx.EVT_BUTTON, lambda evt: chercher(True))

		casePreversions = None

		def _liste(self, aide, nom, cle, valeurs, textes):
			liste = aide.addLabeledControl(nom, wx.Choice, choices=textes)
			actuelle = reglages.reglage(cle)
			liste.SetSelection(valeurs.index(actuelle) if actuelle in valeurs else 0)
			self.listes.append((cle, valeurs, liste))

		def onSave(self):
			for cle, valeurs, liste in self.listes:
				reglages.changerReglage(cle, valeurs[liste.GetSelection()])
			reglages.changerReglage(reglages.CLE_MAXIMUM, self.nombreMaximal.GetValue())
			reglages.changerReglage(reglages.CLE_ANCRES, self.caseAncres.IsChecked())
			avant = config.conf[SECTION]["browseMode"]
			config.conf[SECTION]["browseMode"] = self.caseNavigation.IsChecked()
			config.conf[SECTION]["readNewMessages"] = self.caseNouveaux.IsChecked()
			config.conf[SECTION]["reportTyping"] = self.caseEcriture.IsChecked()
			if self.caseMiseAJour is not None:
				config.conf[SECTION]["autoCheck"] = self.caseMiseAJour.IsChecked()
			if self.casePreversions is not None:
				config.conf[SECTION]["preReleases"] = self.casePreversions.IsChecked()
			if avant != config.conf[SECTION]["browseMode"]:
				try:
					reglages.appliquer()
				except Exception:
					log.error("discordAppAccess : mode navigation non appliqué", exc_info=True)

	return PanneauDiscordAppAccess


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	_panneau = None

	def __init__(self):
		super().__init__()
		self._enCours = False
		self._boite = None
		self._chemin = os.path.join(globalVars.appArgs.configPath, FICHIER_ETAT)
		extension = _extension()
		if not globalVars.appArgs.secure:
			try:
				from gui import settingsDialogs
				self._panneau = panneauDesReglages(
					extension is not None and installeeParLeStore(extension.name), self.chercherMaintenant)
				settingsDialogs.NVDASettingsDialog.categoryClasses.append(self._panneau)
			except Exception:
				log.error("discordAppAccess : panneau des réglages non ajouté", exc_info=True)
		if globalVars.appArgs.secure or extension is None:
			log.info("discordAppAccess : pas de recherche de mise à jour (mode sécurisé ou extension introuvable)")
			return
		if installeeParLeStore(extension.name):
			log.info("discordAppAccess : installée par l'Add-on Store, mises à jour laissées au Store")
			return
		self._minuteur = core.callLater(DELAI_DEMARRAGE, self._reveil)
		try:
			effacerVieuxTelechargements(tempfile.gettempdir(), time.time())
		except Exception:
			log.debugWarning("discordAppAccess : anciens téléchargements non effacés", exc_info=True)

	_minuteur = None
	_termine = False
	# Adresse du fichier -> empreinte SHA-256 annoncée par GitHub (ou None).
	_empreintes = {}

	def terminate(self):
		"""Extensions rechargées (NVDA+ctrl+F3) ou désactivées : plus de réveil, plus de boîte ni d'annonce de
		cette instance (audit 1.3.4 : elle continuait de chercher chaque heure à côté de la nouvelle)."""
		self._termine = True
		if self._panneau is not None:
			try:
				from gui import settingsDialogs
				settingsDialogs.NVDASettingsDialog.categoryClasses.remove(self._panneau)
			except Exception:
				log.debugWarning("discordAppAccess : panneau des réglages non retiré", exc_info=True)
			self._panneau = None
		for minuteur in (self._minuteur, self._minuteurEssai):
			try:
				if minuteur is not None:
					minuteur.Stop()
			except Exception:
				log.debugWarning("discordAppAccess : minuteur de mise à jour non arrêté", exc_info=True)
		self._minuteur = self._minuteurEssai = None
		boite = self._boite
		if boite is not None:
			try:
				# Comme Échap ; _repondre voit _termine et ne note aucun report.
				boite.choisir(DEMAIN) if isinstance(boite, BoiteFaiteMain) else boite.Close()
			except Exception:
				log.debugWarning("discordAppAccess : boîte de mise à jour non fermée", exc_info=True)
		super().terminate()

	_demarrage = True

	def _reveil(self):
		self._minuteur = None
		if self._termine:
			return
		demarrage, self._demarrage = self._demarrage, False
		self._essaisFaits = 0
		self._chercherSiVoulu(demarrage)
		self._minuteur = core.callLater(DELAI_REVEIL, self._reveil)

	def _chercherSiVoulu(self, demarrage):
		try:
			etat = lireEtat(self._chemin)
			if not config.conf[SECTION]["autoCheck"]:
				log.info("discordAppAccess : recherche automatique désactivée")
			elif doitChercher(time.time(), etat["lastCheck"], etat["postponedUntil"], demarrage):
				self.chercher(False)
		except Exception:
			log.error("discordAppAccess : réveil de la recherche impossible", exc_info=True)

	_minuteurEssai = None
	_essaisFaits = 0
	_echecLe = 0

	def _programmerUnEssai(self):
		"""La recherche automatique n'a pas pu joindre GitHub."""
		if self._termine or self._minuteurEssai is not None or self._essaisFaits >= NOUVEAUX_ESSAIS:
			return
		self._essaisFaits += 1
		self._echecLe = time.time()
		self._minuteurEssai = core.callLater(DELAI_NOUVEL_ESSAI, self._nouvelEssai)

	def _nouvelEssai(self):
		self._minuteurEssai = None
		if not self._termine and lireEtat(self._chemin)["lastCheck"] <= self._echecLe:
			# Une recherche a réussi entre-temps (demandée par l'utilisateur) : la question ne revient pas (relecture du 27/12).
			self._chercherSiVoulu(True)

	# La recherche note sa date depuis son fil, la réponse son report depuis celui de NVDA.
	_verrou = threading.Lock()

	def _noter(self, cle, valeur):
		try:
			with self._verrou:
				etat = lireEtat(self._chemin)
				etat[cle] = valeur
				ecrireEtat(self._chemin, etat)
		except Exception:
			log.error("discordAppAccess : état de la recherche non enregistré", exc_info=True)

	# Recherche demandée pendant une autre : (preversions,), lancée juste après, pour que chacune ait sa réponse.
	_enAttente = None

	def chercherMaintenant(self, preversions=None):
		"""Recherche demandée par l'utilisateur : touche, ou boutons du panneau (joueur, 27/12)."""
		extension = _extension()
		if extension is not None and installeeParLeStore(extension.name):
			# Translators: the user asked for an update check, but the add-on was installed from NVDA's Add-on Store.
			ui.message(_("Discord App Access is updated by the Add-on Store"))
			return
		# Translators: announced when the user starts an update check.
		ui.message(_("Checking for updates"))
		self.chercher(True, preversions)

	def chercher(self, demande, preversions=None):
		"""demande : l'utilisateur a lancé la recherche lui-même (il entend toujours une réponse).
		preversions : vrai ou faux pour cette recherche seulement ; None, comme la case du panneau."""
		extension = _extension()
		if self._termine or extension is None or installeeParLeStore(extension.name):
			# Règle du Store : une extension qui en vient n'est mise à jour que par lui, même si l'on donne une touche à la
			# recherche (audit 1.4.2).
			return
		if self._enCours:
			if demande:
				self._enAttente = (preversions,)
			return
		self._enCours = True
		threading.Thread(target=self._chercher, args=(extension, demande, preversions), daemon=True).start()

	def _suivante(self):
		attente, self._enAttente = self._enAttente, None
		if attente is not None:
			self.chercher(True, *attente)

	def _chercher(self, extension, demande, preversions=None):
		try:
			selonLaCase = bool(config.conf[SECTION]["preReleases"])
			if preversions is None:
				preversions = selonLaCase
			if preversions:
				publication = meilleurePublication(json.loads(_lireAdresse(API_TOUTES).decode("utf-8")), True) or {}
			else:
				publication = json.loads(_lireAdresse(API).decode("utf-8"))
			version = publication.get("tag_name") or ""
			preversion = bool(publication.get("prerelease"))
			adresse = fichierDeLaVersion(publication)
			self._empreintes[adresse] = empreinteDuFichier(publication, adresse)
			locale = extension.version
			if preversions or not selonLaCase:
				# Une recherche de version stable seule ne remplace pas l'automatique, préversions comprises.
				self._noter("lastCheck", time.time())
			enAttente = versionInstallee(extension.name)
			if not plusRecente(enAttente, locale):
				enAttente = None
			if enAttente and adresse and not plusRecente(version, enAttente):
				log.info("discordAppAccess : %s déjà installée, elle attend la relance de NVDA (%s tourne encore)" % (
					enAttente, locale))
				if demande:
					core.callLater(
						# Translators: the update is installed, NVDA was not restarted yet. {version} is its version.
						0, ui.message, _("Discord App Access {version} is already installed, restart NVDA to use it").format(
							version=enAttente))
			elif adresse and plusRecente(version, locale):
				log.info("discordAppAccess : version %s disponible (installée : %s, préversion : %s)" % (
					version, locale, preversion))
				core.callLater(0, self._proposer, version, locale, adresse, preversion, demande)
			else:
				log.info("discordAppAccess : à jour (%s, dernière publiée : %s)" % (locale, version))
				if demande:
					# Translators: the add-on is already the latest version; {version} is its version.
					core.callLater(0, ui.message, _("Discord App Access is up to date ({version})").format(version=locale))
		except Exception as erreur:
			log.warning("discordAppAccess : recherche de mise à jour impossible", exc_info=True)
			if not demande and isinstance(erreur, OSError) and not isinstance(erreur, urllib.error.HTTPError):
				# Pas de réseau. GitHub qui répond par une erreur (trop de demandes) : attendre le réveil.
				core.callLater(0, self._programmerUnEssai)
			if demande:
				# Translators: the update check failed (no network, GitHub unreachable...).
				core.callLater(0, ui.message, _("Discord App Access: could not check for updates"))
		finally:
			self._enCours = False
			core.callLater(0, self._suivante)

	def _proposer(self, version, locale, adresse, preversion=False, demande=False):
		if self._termine:
			return
		if self._boite is not None:
			# Une question est déjà ouverte, peut-être derrière les paramètres : elle revient devant, mais jamais
			# pour la recherche automatique, qui prendrait le focus sans qu'on ait rien demandé.
			if demande:
				self._remettreDevant()
			return
		if preversion:
			# Translators: asks to install a new test version. {new} and {old} are version numbers.
			question = _(
				"Discord App Access pre-release {new} is available (installed: {old}).\n"
				"Pre-releases are less tested and may have more bugs than stable versions.\n"
				"Download and install it now?"
			).format(new=version, old=locale)
		else:
			# Translators: asks to install a new version. {new} and {old} are version numbers.
			question = _(
				"Discord App Access version {new} is available (installed: {old}).\n"
				"Download and install it now?"
			).format(new=version, old=locale)
		# Translators: title of the update dialog.
		titre = _("Discord App Access update")
		auChoix = lambda reponse: self._repondre(reponse, version, adresse)  # noqa: E731
		try:
			self._boite = boiteDeNVDA(titre, question, auChoix, demande)
		except Exception:
			log.error("discordAppAccess : boîte de NVDA impossible, fenêtre de remplacement", exc_info=True)
			self._boite = None
		# La question est dite par nous, au focus du premier bouton (voir event_gainFocus).
		self._question = question.replace("\n", " ")
		self._focusDedans = self._questionDite = False
		if self._boite is None:
			self._boite = BoiteFaiteMain(titre, question, auChoix, demande)
			self._hwndBoite = self._boite.GetHandle()
			self._boite.montrer()
			log.info("discordAppAccess : boîte de mise à jour ouverte (fenêtre de remplacement)")
		else:
			self._hwndBoite = self._boite.GetHandle()
			log.info("discordAppAccess : boîte de mise à jour de NVDA ouverte")
		core.callLater(SECOURS_ANNONCE, self._annonceDeSecours, titre)

	def _remettreDevant(self):
		try:
			boite = self._boite
			(boite.fenetre if isinstance(boite, BoiteFaiteMain) else boite).Raise()
			log.info("discordAppAccess : boîte de mise à jour déjà ouverte, remise devant")
		except Exception:
			log.debugWarning("discordAppAccess : boîte de mise à jour non remise devant", exc_info=True)

	# Constaté le 13/12/2026 : NVDA lit le titre de la boîte puis le bouton, jamais son texte (ni la version).
	# On dit donc la question nous-mêmes au moment où le focus entre dans la boîte : titre, question, bouton.
	# À chaque fois qu'il y entre, pas en passant d'un bouton à l'autre : dite une seule fois, elle était perdue si la boîte
	# s'ouvrait session verrouillée ou si l'on allait voir ailleurs avant de répondre (audit 1.4.2).
	_hwndBoite = None
	_question = None
	_focusDedans = _questionDite = False

	def _estDansLaBoite(self, obj):
		if not self._hwndBoite:
			return False
		try:
			import winUser

			fenetre = obj.windowHandle
			return bool(fenetre) and winUser.getAncestor(fenetre, winUser.GA_ROOT) == self._hwndBoite
		except Exception:
			return False

	def event_gainFocus(self, obj, nextHandler):
		dedans = bool(self._question) and self._estDansLaBoite(obj)
		if dedans and not self._focusDedans:
			self._questionDite = True
			ui.message(self._question)
		self._focusDedans = dedans
		nextHandler()

	def _annonceDeSecours(self, titre):
		"""Si le focus n'est jamais entré dans la boîte, on dit tout de même titre et question."""
		if self._question and self._boite is not None and not self._questionDite:
			log.info("discordAppAccess : focus absent de la boîte, annonce de secours")
			ui.message("%s. %s" % (titre, self._question))

	def _repondre(self, reponse, version, adresse):
		self._boite = None
		self._hwndBoite = None
		self._question = None
		if self._termine:
			# Boîte fermée par terminate, pas par le joueur : aucun report noté (relecture du 16/12 : Close()
			# passait par « Demain » et reportait la question d'un jour).
			log.info("discordAppAccess : boîte de mise à jour %s fermée avec l'extension" % version)
			return
		if reponse != INSTALLER and getattr(core, "_hasShutdownBeenTriggered", False):
			# NVDA ferme ses fenêtres en s'arrêtant, avant terminate : ce n'est pas une réponse, la question
			# revient au démarrage suivant.
			log.info("discordAppAccess : question sur la mise à jour %s fermée par l'arrêt de NVDA" % version)
			return
		log.info("discordAppAccess : réponse à la mise à jour %s : %s" % (version, reponse))
		maintenant = time.time()
		report = apresLaReponse(reponse, maintenant)
		if report is not None:
			if reponse == DEMAIN:
				# Recherche demandée pendant un report de 7 jours, puis fenêtre fermée : le report tombait à un jour (audit 1.4.2).
				report = max(report, reportEnCours(lireEtat(self._chemin)["postponedUntil"], maintenant))
			self._noter("postponedUntil", report)
		if reponse != INSTALLER:
			return
		# Translators: the new version is being downloaded.
		ui.message(_("Downloading Discord App Access {version}").format(version=version))
		threading.Thread(target=self._telecharger, args=(version, adresse), daemon=True).start()

	def _telecharger(self, version, adresse):
		try:
			donnees = _lireAdresse(adresse)
			if not fichierIntact(donnees, self._empreintes.get(adresse)):
				# Audit 1.3.4 : fichier abîmé ou remplacé en route, jamais installé.
				raise ValueError("empreinte SHA-256 différente de celle annoncée par GitHub")
			dossier = tempfile.mkdtemp(prefix=PREFIXE_TELECHARGEMENT)
			chemin = os.path.join(dossier, "discordAppAccess-%s.nvda-addon" % re.sub(r"[^\w.]", "", version))
			with open(chemin, "wb") as f:
				f.write(donnees)
		except Exception:
			log.error("discordAppAccess : téléchargement impossible", exc_info=True)
			# Translators: the download of the new version failed.
			core.callLater(0, ui.message, _("Discord App Access: download failed"))
			return
		log.info("discordAppAccess : %s téléchargée, installation de %s" % (version, chemin))
		import wx
		# Comme un clic sur la boîte de NVDA : hors de tout script ou minuteur (boîtes de NVDA ensuite).
		wx.CallAfter(self._installer, chemin)

	def _installer(self, chemin):
		"""Installe par NVDA lui-même (gui.addonGui.handleRemoteAddonInstall : ce que fait NVDA quand on ouvre un
		.nvda-addon) : sa fenêtre de confirmation, puis le redémarrage. Audit 1.3.4 : os.startfile passait par
		l'association de fichiers de Windows, qui peut viser une autre installation de NVDA (NVDA portable), et
		un échec n'était pas dit."""
		if self._termine:
			return
		try:
			from gui import addonGui
			addonGui.handleRemoteAddonInstall(chemin)
			return
		except Exception:
			log.error("discordAppAccess : installation par NVDA impossible, ouverture du fichier", exc_info=True)
		try:
			os.startfile(chemin)
		except Exception:
			log.error("discordAppAccess : fichier de la mise à jour impossible à ouvrir", exc_info=True)
			# Translators: the downloaded update could not be installed; {path} is where the file is.
			ui.message(_("Discord App Access: installation failed, the file is in {path}").format(path=chemin))

	@script(
		# Translators: input gesture description.
		description=_("Discord App Access: check for updates on GitHub"),
		category="Discord",
	)
	def script_chercherMiseAJour(self, gesture):
		self.chercherMaintenant()

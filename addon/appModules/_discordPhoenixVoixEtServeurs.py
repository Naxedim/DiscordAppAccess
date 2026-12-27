# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : ping et serveurs, lus directement dans la fenêtre.

NVDA+alt+p lit le ping (deux appuis : ouvre « Détails de la voix », lit tout et la referme) ; Ctrl+6 ouvre le 6e serveur (la touche ne
marche pas dans Phoenix avec un clavier où 6 donne « - »). Par UIAutomation, sans la page du mode navigation.
"""

import re

import addonHandler
import core
import ui
from logHandler import log

try:
	from ._discordCommun import repond
except ImportError:
	from _discordCommun import repond

addonHandler.initTranslation()

# Classe des infobulles que Phoenix garde dans l'arbre (la même que dans _discordPhoenixPage).
CLASSES_IGNOREES = {"mana-tooltip-text"}
# NVDA+alt+p : la fenêtre des détails de la voix s'ouvre en moins d'une seconde (essai du 15/12).
DELAI_PING = 200
ESSAIS_PING = 10
# Au plus tant de niveaux descendus dans l'arbre de Phoenix (bouton des détails de la voix, dossiers de serveurs).
PROFONDEUR_MAX = 8


def _enfantsUIA(marcheur, element):
	enfant = marcheur.GetFirstChildElement(element)
	while enfant:
		yield enfant
		enfant = marcheur.GetNextSiblingElement(enfant)


def _fenetresUIA(marcheur, racine):
	import UIAHandler
	return [e for e in _enfantsUIA(marcheur, racine) if e.CurrentControlType == UIAHandler.UIA_WindowControlTypeId]


def boutonDesDetailsDeLaVoix(marcheur, racine, profondeur=PROFONDEUR_MAX):
	"""Le bouton « Détails de la voix » du panneau du bas, ou None si l'on n'est pas en vocal. Structure seulement
	(relevé du 15/12) : le panneau est le groupe qui contient des interrupteurs (micro, son) ; en vocal, il contient
	aussi le lien du salon, et son premier bouton ouvre la fenêtre des détails de la connexion."""
	import UIAHandler
	pile = [(racine, 0)]
	while pile:
		element, niveau = pile.pop()
		enfants = list(_enfantsUIA(marcheur, element))
		types = [e.CurrentControlType for e in enfants]
		# Au moins deux interrupteurs (micro et son) : pas un message avec une réaction (bouton bascule seul).
		if element.CurrentControlType == UIAHandler.UIA_GroupControlTypeId and sum(
			1 for e, t in zip(enfants, types) if t == UIAHandler.UIA_ButtonControlTypeId
			and e.GetCurrentPropertyValue(UIAHandler.UIA_IsTogglePatternAvailablePropertyId)
		) >= 2:
			if UIAHandler.UIA_HyperlinkControlTypeId not in types:
				return None
			return enfants[types.index(UIAHandler.UIA_ButtonControlTypeId)]
		if niveau < profondeur:
			pile.extend((e, niveau + 1) for e in reversed(enfants))
	return None


def lignesDuPing(marcheur, fenetre):
	"""Les lignes de la connexion dans la fenêtre des détails : les textes simples de son document, sauf le premier
	(nom du serveur de voix) et ceux qui contiennent un lien (conseil de dépannage) ; les lignes sans chiffre
	(« Chiffré de bout en bout ») non plus."""
	import UIAHandler
	client = UIAHandler.handler.clientObject
	# FindAll plutôt que le parcours enfant par enfant : dans NVDA, ce parcours ne rendait aucun texte du document
	# (journal du 15/12) alors que de l'extérieur il en trouve huit.
	trouves = fenetre.FindAll(
		UIAHandler.TreeScope_Descendants,
		client.CreatePropertyCondition(UIAHandler.UIA_ControlTypePropertyId, UIAHandler.UIA_TextControlTypeId),
	)
	textes = []
	for numero in range(trouves.Length if trouves else 0):
		element = trouves.GetElement(numero)
		avecEnfant = bool(element.FindFirst(UIAHandler.TreeScope_Children, client.CreateTrueCondition()))
		textes.append((element.CurrentName or "", avecEnfant))
	# Debug : noms de salons et de serveurs (données personnelles, audit 1.3.4), hors du journal normal.
	log.debug("discordAppAccess : ping, textes de la fenêtre %r" % textes)
	textes = [nom for nom, avecEnfant in textes if not avecEnfant]
	return [t.replace("\xa0", " ") for t in textes[1:] if any(c.isdigit() for c in t)]


def pingAffiche(marcheur, bouton):
	"""Le ping (« 13 ms ») que Phoenix 2.0.102170 garde dans l'infobulle placée juste après le bouton « Détails de la
	voix », affichée ou non (8 relevés du 26/12 en vocal) ; None s'il n'y est pas."""
	import UIAHandler
	suivant = marcheur.GetNextSiblingElement(bouton)
	if not suivant or suivant.CurrentControlType != UIAHandler.UIA_TextControlTypeId:
		return None
	texte = (suivant.CurrentName or "").replace("\xa0", " ").strip()
	return texte if suivant.CurrentClassName in CLASSES_IGNOREES and any(c.isdigit() for c in texte) else None


def _identifiant(element):
	try:
		return tuple(element.GetRuntimeId())
	except Exception:
		return None


def ditLePing(lignes, ping):
	"""Vrai si ces lignes sont celles des détails de la voix : un nombre suivi de l'unité du ping (« ms » de l'infobulle, dans
	la langue de Discord), ou à défaut d'un pourcentage (perte de paquets)."""
	unite = re.sub(r"[\d\s.,]+", "", ping or "") or "%"
	return any(re.search(r"\d\s*%s(?!\w)" % re.escape(unite), ligne) for ligne in lignes)


def lirePing(fenetre, details=False):
	"""NVDA+alt+p : le ping, lu directement (demande du joueur, 26/12 : comme dans l'ancien Discord, sans rien ouvrir).
	details (deux appuis), ou si l'infobulle n'est pas là : toutes les lignes de la fenêtre « Détails de la voix », ouverte
	par Invoke (sans toucher au focus), lue, refermée par Invoke si elle était fermée (essais de l'assistant, 15/12)."""
	import UIAHandler
	client = UIAHandler.handler.clientObject
	marcheur = client.RawViewWalker
	racine = client.ElementFromHandle(fenetre)
	bouton = boutonDesDetailsDeLaVoix(marcheur, racine)
	if bouton is None:
		# Translators: the ping command was used while not connected to a voice channel.
		ui.message(_("Not connected to a voice channel"))
		return
	ping = pingAffiche(marcheur, bouton)
	if ping and not details:
		ui.message(ping)
		return
	avant = _fenetresUIA(marcheur, racine)
	log.debug("discordAppAccess : ping, racine %r, bouton %r, fenêtres avant %d" % (
		racine.CurrentName, bouton.CurrentName, len(avant)))
	# Une fenêtre est déjà ouverte : celle des détails se lit et reste ouverte ; une autre (messages épinglés, boîte de
	# réception) n'a rien à dire du ping (audit 1.4.2 : ses lignes chiffrées étaient lues à la place).
	for ouverte in reversed(avant):
		lignes = lignesDuPing(marcheur, ouverte)
		if ditLePing(lignes, ping):
			ui.message(", ".join(lignes))
			return
	connues = [_identifiant(ouverte) for ouverte in avant]
	nouvelles = lambda: [e for e in _fenetresUIA(marcheur, racine) if _identifiant(e) not in connues]
	invoquer = lambda: bouton.GetCurrentPattern(UIAHandler.UIA_InvokePatternId).QueryInterface(
		UIAHandler.IUIAutomationInvokePattern).Invoke()
	invoquer()

	def lire(essai=0):
		if not repond(fenetre):
			# Discord figé pendant l'attente de la fenêtre (relecture du 16/12) : aucune lecture, NVDA attendrait
			# avec lui. La fenêtre reste ouverte : Discord ne répondrait pas à Invoke non plus.
			# Translators: the new Discord app is frozen; the command could not read it.
			ui.message(_("Discord is not responding"))
			return
		try:
			fenetres = nouvelles()
			lignes = lignesDuPing(marcheur, fenetres[-1]) if fenetres else []
			# Journal (joueur, 15/12 : « Ping unavailable » alors que la fenêtre s'ouvre) : ce qui est vu.
			log.debug("discordAppAccess : ping, essai %d, %d fenêtre(s), enfants %r, lignes %r" % (
				essai, len(fenetres),
				[(e.CurrentControlType, e.CurrentName) for e in _enfantsUIA(marcheur, fenetres[-1])] if fenetres else None,
				lignes))
			if not lignes and essai < ESSAIS_PING:
				core.callLater(DELAI_PING, lire, essai + 1)
				return
			if lignes:
				ui.message(", ".join(lignes))
			else:
				ui.message(_("Ping unavailable"))
			if fenetres:
				invoquer()
		except Exception:
			log.warning("discordAppAccess : ping illisible", exc_info=True)
			ui.message(_("Ping unavailable"))
			# Fenêtre ouverte par l'extension : refermée aussi en cas d'erreur (audit 1.3.4).
			# Seulement si elle est encore là : Invoke l'ouvrirait sinon.
			try:
				if nouvelles():
					invoquer()
			except Exception:
				log.debugWarning("discordAppAccess : fenêtre du ping non refermée", exc_info=True)

	core.callLater(DELAI_PING, lire)


def ouvrirServeur(fenetre, rang):
	"""Ouvre l'élément de ce rang (0 = « Messages privés ») du premier niveau de la liste des serveurs de la fenêtre
	de Phoenix, par la sélection UIA (Phoenix ouvre le serveur sélectionné, essai du 15/12 ; pas de touche
	envoyée : Ctrl est encore tenu). Lu directement dans la fenêtre, pas dans la page du mode navigation, qui peut
	ne pas être prête. Rend le rang ouvert, ou None (écrit au journal)."""
	import UIAHandler
	client = UIAHandler.handler.clientObject
	racine = client.ElementFromHandle(fenetre)
	arbre = racine.FindFirst(
		UIAHandler.TreeScope_Descendants,
		client.CreatePropertyCondition(UIAHandler.UIA_ControlTypePropertyId, UIAHandler.UIA_TreeControlTypeId),
	)
	if not arbre:
		log.info("discordAppAccess : Ctrl+6, liste des serveurs introuvable")
		return None
	# Enfants de la liste : « Messages privés », le groupe des MP non lus s'il y en a, le groupe des serveurs, puis
	# deux éléments (ajouter, découvrir). Voir premierNiveauDesServeurs.
	marcheur = client.RawViewWalker
	TREEITEM = UIAHandler.UIA_TreeItemControlTypeId

	def elementsDuGroupe(groupe, profondeur=0):
		trouves = []
		enfant = marcheur.GetFirstChildElement(groupe)
		while enfant:
			if enfant.CurrentControlType == TREEITEM:
				trouves.append(enfant)
			elif profondeur < PROFONDEUR_MAX:
				trouves.extend(elementsDuGroupe(enfant, profondeur + 1))
			enfant = marcheur.GetNextSiblingElement(enfant)
		return trouves

	blocs = []
	enfant = marcheur.GetFirstChildElement(arbre)
	while enfant:
		blocs.append(enfant if enfant.CurrentControlType == TREEITEM else elementsDuGroupe(enfant))
		enfant = marcheur.GetNextSiblingElement(enfant)
	# Chargés ici : les repères ne sont pas chargés avec le module (essais de l'ancienne partie sans leurs rôles).
	import importlib
	premierNiveau = importlib.import_module("appModules._discordPhoenixReperes").premierNiveauDesServeurs(blocs)
	if len(premierNiveau) <= rang:
		log.info("discordAppAccess : Ctrl+6, liste des serveurs trop courte (%d)" % len(premierNiveau))
		return None
	element = premierNiveau[rang]
	motif = element.GetCurrentPattern(UIAHandler.UIA_SelectionItemPatternId).QueryInterface(
		UIAHandler.IUIAutomationSelectionItemPattern)
	motif.Select()
	log.info("discordAppAccess : Ctrl+6, élément %d de la liste des serveurs ouvert" % (rang + 1))
	return rang


def caractereDeLaTouche(vk):
	"""Le caractère que donne la touche sans Maj dans la disposition du clavier actuelle (« - » pour 6 en AZERTY)."""
	import ctypes
	code = ctypes.windll.user32.MapVirtualKeyW(vk, 2) & 0xFFFF  # MAPVK_VK_TO_CHAR
	return chr(code) if code else ""


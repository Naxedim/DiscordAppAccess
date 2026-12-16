# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : ping et serveurs, lus directement dans la fenêtre.

NVDA+alt+p ouvre « Détails de la voix », lit le ping et la referme ; Ctrl+6 ouvre le 6e serveur (la touche ne
marche pas dans Phoenix avec un clavier où 6 donne « - »). Par UIAutomation, sans la page du mode navigation.
"""

import addonHandler
import core
import ui
from logHandler import log

try:
	from ._discordCommun import repond
except ImportError:
	from _discordCommun import repond

addonHandler.initTranslation()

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


def lirePing(fenetre):
	"""NVDA+alt+p : Phoenix ne montre le ping que dans la fenêtre « Détails de la voix » (l'ancien Discord le
	montrait dans le panneau du bas). Ouverte par Invoke (sans toucher au focus), lue, refermée par Invoke si elle
	était fermée (essais de l'assistant, 15/12)."""
	import UIAHandler
	client = UIAHandler.handler.clientObject
	marcheur = client.RawViewWalker
	racine = client.ElementFromHandle(fenetre)
	bouton = boutonDesDetailsDeLaVoix(marcheur, racine)
	if bouton is None:
		# Translators: the ping command was used while not connected to a voice channel.
		ui.message(_("Not connected to a voice channel"))
		return
	avant = len(_fenetresUIA(marcheur, racine))
	log.debug("discordAppAccess : ping, racine %r, bouton %r, fenêtres avant %d" % (
		racine.CurrentName, bouton.CurrentName, avant))
	invoquer = lambda: bouton.GetCurrentPattern(UIAHandler.UIA_InvokePatternId).QueryInterface(
		UIAHandler.IUIAutomationInvokePattern).Invoke()
	if avant == 0:
		invoquer()

	def lire(essai=0):
		if not repond(fenetre):
			# Discord figé pendant l'attente de la fenêtre (relecture du 16/12) : aucune lecture, NVDA attendrait
			# avec lui. La fenêtre reste ouverte : Discord ne répondrait pas à Invoke non plus.
			# Translators: the new Discord app is frozen; the command could not read it.
			ui.message(_("Discord is not responding"))
			return
		try:
			fenetres = _fenetresUIA(marcheur, racine)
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
			if avant == 0 and fenetres:
				invoquer()
		except Exception:
			log.warning("discordAppAccess : ping illisible", exc_info=True)
			ui.message(_("Ping unavailable"))
			if avant == 0:
				# Fenêtre ouverte par l'extension : refermée aussi en cas d'erreur (audit 1.3.4).
				# Seulement si elle est encore là : Invoke l'ouvrirait sinon.
				try:
					if len(_fenetresUIA(marcheur, racine)) > avant:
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
	# Les serveurs ne sont pas enfants directs de la liste (groupes entre les deux : journal du 15/12, 3 enfants) :
	# tous les éléments de la liste, sauf ceux d'un dossier (un élément de liste parmi leurs parents).
	elements = arbre.FindAll(
		UIAHandler.TreeScope_Descendants,
		client.CreatePropertyCondition(UIAHandler.UIA_ControlTypePropertyId, UIAHandler.UIA_TreeItemControlTypeId),
	)
	marcheur = client.RawViewWalker
	premierNiveau = []
	for numero in range(elements.Length if elements else 0):
		element = elements.GetElement(numero)
		if not _dansUnDossier(client, marcheur, element, arbre, UIAHandler.UIA_TreeItemControlTypeId):
			premierNiveau.append(element)
			if len(premierNiveau) > rang:
				break
	if len(premierNiveau) <= rang:
		log.info("discordAppAccess : Ctrl+6, liste des serveurs trop courte (%d)" % len(premierNiveau))
		return None
	element = premierNiveau[rang]
	motif = element.GetCurrentPattern(UIAHandler.UIA_SelectionItemPatternId).QueryInterface(
		UIAHandler.IUIAutomationSelectionItemPattern)
	motif.Select()
	log.info("discordAppAccess : Ctrl+6, élément %d de la liste des serveurs ouvert" % (rang + 1))
	return rang


def _dansUnDossier(client, marcheur, element, arbre, typeElement):
	"""Vrai si un élément de liste se trouve entre cet élément et la liste (serveur rangé dans un dossier)."""
	parent = marcheur.GetParentElement(element)
	for _pas in range(PROFONDEUR_MAX):
		if not parent or client.CompareElements(parent, arbre):
			return False
		if parent.CurrentControlType == typeElement:
			return True
		parent = marcheur.GetParentElement(parent)
	return False


def caractereDeLaTouche(vk):
	"""Le caractère que donne la touche sans Maj dans la disposition du clavier actuelle (« - » pour 6 en AZERTY)."""
	import ctypes
	code = ctypes.windll.user32.MapVirtualKeyW(vk, 2) & 0xFFFF  # MAPVK_VK_TO_CHAR
	return chr(code) if code else ""


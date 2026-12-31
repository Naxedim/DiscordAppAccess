# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : ancres sur des salons et des serveurs. EXPÉRIMENTAL.

Demande du joueur (31/12) : marquer des salons et des serveurs, les retrouver dans une boîte de dialogue, et passer de l'un à
l'autre en déplaçant le focus. Désactivé par défaut (réglage anchors) ; rien d'autre dans l'extension ne dépend de ce
fichier, sauf les quatre touches de _discordPhoenix et la case du panneau.

Ce que Phoenix donne (relevé du 31/12) :
- salon écrit ou message privé : lien « sidebar-channel » (AutomationId), dont la valeur est l'adresse
  /channels/SERVEUR/SALON : elle ne change pas quand le salon est renommé ;
- salon vocal : bouton « sidebar-channel », sans adresse. Reconnu à son nom ; jamais ouvert d'ici, ce serait s'y connecter ;
- serveur : élément « rail-guild », avec seulement un nom, précédé des non lus et suivi de l'appel vocal en cours, dans la
  langue de Discord (« Message non lu, NOM, Appel vocal actif »). Le nom seul vient du titre de la fenêtre, donc du serveur ouvert.
Un salon hors de la vue ou dans une catégorie repliée n'est pas dans l'arbre : la liste est parcourue à la molette ; une
catégorie n'est jamais dépliée.

Les ancres sont dans la configuration de NVDA (FICHIER), sur l'ordinateur seulement : elles contiennent des noms.
"""

import itertools
import json
import os
import re
import time

import addonHandler
import api
import core
import globalVars
import ui
from logHandler import log

from appModules._discordCommun import (
	_lire, auPremierPlan, avertir, messageDeMolette, posterMessages, rectangle, repond, titreSansCompteur, PIXELS_PAR_CRAN,
)

addonHandler.initTranslation()

FICHIER = "discordAppAccess-anchors.json"
SERVEUR, SALON, VOCAL = "server", "channel", "voice"
# Le « serveur » des messages privés dans une adresse.
PRIVES = "@me"
ADRESSE = re.compile(r"^/channels/(@me|\d+)/(\d+)$")

UIA_AUTOMATION_ID = 30011
UIA_CONTROL_TYPE = 30003
UIA_VALUE = 30045
UIA_IS_SELECTED = 30079
UIA_ARIA_PROPERTIES = 30102
TYPE_LIEN = 50005
TYPE_TEXTE = 50020
TYPE_GROUPE = 50026
TREE_SCOPE_CHILDREN = 2
TREE_SCOPE_DESCENDANTS = 4

# Millisecondes entre deux regards pendant un trajet, et après un défilement de la liste des salons.
PAS = 100
PAS_DEFILEMENT = 180
# Après l'ouverture d'un serveur ou d'un salon : Phoenix a planté sur des lectures faites pendant qu'il refait sa fenêtre
# (15/12). Une première attente, puis des regards plus espacés.
PAS_APRES_OUVERTURE = 600
PAS_OUVERTURE = 300
# Secondes : retour de Discord au premier plan, ouverture d'un serveur, liste des salons au complet, trajet entier.
ATTENTE_PREMIER_PLAN = 2.0
ATTENTE_SERVEUR = 8.0
ATTENTE_LISTE = 1.0
ATTENTE_TOTALE = 30.0
# Salon demandé à Discord et toujours pas ouvert au bout de ce temps : le focus va dessus, Entrée l'ouvrira.
ATTENTE_OUVERTURE = 3.0
# Crans pour remonter tout en haut de la liste des salons.
CRANS_TOUT_EN_HAUT = 200
DEFILEMENTS_MAX = 80
DELAI_ANNONCE = 150
# Secondes sans que l'arrivée dans un salon prenne le focus (Trajet._sansArrivee) : pendant l'ouverture du serveur, puis une fois
# le focus sur l'ancre. L'extension voit le changement de salon jusqu'à une demi-seconde après Discord.
SANS_ARRIVEE_TRAJET = 10.0
SANS_ARRIVEE_ANCRE = 2.0


# --- Les noms et les ancres, sans rien demander à Discord ---

def _propre(texte):
	return (texte or "").replace("\xa0", " ").strip()


def porteLeNom(nomDansLaListe, nom):
	"""Vrai si l'élément de la liste des serveurs est ce serveur, avec ou sans ses non lus devant et « , Appel vocal actif »
	derrière (relevé du 31/12 au soir : le nom ne finissait plus celui de l'élément, le serveur n'était pas reconnu)."""
	nom = _propre(nom)
	return bool(nom) and re.search(r"(?:^|[\W_])" + re.escape(nom) + r"(?:$|\s*[,،、，])", _propre(nomDansLaListe)) is not None


def rangDuServeur(noms, nom):
	"""Le rang du serveur dans la liste : le nom entre deux virgules d'abord, puis le plus court. None s'il n'y est pas."""
	def ordre(rang):
		vu = _propre(noms[rang])
		return (re.search(r"(?:^|[,،、，]\s*)" + re.escape(_propre(nom)), vu) is None, len(vu))
	return min((rang for rang, vu in enumerate(noms) if porteLeNom(vu, nom)), key=ordre, default=None)


def _corpsDuTitre(titre):
	return re.sub(r" - Discord$", "", _propre(titreSansCompteur(titre)))


def nomDuServeurOuvert(nomDansLaListe, titre):
	"""Le nom du serveur ouvert, sans ses non lus : la fin du titre (« #salon | SERVEUR - Discord ») qui est aussi dans le nom de
	son élément dans la liste. Un nom peut contenir « | » : la plus longue fin d'abord. None si rien ne va."""
	morceaux = _corpsDuTitre(titre).split(" | ")
	for debut in range(len(morceaux)):
		nom = " | ".join(morceaux[debut:])
		if porteLeNom(nomDansLaListe, nom):
			return nom
	return None


def nomDuSalon(nomComplet, textes):
	"""Le nom du salon seul, sans « (salon textuel) » ni non lus : le texte de l'élément suivi d'une parenthèse dans son nom."""
	complet = _propre(nomComplet)
	for texte in map(_propre, textes):
		if texte and re.search(r"(?:^|\W)" + re.escape(texte) + r"\s*(?:[(（]|$)", complet):
			return texte
	return complet


def cle(ancre):
	"""Ce qui fait que deux ancres sont la même : l'adresse si Discord la donne, sinon le nom et le serveur."""
	if ancre.get("adresse"):
		return ancre["adresse"]
	return (ancre["genre"], ancre.get("guilde") or ancre["serveur"], ancre["nom"])


def estIci(ancre, serveur, guilde):
	"""Vrai si l'ancre est celle du serveur ouvert ou d'un de ses salons (ou un message privé quand ils sont ouverts)."""
	if ancre.get("guilde") and guilde:
		return ancre["guilde"] == guilde
	return ancre["serveur"] == serveur


def tour(ancres, serveur, guilde):
	"""Les ancres du serveur ouvert, lui compris s'il est marqué : NVDA+alt+q et w n'en sortent pas (joueur, 31/12), seule la
	liste des ancres change de serveur."""
	return [a for a in rangees(ancres, serveur, guilde) if estIci(a, serveur, guilde)]


def voisine(ancres, derniere, sens):
	"""L'ancre suivante (sens 1) ou précédente (-1) de la dernière demandée, en boucle."""
	cles = [cle(a) for a in ancres]
	if derniere not in cles:
		return ancres[0 if sens > 0 else -1]
	return ancres[(cles.index(derniere) + sens) % len(ancres)]


def _groupement(ancres):
	"""La fonction qui donne le groupe (nom du serveur, numéro) d'une de ces ancres. Par le numéro du serveur : son nom peut
	manquer, avoir changé ou servir à deux serveurs."""
	numeros = {a["serveur"]: a["guilde"] for a in ancres if a["serveur"] and a.get("guilde")}
	noms = {a["guilde"]: a["serveur"] for a in ancres if a["serveur"] and a.get("guilde")}

	def groupe(ancre):
		numero = ancre.get("guilde") or numeros.get(ancre["serveur"], "")
		return noms.get(numero, ancre["serveur"]), numero
	return groupe


def rangees(ancres, serveur, guilde):
	"""Le serveur ouvert d'abord, puis serveur par serveur, le serveur avant ses salons."""
	groupe = _groupement(ancres)

	def ordre(ancre):
		nom, numero = groupe(ancre)
		return (not estIci(ancre, serveur, guilde), nom.casefold(), nom, numero, ancre["genre"] != SERVEUR, ancre["nom"].casefold())
	return sorted(ancres, key=ordre)


def branches(ancres, serveur, guilde):
	"""Pour la boîte de dialogue, en arborescence (joueur, 31/12) : une liste de (serveur, marqué, ses salons). serveur est une
	ancre, faite ici s'il n'est pas marqué lui-même : Entrée dessus l'ouvre aussi."""
	resultat = []
	for (nom, numero), groupe in itertools.groupby(rangees(ancres, serveur, guilde), key=_groupement(ancres)):
		groupe = list(groupe)
		marques = [ancre for ancre in groupe if ancre["genre"] == SERVEUR]
		tete = marques[0] if marques else {
			"genre": SERVEUR, "nom": nom, "serveur": nom, "guilde": numero or None, "adresse": None}
		# Le nom du serveur, quand une autre ancre le connaît : sans lui, le salon ne peut pas être atteint d'ailleurs.
		resultat.append((tete, bool(marques), [dict(a, serveur=nom) for a in groupe if a["genre"] != SERVEUR]))
	return resultat


def libelleDeBranche(serveur, marque):
	if serveur.get("guilde") == PRIVES:
		# Translators: in the tree of Discord anchors, the branch that holds the anchors on direct messages.
		return _("Direct messages")
	if marque:
		# Translators: in the tree of Discord anchors, a server that has an anchor itself.
		return _("{name}, anchored server").format(name=serveur["nom"])
	# Translators: in the tree of Discord anchors, a server whose name is not known.
	return serveur["nom"] or _("Unknown server")


def libelleDeFeuille(ancre):
	"""Le salon sous son serveur : le nom du serveur est déjà dans la branche."""
	if ancre["genre"] == VOCAL:
		# Translators: in the tree of Discord anchors, a voice channel under its server.
		return _("{name}, voice channel").format(name=ancre["nom"])
	return ancre["nom"]


def libelle(ancre):
	nom, serveur = ancre["nom"], ancre["serveur"]
	if ancre["genre"] == SERVEUR:
		# Translators: an entry of the anchor list: {name} is a Discord server.
		return _("{name}, server").format(name=nom)
	if ancre["genre"] == VOCAL:
		# Translators: an entry of the anchor list: {name} is a voice channel of the Discord server {server}.
		return _("{name}, voice channel, {server}").format(name=nom, server=serveur)
	if ancre.get("guilde") == PRIVES:
		# Translators: an entry of the anchor list: {name} is a person or a group.
		return _("{name}, direct messages").format(name=nom)
	return "%s, %s" % (nom, serveur) if serveur else nom


# --- Le fichier ---

def _chemin():
	return os.path.join(globalVars.appArgs.configPath, FICHIER)


def _valable(ancre):
	return (
		isinstance(ancre, dict) and ancre.get("genre") in (SERVEUR, SALON, VOCAL)
		and isinstance(ancre.get("nom"), str) and isinstance(ancre.get("serveur"), str)
		and all(ancre.get(champ) is None or isinstance(ancre[champ], str) for champ in ("adresse", "guilde"))
	)


def charger():
	"""Les ancres enregistrées. Un fichier abîmé est mis de côté : le prochain enregistrement ne l'efface pas."""
	chemin = _chemin()
	try:
		with open(chemin, encoding="utf-8") as f:
			lues = json.load(f)
		return [ancre for ancre in lues["anchors"] if _valable(ancre)]
	except FileNotFoundError:
		return []
	except (ValueError, KeyError, TypeError):
		log.warning("discordAppAccess : fichier des ancres illisible, gardé à côté", exc_info=True)
		os.replace(chemin, chemin + ".bad")
		return []


def enregistrer(ancres):
	provisoire = _chemin() + ".tmp"
	with open(provisoire, "w", encoding="utf-8") as f:
		json.dump({"version": 1, "anchors": ancres}, f, ensure_ascii=False, indent=1)
	os.replace(provisoire, _chemin())


def basculer(ancre):
	"""Ajoute l'ancre, ou la retire si elle y est déjà. Vrai si elle est ajoutée."""
	ancres = charger()
	restent = [a for a in ancres if cle(a) != cle(ancre)]
	ajoutee = len(restent) == len(ancres)
	enregistrer(restent + [ancre] if ajoutee else restent)
	return ajoutee


def remettreLesNoms(ancres, serveur, guilde):
	"""Le nom du serveur ouvert dans ses ancres : enregistrées sans lui, ou serveur renommé depuis. Rend toutes les ancres."""
	perimees = [a for a in ancres if guilde != PRIVES and a.get("guilde") == guilde and a["serveur"] != serveur]
	if not serveur or not guilde or not perimees:
		return ancres
	for ancre in perimees:
		ancre["serveur"] = serveur
		if ancre["genre"] == SERVEUR:
			ancre["nom"] = serveur
	enregistrer(ancres)
	log.info("discordAppAccess : nom du serveur remis dans %d ancre(s)" % len(perimees))
	return ancres


# --- La fenêtre de Discord ---

class Salon:
	"""Un salon de la liste. adresse : None pour un salon vocal."""

	def __init__(self, element):
		self.element = element
		vu = ADRESSE.match(element.GetCurrentPropertyValue(UIA_VALUE) or "")
		self.adresse = vu.group(0) if vu else None
		self.guilde = vu.group(1) if vu else None
		self.courant = "current=page" in (element.GetCurrentPropertyValue(UIA_ARIA_PROPERTIES) or "")

	def nom(self, fenetre):
		textes = fenetre.tous(self.element, UIA_CONTROL_TYPE, TYPE_TEXTE, TREE_SCOPE_CHILDREN)
		return nomDuSalon(self.element.CurrentName, [texte.CurrentName for texte in textes])


class Fenetre:
	"""La fenêtre de Phoenix, lue directement : marche aussi sans le mode navigation."""

	def __init__(self, fenetre):
		import UIAHandler
		self.uia = UIAHandler
		self.client = UIAHandler.handler.clientObject
		self.racine = self.client.ElementFromHandle(fenetre)

	def tous(self, element, propriete, valeur, portee=TREE_SCOPE_DESCENDANTS):
		trouves = element.FindAll(portee, self.client.CreatePropertyCondition(propriete, valeur))
		return [trouves.GetElement(rang) for rang in range(trouves.Length)] if trouves else []

	def salons(self):
		vus = [Salon(e) for e in self.tous(self.racine, UIA_AUTOMATION_ID, "sidebar-channel")]
		if vus:
			return vus
		# Messages privés : au cas où leurs liens ne porteraient pas ce nom. Pas les liens d'un message, d'une autre forme.
		liens = [Salon(e) for e in self.tous(self.racine, UIA_CONTROL_TYPE, TYPE_LIEN)]
		return [lien for lien in liens if lien.guilde == PRIVES]

	def serveurs(self):
		return self.tous(self.racine, UIA_AUTOMATION_ID, "rail-guild")

	def accueil(self):
		return next(iter(self.tous(self.racine, UIA_AUTOMATION_ID, "rail-home")), None)

	def lieu(self, salons):
		"""(serveur ouvert, son numéro) ; ("", PRIVES) dans les messages privés ; numéro None s'il n'est pas donné."""
		guilde = next((salon.guilde for salon in salons if salon.guilde), None)
		if guilde == PRIVES:
			return "", PRIVES
		for element in self.serveurs():
			if choisi(element):
				return nomDuServeurOuvert(element.CurrentName, self.racine.CurrentName) or "", guilde
		return "", guilde or PRIVES

	def stable(self, salons):
		"""Le salon ouvert de la liste est-il celui du titre ? Non pendant un changement de serveur : le titre et le serveur
		choisi changent avant les salons, le nom de l'un irait avec le numéro de l'autre."""
		titre = self.racine.CurrentName or ""
		return any(salon.courant and salon.nom(self) in titre for salon in salons)

	def motif(self, element, numero, interface):
		return element.GetCurrentPattern(numero).QueryInterface(interface)

	def choisir(self, element):
		"""Ouvre un serveur, comme Ctrl+6 (ouvrirServeur)."""
		self.motif(element, self.uia.UIA_SelectionItemPatternId, self.uia.IUIAutomationSelectionItemPattern).Select()

	def invoquer(self, element):
		self.motif(element, self.uia.UIA_InvokePatternId, self.uia.IUIAutomationInvokePattern).Invoke()

	def marque(self, element, niveaux=5):
		"""(AutomationId, élément) du salon ou du serveur qui contient cet élément, sinon (None, None)."""
		marcheur = self.client.RawViewWalker
		for _rang in range(niveaux):
			if not element:
				break
			nom = element.CurrentAutomationId
			if nom in ("sidebar-channel", "rail-guild"):
				return nom, element
			element = marcheur.GetParentElement(element)
		return None, None


def choisi(element):
	return element.GetCurrentPropertyValue(UIA_IS_SELECTED) is True


class ServeurFerme(Exception):
	"""Un serveur pas ouvert : son nom seul n'est pas connu."""


def ancreIci(fenetre, element=None):
	"""L'ancre de ce qui est sous le curseur (salon ou serveur), sinon du salon ouvert. None s'il n'y en a pas."""
	salons = fenetre.salons()
	serveur, guilde = fenetre.lieu(salons)
	marque, vu = fenetre.marque(element) if element else (None, None)
	if marque == "rail-guild":
		nom = nomDuServeurOuvert(vu.CurrentName, fenetre.racine.CurrentName) if choisi(vu) else None
		if nom is None:
			raise ServeurFerme()
		return {"genre": SERVEUR, "nom": nom, "serveur": nom, "guilde": guilde, "adresse": None}
	salon = Salon(vu) if marque else next((s for s in salons if s.courant and s.adresse), None)
	if salon is None:
		return _ancreDapresLesMessages(fenetre, serveur, guilde)
	return {
		"genre": SALON if salon.adresse else VOCAL, "nom": salon.nom(fenetre), "serveur": serveur,
		"guilde": salon.guilde or guilde, "adresse": salon.adresse}


def _ancreDapresLesMessages(fenetre, serveur, guilde):
	"""Salon ouvert, absent de la liste (hors de la vue) : son numéro est dans celui de ses messages, son nom dans le titre."""
	if guilde is None:
		return None
	for element in fenetre.tous(fenetre.racine, UIA_CONTROL_TYPE, TYPE_GROUPE):
		vu = re.match(r"chat-messages-(\d+)-\d+$", element.CurrentAutomationId or "")
		if vu:
			break
	else:
		return None
	nom = _corpsDuTitre(fenetre.racine.CurrentName)
	if serveur and nom.endswith(" | " + serveur):
		nom = nom[:-len(serveur) - 3]
	return {
		"genre": SALON, "nom": nom.lstrip("#@") or nom, "serveur": serveur, "guilde": guilde,
		"adresse": "/channels/%s/%s" % (guilde, vu.group(1))}


# --- Le trajet jusqu'à une ancre ---

# Un seul trajet à la fois : une nouvelle commande arrête le précédent. _derniere : clé de la dernière ancre atteinte ou
# demandée par NVDA+alt+q et w, même introuvable : sinon l'appui suivant la redemandait sans fin.
_trajet = None
_derniere = None


class Trajet:
	"""Va jusqu'à l'ancre, par petits pas : jamais d'attente sur le fil de NVDA.

	ouvrir faux (NVDA+alt+q et w) : seulement le focus, jamais un autre serveur ni un autre salon."""

	def __init__(self, fenetre, ancre, ouvrir):
		self.hwnd, self.ancre, self.ouvrir = fenetre, ancre, ouvrir
		self.debut = time.monotonic()
		self.devant = self.rappele = False
		self.serveurDemandeA = self.listeVueA = self.ouvertureA = None
		self.defilements, self.enBas, self.vus = 0, 0, None

	def partir(self):
		global _trajet
		_trajet = self
		self._pas()

	def _plusTard(self, delai=PAS):
		core.callLater(delai, self._pas)

	def _finir(self, message=None):
		global _trajet
		_trajet = None
		if message:
			ui.message(message)

	def _sansArrivee(self, duree):
		"""Le serveur ouvert pour un salon vocal montre aussi un salon écrit : son champ pour écrire prenait le focus 50 ms après
		l'ancre (joueur, 31/12). duree 0 : l'arrivée dans un salon reprend normalement."""
		from appModules._discordPhoenixObjets import documentPhoenixDuFocus
		document = documentPhoenixDuFocus()
		if document is not None:
			document.arriveeSansFocus(duree)

	def _echec(self, raison):
		if self.serveurDemandeA is not None:
			self._sansArrivee(0)
		log.info("discordAppAccess : ancre non atteinte, %s" % raison)
		# Translators: the channel or server of the chosen anchor could not be found in Discord.
		self._finir(_("Anchor not found: its category may be collapsed, or it no longer exists"))

	def _pas(self):
		if _trajet is not self:
			return
		try:
			self._avancer()
		except Exception:
			avertir("discordAppAccess : trajet vers une ancre interrompu")
			self._echec("erreur")

	def _avancer(self):
		ecoule = time.monotonic() - self.debut
		if not auPremierPlan(self.hwnd):
			if self.devant:
				log.info("discordAppAccess : ancre abandonnée, Discord n'est plus au premier plan")
				self._finir()
			elif ecoule > ATTENTE_PREMIER_PLAN:
				self._echec("Discord n'est pas revenu au premier plan")
			else:
				if not self.rappele:
					import winUser
					self.rappele = True
					winUser.setForegroundWindow(self.hwnd)
				self._plusTard()
			return
		self.devant = True
		if not repond(self.hwnd):
			# Discord se fige souvent en ouvrant un serveur.
			if ecoule > ATTENTE_TOTALE:
				# Translators: the new Discord app is frozen; the command could not read it.
				self._finir(_("Discord is not responding"))
			else:
				self._plusTard()
			return
		fenetre = Fenetre(self.hwnd)
		if self.ancre["genre"] == SERVEUR:
			self._versLeServeur(fenetre)
		elif self.ouvertureA is not None:
			self._controler(fenetre)
		else:
			self._versLeSalon(fenetre, ecoule)

	def _element(self, fenetre):
		"""L'élément du serveur de l'ancre dans la liste des serveurs, ou None."""
		if self.ancre.get("guilde") == PRIVES:
			return fenetre.accueil()
		serveurs = fenetre.serveurs()
		rang = rangDuServeur([element.CurrentName for element in serveurs], self.ancre["serveur"])
		return serveurs[rang] if rang is not None else None

	def _versLeServeur(self, fenetre):
		element = self._element(fenetre)
		if element is None:
			self._echec("serveur absent de la liste")
		elif self.ouvrir and not choisi(element):
			fenetre.choisir(element)
			self._arrive()
		else:
			self._focus(fenetre, element)

	def _trouver(self, fenetre, salons):
		if self.ancre.get("adresse"):
			return next((salon for salon in salons if salon.adresse == self.ancre["adresse"]), None)
		return next((s for s in salons if s.adresse is None and s.nom(fenetre) == self.ancre["nom"]), None)

	def _bonneListe(self, fenetre, salons):
		"""La liste montrée est-elle celle du serveur de l'ancre ? Discord change le serveur choisi avant ses salons."""
		guildes = {salon.guilde for salon in salons if salon.guilde}
		if guildes and self.ancre.get("guilde"):
			return self.ancre["guilde"] in guildes
		element = self._element(fenetre)
		return element is not None and choisi(element)

	def _versLeSalon(self, fenetre, ecoule):
		salons = fenetre.salons()
		maintenant = time.monotonic()
		if not self._bonneListe(fenetre, salons):
			if not self.ouvrir:
				self._echec("autre serveur ouvert")
			elif self.serveurDemandeA is None:
				element = self._element(fenetre)
				if element is None:
					self._echec("serveur absent de la liste")
					return
				if self.ancre["genre"] == VOCAL:
					self._sansArrivee(SANS_ARRIVEE_TRAJET)
				fenetre.choisir(element)
				self.serveurDemandeA = maintenant
				self._plusTard(PAS_APRES_OUVERTURE)
			elif maintenant - self.serveurDemandeA > ATTENTE_SERVEUR:
				self._echec("serveur pas ouvert à temps")
			else:
				self._plusTard(PAS_OUVERTURE)
			return
		salon = self._trouver(fenetre, salons)
		if salon is not None:
			if self.ouvrir and self.ancre["genre"] == SALON and not salon.courant:
				fenetre.invoquer(salon.element)
				self.ouvertureA = maintenant
				self._plusTard(PAS_APRES_OUVERTURE)
			else:
				self._focus(fenetre, salon.element)
			return
		if self.listeVueA is None:
			self.listeVueA = maintenant
		if self.serveurDemandeA is not None and maintenant - self.listeVueA < ATTENTE_LISTE:
			# Serveur à peine ouvert : ses salons arrivent.
			self._plusTard(PAS_OUVERTURE)
		elif ecoule > ATTENTE_TOTALE or not self._defiler(salons):
			self._echec("salon absent de la liste")
		else:
			self._plusTard(PAS_DEFILEMENT)

	def _defiler(self, salons):
		"""Parcourt la liste des salons : tout en haut, puis vers le bas. Faux au bout, ou s'il n'y a rien à parcourir."""
		from appModules._discordPhoenixEcriture import listeQuiContient
		liste = listeQuiContient(salons[0].element) if salons else None
		if liste is None or self.defilements >= DEFILEMENTS_MAX:
			return False
		vus = [salon.adresse or salon.element.CurrentName for salon in salons]
		if self.defilements >= 2:
			# La même vue deux fois de suite : le bas de la liste. Une seule : Discord n'a peut-être pas fini de défiler.
			self.enBas = self.enBas + 1 if vus == self.vus else 0
			if self.enBas >= 2:
				return False
		self.vus = vus
		gauche, haut, droite, bas = rectangle(liste)
		if bas <= haut or droite <= gauche:
			return False
		# Moins que la hauteur visible : aucun salon n'est sauté.
		crans = CRANS_TOUT_EN_HAUT if self.defilements == 0 else -max(1, (bas - haut) * 2 // 3 // PIXELS_PAR_CRAN)
		self.defilements += 1
		posterMessages(self.hwnd, [messageDeMolette((gauche + droite) // 2, (haut + bas) // 2, crans)])
		return True

	def _controler(self, fenetre):
		"""Le salon demandé est-il ouvert ? Le focus suit alors le réglage d'arrivée dans un salon."""
		salon = self._trouver(fenetre, fenetre.salons())
		if salon is None or salon.courant:
			self._arrive()
		elif time.monotonic() - self.ouvertureA > ATTENTE_OUVERTURE:
			log.info("discordAppAccess : salon d'une ancre pas ouvert par Discord, focus dessus")
			self._focus(fenetre, salon.element)
		else:
			self._plusTard(PAS_OUVERTURE)

	def _arrive(self):
		global _derniere
		_derniere = cle(self.ancre)
		log.info("discordAppAccess : ancre atteinte en %d ms, %d défilements" % (
			(time.monotonic() - self.debut) * 1000, self.defilements))
		self._finir()

	def _focus(self, fenetre, element):
		from appModules import _discordPhoenixActions as actions
		from appModules._discordPhoenixObjets import documentPhoenixDuFocus
		objet = api.getFocusObject()
		ancien = _lire(objet, "UIAElement")
		document = documentPhoenixDuFocus()
		if self.serveurDemandeA is not None:
			self._sansArrivee(SANS_ARRIVEE_ANCRE)
		self._arrive()
		if ancien is not None and fenetre.client.CompareElements(ancien, element):
			# Déjà le focus : aucun événement ne viendrait. Le curseur du mode navigation y revient, et l'ancre est dite.
			if document is not None and not document.passThrough:
				document.curseurSurLeFocus(objet)
			ui.message(libelle(self.ancre))
			return
		if document is not None:
			# Un focus voulu : ni pris pour un caprice de Discord (_focusParasite), ni de quoi quitter le mode navigation.
			document._derniereToucheDeNavigation = 0
			document._sansFormulaireJusqua = time.monotonic() + actions.DUREE_SANS_FORMULAIRE
		element.SetFocus()
		core.callLater(DELAI_ANNONCE, actions.annoncerLeFocus, element, self.hwnd)


# --- Les commandes ---

def _elementDuCurseur():
	"""L'élément du curseur en mode navigation, sinon celui du focus."""
	from appModules._discordPhoenixObjets import documentPhoenixDuFocus
	document = documentPhoenixDuFocus()
	objet = _lire(document, "currentFocusableNVDAObject") if document is not None and not document.passThrough else None
	return _lire(objet or api.getFocusObject(), "UIAElement")


def commandeAncrer(hwnd):
	"""Ajoute ou retire l'ancre de l'élément du curseur, sinon du salon ouvert."""
	try:
		ancre = ancreIci(Fenetre(hwnd), _elementDuCurseur())
	except ServeurFerme:
		# Translators: an anchor can only be put on the server that is open in Discord.
		ui.message(_("Open this server first, then add the anchor"))
		return
	if ancre is None:
		# Translators: there is nothing here on which an anchor can be put.
		ui.message(_("No channel or server here"))
		return
	if basculer(ancre):
		# Translators: an anchor was put on a Discord channel or server.
		ui.message(_("Anchor added: {name}").format(name=libelle(ancre)))
	else:
		# Translators: the anchor of a Discord channel or server was removed.
		ui.message(_("Anchor removed: {name}").format(name=libelle(ancre)))


def commandeVoisine(hwnd, sens):
	"""Le focus sur l'ancre suivante ou précédente du serveur ouvert, sans rien ouvrir."""
	global _derniere
	ancres, lieu = _ancresEtLieu(hwnd, charger())
	ancres = tour(ancres, *lieu)
	if not ancres:
		# Translators: there is no anchor in the open Discord server.
		ui.message(_("No anchors on this server"))
		return
	ancre = voisine(ancres, _derniere, sens)
	_derniere = cle(ancre)
	log.info("discordAppAccess : ancre %s demandée, %d sur ce serveur, genre %s" % (
		"suivante" if sens > 0 else "précédente", len(ancres), ancre["genre"]))
	Trajet(hwnd, ancre, ouvrir=False).partir()


def _ancresEtLieu(hwnd, ancres):
	fenetre = Fenetre(hwnd)
	salons = fenetre.salons()
	lieu = fenetre.lieu(salons)
	return remettreLesNoms(ancres, *lieu) if fenetre.stable(salons) else ancres, lieu


def commandeListe(hwnd):
	"""La boîte de dialogue des ancres."""
	ancres = charger()
	if not ancres:
		# Translators: the list of Discord anchors is empty.
		ui.message(_("No anchors saved"))
		return
	ancres, lieu = _ancresEtLieu(hwnd, ancres)
	import wx
	# Après la commande, jamais pendant : une boîte ouverte dans un script bloque le cœur de NVDA (voir _menuCorrecteur).
	wx.CallAfter(_montrerLaListe, hwnd, branches(ancres, *lieu))


_boite = None


def _montrerLaListe(hwnd, arbre):
	global _boite
	if _boite:
		_boite.Raise()
		return
	import gui
	_boite = _fabriquerLaBoite(hwnd, arbre)
	gui.mainFrame.prePopup()
	_boite.Show()
	_boite.Raise()
	_boite.arbre.SetFocus()
	gui.mainFrame.postPopup()


def _fabriquerLaBoite(hwnd, arbre):
	import gui
	import wx
	from gui import guiHelper

	class BoiteDesAncres(wx.Dialog):
		def __init__(self):
			# Translators: title of the dialog that lists the anchors put on Discord channels and servers.
			super().__init__(gui.mainFrame, title=_("Discord anchors"))
			colonne = wx.BoxSizer(wx.VERTICAL)
			aide = guiHelper.BoxSizerHelper(self, orientation=wx.VERTICAL)
			self.arbre = aide.addLabeledControl(
				# Translators: label of the tree in the Discord anchors dialog: the servers, and under each one its channels.
				_("&Anchors:"), wx.TreeCtrl, size=self.FromDIP(wx.Size(400, 300)),
				style=wx.TR_HAS_BUTTONS | wx.TR_LINES_AT_ROOT | wx.TR_HIDE_ROOT | wx.TR_SINGLE)
			racine = self.arbre.AddRoot("")
			for serveur, marque, salons in arbre:
				branche = self.arbre.AppendItem(racine, libelleDeBranche(serveur, marque), data=(serveur, marque))
				for salon in salons:
					self.arbre.AppendItem(branche, libelleDeFeuille(salon), data=(salon, True))
				self.arbre.Expand(branche)
			self.arbre.SelectItem(self.arbre.GetFirstChild(racine)[0])
			self.arbre.Bind(wx.EVT_TREE_ITEM_ACTIVATED, self.ouvrir)
			boutons = guiHelper.ButtonHelper(wx.HORIZONTAL)
			# Translators: button of the Discord anchors dialog: opens the selected channel or server.
			ouvrir = boutons.addButton(self, wx.ID_OK, label=_("&Open"))
			ouvrir.Bind(wx.EVT_BUTTON, self.ouvrir)
			ouvrir.SetDefault()
			# Translators: button of the Discord anchors dialog: removes the selected anchor.
			boutons.addButton(self, label=_("&Remove")).Bind(wx.EVT_BUTTON, self.retirer)
			boutons.addButton(self, wx.ID_CANCEL)
			aide.addItem(boutons)
			colonne.Add(aide.sizer, border=guiHelper.BORDER_FOR_DIALOGS, flag=wx.ALL)
			self.SetSizerAndFit(colonne)
			self.CentreOnScreen()
			self.Bind(wx.EVT_BUTTON, lambda evt: self.fermer(), id=wx.ID_CANCEL)
			self.Bind(wx.EVT_CLOSE, lambda evt: self.fermer())
			self.Bind(wx.EVT_CHAR_HOOK, self.touche)

		def touche(self, evt):
			dansLArbre = self.arbre.HasFocus()
			if dansLArbre and evt.GetKeyCode() == wx.WXK_DELETE:
				self.retirer()
			elif dansLArbre and evt.GetKeyCode() in (wx.WXK_RETURN, wx.WXK_NUMPAD_ENTER):
				# L'arbre garde Entrée pour lui, le bouton par défaut ne la reçoit pas.
				self.ouvrir()
			else:
				evt.Skip()

		def retirer(self, evt=None):
			choix = self.arbre.GetSelection()
			if not choix.IsOk():
				return
			ancre, marque = self.arbre.GetItemData(choix)
			if not marque:
				# Translators: Delete was pressed on a server of the anchor tree: only its channels have anchors.
				ui.message(_("This server has no anchor itself, only its channels do"))
				return
			enregistrer([a for a in charger() if cle(a) != cle(ancre)])
			if self.arbre.ItemHasChildren(choix):
				# Le serveur n'est plus marqué ; il reste, avec ses salons.
				self.arbre.SetItemData(choix, (ancre, False))
				self.arbre.SetItemText(choix, libelleDeBranche(ancre, False))
			else:
				self._oter(choix)
			ui.message(_("Anchor removed: {name}").format(name=libelle(ancre)))
			if self.arbre.GetChildrenCount(self.arbre.GetRootItem()) == 0:
				self.fermer()
				return
			self.arbre.SetFocus()

		def _oter(self, choix):
			"""Retire cet élément, et son serveur s'il n'a plus rien et n'est pas marqué. La sélection va au voisin."""
			branche = self.arbre.GetItemParent(choix)
			if branche != self.arbre.GetRootItem() and not self.arbre.GetItemData(branche)[1] and (
					self.arbre.GetChildrenCount(branche) == 1):
				choix = branche
			voisin = self.arbre.GetNextSibling(choix)
			if not voisin.IsOk():
				voisin = self.arbre.GetPrevSibling(choix)
			if not voisin.IsOk():
				voisin = self.arbre.GetItemParent(choix)
			if voisin.IsOk() and voisin != self.arbre.GetRootItem():
				self.arbre.SelectItem(voisin)
			self.arbre.Delete(choix)

		def ouvrir(self, evt=None):
			choix = self.arbre.GetSelection()
			if not choix.IsOk():
				return
			ancre = self.arbre.GetItemData(choix)[0]
			self.fermer()
			core.callLater(PAS, Trajet(hwnd, ancre, ouvrir=True).partir)

		def fermer(self):
			global _boite
			_boite = None
			self.Destroy()

	return BoiteDesAncres()

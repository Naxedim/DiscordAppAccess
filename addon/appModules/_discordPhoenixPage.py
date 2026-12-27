# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : la page que lit le mode navigation, faite à partir de l'arbre UIAutomation.

Phoenix ne fournit pas de document comme un navigateur : on le fabrique. Chaque élément de l'arbre devient
une ligne (bouton, lien, texte...) ou un conteneur (liste, région), comme le faisait l'ancien Discord.
Ici : les règles d'écriture (construirePage). Ce dont la page est faite (Noeud, Fiche, Page) est dans
_discordPhoenixStructure ; ce qu'on y cherche ensuite (liste des messages, touches rapides) dans
_discordPhoenixReperes. Ce module ne dépend que de controlTypes : il s'essaie sans NVDA (test_phoenix.py).
"""

import bisect
import re

import controlTypes

try:
	from ._discordPhoenixStructure import NOEUDS_MAX, ROLES_REGION, Fiche, Noeud, Page  # noqa: F401 (Fiche : pour les essais)
except ImportError:  # chargé hors du paquet appModules (page_phoenix.py, essais)
	from _discordPhoenixStructure import NOEUDS_MAX, ROLES_REGION, Fiche, Noeud, Page  # noqa: F401

Role = controlTypes.Role
State = controlTypes.State

# Éléments lus en une ligne, avec leur rôle (« bouton », « lien »...). Leurs textes intérieurs ne sont pas relus.
ROLES_FEUILLE = {
	Role.BUTTON, Role.TOGGLEBUTTON, Role.SPLITBUTTON, Role.LINK, Role.EDITABLETEXT, Role.COMBOBOX,
	Role.CHECKBOX, Role.SWITCH, Role.RADIOBUTTON, Role.TREEVIEWITEM, Role.MENUITEM, Role.CHECKMENUITEM,
	Role.RADIOMENUITEM, Role.SLIDER, Role.TAB, Role.GRAPHIC, Role.SEPARATOR, Role.PROGRESSBAR,
	Role.SPINBUTTON,
}
ROLES_BOUTON = {Role.BUTTON, Role.TOGGLEBUTTON, Role.SPLITBUTTON}
# Rôles dont le nom n'est pas le texte affiché : NVDA doit le dire (« zone d'édition Envoyer un message »).
ROLES_NOM_A_DIRE = {Role.EDITABLETEXT, Role.COMBOBOX, Role.SLIDER, Role.SPINBUTTON, Role.PROGRESSBAR}
# Conteneurs annoncés quand on y entre.
ROLES_CONTENEUR = {
	Role.LIST, Role.TREEVIEW, Role.LISTITEM, Role.GROUPING, Role.POPUPMENU, Role.MENUBAR, Role.TOOLBAR,
	Role.TABCONTROL, Role.DIALOG,
}
# Textes d'infobulle que Phoenix garde dans l'arbre (un par serveur dans la liste des serveurs).
CLASSES_IGNOREES = {"mana-tooltip-text"}
# Infobulle affichée en ce moment, sous la souris ou le focus : elle répète le nom d'un bouton ou d'un serveur, tout à la
# fin de la fenêtre, et faisait une dernière ligne qui va et vient (relevés du 26/12).
# Barre de titre que Windows ajoute (« barre de menu Système », Réduire, Restaurer, Fermer) : quatre lignes en tête de
# chaque page, que l'ancien Discord n'avait pas ; ses propres boutons Minimiser, Maximiser et Fermer sont dans la page.
ROLES_IGNORES = {Role.TOOLTIP, Role.TITLEBAR}
# Classe des titres de Phoenix (paramètres du serveur), sans niveau ni rôle de titre dans l'arbre UIA.
CLASSE_TITRE = "mana-heading-named-by-text"
# Un groupe de petits éléments (texte d'un message avec ses émojis) tient sur une seule ligne.
ENFANTS_EN_LIGNE_MAX = 12
# Fenêtre (0) > panneau Discord (1) > grandes parties (2).
PROFONDEUR_REGION = 2


def _champ(role, **valeurs):
	# « states » toujours présent, même vide : NVDA+F7 (processAndLabelStates) fait states.copy() et plantait sur
	# un bouton sans état (audit 1.3.4).
	champ = {"role": role, "states": set()}
	champ.update({cle: valeur for cle, valeur in valeurs.items() if valeur not in (None, "", set())})
	return champ


def champDeFeuille(noeud, libelle, enLigne=False):
	role = noeud.role
	etats = set(noeud.etats)
	if enLigne and role in ROLES_BOUTON:
		# Nom de l'auteur, émoji dans un message : Phoenix les dit tous « réduits » (ils ouvrent une fenêtre).
		etats.discard(State.COLLAPSED)
	if role in ROLES_NOM_A_DIRE:
		# Zone d'édition : son contenu est écrit dans la page ; avec la valeur dans le champ, NVDA le disait deux
		# fois (« Modifier le message, édition, texte, texte », journal du 14/12).
		# Même chose pour les listes déroulantes et les curseurs (« 100% 100% » dans les paramètres, comparaison
		# du 15/12) : la valeur est le texte de la ligne.
		champ = _champ(role, name=libelle, states=etats)
		if libelle:
			champ["alwaysReportName"] = True
		return champ
	# Le nom est déjà le texte de la ligne : NVDA le dirait deux fois (touches rapides, Tab).
	champ = _champ(role, states=etats, value=noeud.valeur)
	if noeud.courant:
		# Le salon ouvert : « page courante », comme dans l'ancien Discord (comparaison du 15/12).
		champ["current"] = controlTypes.IsCurrent.PAGE
	return champ


def champDeConteneur(noeud, profondeur):
	role = noeud.role
	if role not in ROLES_CONTENEUR and (role != Role.WINDOW or profondeur == 0):
		return None
	if role == Role.WINDOW and profondeur > 0:
		# Fenêtre de Phoenix au-dessus de la page (boîte de réception, paramètres, Soundboard, partage
		# d'écran) : une boîte de dialogue, comme dans l'ancien Discord.
		champ = _champ(Role.DIALOG, name=noeud.nom)
		if noeud.nom:
			champ["alwaysReportName"] = True
		return champ
	if (
		role == Role.GROUPING and noeud.nom and profondeur >= PROFONDEUR_REGION
		and (noeud.focalisable or noeud.roleWeb == "article")
	):
		# Un message : dans l'ancien Discord, un article focalisable au même nom (auteur, texte, heure).
		# NVDA ne dit pas son nom en lisant (le contenu suit), comme avant.
		# Dans « Messages non lus » (boîte de réception), c'est l'élément de la liste autour de lui qui est focalisable :
		# l'heure des messages à la suite y manquait, et la touche des articles n'y allait pas (26/12).
		return _champ(Role.ARTICLE, states=set(noeud.etats))
	if role == Role.GROUPING:
		# Seules les régions sont annoncées (touche D) : celles que Phoenix marque, sinon les grandes parties de la
		# fenêtre (serveurs, salons, messages, membres). Les autres groupes répètent leur contenu (un message entier).
		type_ = noeud.roleWeb if noeud.roleWeb in ROLES_REGION else None
		interieure = profondeur > PROFONDEUR_REGION
		if noeud.focalisable or (type_ is None and interieure) or (not noeud.nom and type_ in (None, "region")):
			return None
		if type_ is None:
			type_ = getattr(noeud, "typeRegion", None) or "region"
		premier = noeud.enfants[0] if noeud.enfants else None
		if (
			len(noeud.enfants) > 1 and premier.role == Role.STATICTEXT and premier.nom == noeud.nom
			and ((type_ == "groupe" and _estTexteSimple(premier)) or (type_ == "region" and interieure))
		):
			# Partie qui commence par son titre (« Membre depuis » d'un profil) : le titre la nomme déjà. Pas les
			# régions de la page : « Liste des membres » perdait sa région complémentaire (15/12).
			return None
		if type_ == "region" and interieure and len(noeud.enfants) < 2:
			# Une région autour d'un seul réglage (« Paramètres de la sensibilité... ») répète son nom.
			return None
		# Comme dans Chrome : « region » est une région (rôle REGION), les autres sont des points de repère
		# (« principale région », « navigation région »...), sinon NVDA dit « groupe ».
		if type_ == "groupe":
			champ = _champ(Role.GROUPING, name=noeud.nom, states=set(noeud.etats))
			champ["alwaysReportName"] = True
			return champ
		champ = _champ(Role.REGION if type_ == "region" else Role.LANDMARK, name=noeud.nom, states=set(noeud.etats))
		champ["alwaysReportName"] = True
		champ["landmark"] = type_
		return champ
	if role == Role.LIST:
		elements = _elementsDeListe(noeud) or len(noeud.enfants)
		champ = _champ(role, name=noeud.nom, states=set(noeud.etats) | {State.READONLY})
		champ["_childcontrolcount"] = elements
		return champ
	return _champ(role, name=noeud.nom, states=set(noeud.etats))


def _elementsDeListe(liste):
	"""Le nombre d'éléments d'une liste. Phoenix les met parfois dans un groupe de la liste : la navigation rapide
	(Ctrl+K) était dite « liste avec 1 élément » (26/12)."""
	nombre, pile = 0, [liste]
	while pile:
		for enfant in pile.pop().enfants:
			if enfant.role == Role.LISTITEM:
				nombre += 1
			elif enfant.role in (Role.GROUPING, Role.PANE):
				pile.append(enfant)
	return nombre


def _estTexteSimple(noeud):
	return noeud.role == Role.STATICTEXT and not noeud.enfants


def _estTexteEmboite(noeud):
	"""Texte sans nom qui ne contient que des textes (mise en forme) : le nombre tiré au dé par un bot (« … et
	obtient » puis un texte sans nom qui contient « 17 », puis le bouton 🎲, joueur 15/12) reste dans la phrase.
	Un texte nommé qui en contient d'autres (titre du salon dans l'en-tête) n'en est pas un."""
	return noeud.role == Role.STATICTEXT and not noeud.nom and bool(noeud.enfants) and all(
		_estTexteSimple(e) or _estTexteEmboite(e) for e in noeud.enfants)


def _estUnSigle(noeud, suivant):
	"""« SN » juste avant « Serveur Neutre », dans la barre du haut : l'icône d'un serveur qui n'a pas d'image, faite des
	premières lettres de son nom. Une ligne pour rien (26/12)."""
	if not (_estTexteSimple(noeud) and _estTexteSimple(suivant)) or len(noeud.nom) >= len(suivant.nom):
		return False
	return noeud.nom == re.sub(r"\s", "", re.sub(r"\w+", lambda mot: mot.group(0)[0], suivant.nom.replace("'s ", " ")))


def _estUnePhrase(noeud):
	"""Vrai si le nom de l'élément est la phrase entière dont l'arbre ne donne que des mots, ou rien : l'activité d'un ami
	(« Joue à Jeu », texte « Jeu » ; « Dans un salon vocal (salon) »), son tag de serveur (« Tag du serveur : XX », une
	icône sans nom). L'ancien Discord écrivait la phrase ; la page n'en avait que les mots (26/12)."""
	if not noeud.nom or not noeud.enfants or noeud.focalisable:
		return False
	if noeud.role == Role.STATICTEXT:
		return all(not e.nom and not e.focalisable and not e.enfants for e in noeud.enfants)
	return noeud.role == Role.GROUPING and all(
		_estTexteSimple(e) and not e.niveau and dejaDit(e.nom, noeud.nom) for e in noeud.enfants)


def _suiteDeCarte(noeud):
	"""Carte de lien des paramètres (« Authentification multi-facteurs » : un titre, puis « Activé ») : ce qu'elle dit
	après son titre, textes et liens. Vide pour un simple lien."""
	if noeud.role != Role.LINK or not any(e.niveau for e in noeud.enfants):
		return []
	return [e for e in noeud.enfants if e.nom and not dejaDit(e.nom, noeud.nom)]


def _contient(noeud, role, limite=None):
	"""Vrai si un descendant a ce rôle (et, si limite est donné, se trouve sous un élément de rôle limite)."""
	pile = [(e, limite is None) for e in noeud.enfants]
	while pile:
		courant, dedans = pile.pop()
		if courant.role == role and dedans:
			return True
		pile.extend((e, dedans or courant.role == limite) for e in courant.enfants)
	return False


def _taille(noeud):
	pile = [noeud]
	compte = 0
	while pile:
		courant = pile.pop()
		compte += 1
		pile.extend(courant.enfants)
	return compte


def classerRegions(enfants, dansDialogue=False):
	"""Donne à chaque grande partie que Phoenix ne marque pas lui-même (ROLES_REGION) le type de région de l'ancien
	Discord (page web), d'après sa structure :
	navigation (liste des serveurs, salons du serveur, messages privés), main (le salon : il contient le
	document des messages ; sans document, la plus grande partie qui n'est pas une navigation, comme la page
	Amis), complementary (membres, après le salon) ; les autres restent des régions nommées. La partie juste
	avant le salon est son en-tête (titre de niveau 1). Rien ne dépend des textes de Discord."""
	parties = [e for e in enfants if e.role == Role.GROUPING and e.nom and not e.focalisable]
	principal = next((rang for rang, e in enumerate(parties) if _contient(e, Role.DOCUMENT)), None)
	avecDocument = principal is not None
	if principal is None and not dansDialogue:
		candidates = [
			(rang, _taille(e)) for rang, e in enumerate(parties)
			if not _contient(e, Role.TREEVIEW) and not _contient(e, Role.LINK, Role.LIST)
			# Le panneau du bas (micro, son) n'est jamais la partie principale : dans un salon vocal, c'était
			# la seule candidate (« principale région », titre 1 « Ne plus rendre muet », 15/12).
			and not _contient(e, Role.SWITCH)
		]
		if candidates:
			principal = max(candidates, key=lambda c: c[1])[0]
	for rang, partie in enumerate(parties):
		partie.titreUn = rang == principal and not avecDocument
		if _contient(partie, Role.TREEVIEW):
			partie.typeRegion = "navigation"
		elif principal is not None and rang == principal:
			partie.typeRegion = "main"
		elif (principal is None or rang < principal) and _contient(partie, Role.LINK, Role.LIST):
			partie.typeRegion = "navigation"
		elif principal is not None and rang > principal and _contient(partie, Role.LIST):
			partie.typeRegion = "complementary"
		else:
			# Dans une fenêtre (profil, paramètres), Chrome n'a pas de région : des groupes nommés
			# (« Ton statut personnalisé »).
			partie.typeRegion = "groupe" if dansDialogue else "region"
		partie.enTeteDuSalon = avecDocument and rang == principal - 1


def _enLigne(noeud, dansUnMessage=False):
	"""Vrai si les enfants tiennent sur une ligne : texte d'un message avec émojis, en-tête auteur et heure."""
	if noeud.role == Role.STATICTEXT:
		return True
	if noeud.role != Role.GROUPING or noeud.focalisable or len(noeud.enfants) > ENFANTS_EN_LIGNE_MAX:
		return False
	if not dansUnMessage and any(niveauDonne(e) for e in noeud.enfants):
		# En-tête d'une conversation privée : le titre 1 et les dix boutons étaient une seule ligne, où Entrée n'ouvrait
		# que le premier (26/12).
		return False
	# Éléments d'une arborescence (MP non lus en haut de la liste des serveurs) : un par ligne, comme l'ancien
	# Discord, sinon Entrée sur la ligne n'ouvre que le premier.
	if any(e.role == Role.TREEVIEWITEM for e in noeud.enfants):
		return False
	# Interrupteurs (micro, son) : panneau du bas, jamais un texte de message. En sourdine, Phoenix y ajoute un
	# texte (« Ne plus rendre muet ») et tout le panneau tenait sur une ligne (15/12).
	if any(e.role == Role.SWITCH for e in noeud.enfants):
		return False
	# Un titre (classe de titre de Phoenix) est sur sa ligne.
	if any(e.classe == CLASSE_TITRE for e in noeud.enfants):
		return False
	enfants = noeud.enfants
	# Partie titrée d'un profil (« Membre depuis » + la date, « Note » + la zone) : titre 2 puis le reste sur ses
	# lignes, comme l'ancien Discord.
	if len(enfants) > 1 and _estTexteSimple(enfants[0]) and noeud.nom and enfants[0].nom == noeud.nom:
		return False
	# Badges d'un profil : un lien suivi de sa phrase (« Ancienneté du compte » puis « Ancienneté du compte
	# Séquoia… ») ; l'ancien Discord les lit un par un.
	for avant, apres in zip(enfants, enfants[1:]):
		if avant.role == Role.LINK and avant.nom and _estTexteSimple(apres) and apres.nom.startswith(avant.nom):
			return False
	# Un texte mis en forme suivi d'un retour à la ligne (« Liste des commandes : » en gras, puis la liste) : le
	# nom du message garde ce retour, les lignes restent séparées.
	if any(_estTexteEmboite(e) for e in enfants) and "\n" in noeud.brut.strip():
		return False
	# Un bouton émoji contient son image : il compte quand même pour un petit élément.
	return any(_estTexteSimple(e) for e in noeud.enfants) and all(
		_estTexteSimple(e) or _estTexteEmboite(e) or (e.role in ROLES_FEUILLE and all(not p.enfants and not p.focalisable for p in e.enfants))
		for e in noeud.enfants
	)


def resteDuNom(noeud):
	"""Ce que le nom du noeud dit après le texte de tous ses enfants, ou None.

	Les enfants doivent s'y retrouver dans l'ordre : sinon le nom n'est pas le texte du noeud et rien n'est ajouté.
	"""
	if not noeud.nom:
		return None
	position = 0
	for enfant in noeud.enfants:
		morceau = (enfant.nom or libelleDe(enfant)).strip()
		if not morceau:
			continue
		trouve = noeud.nom.find(morceau, position)
		if trouve < 0:
			return None
		position = trouve + len(morceau)
	if position == 0:
		return None
	reste = noeud.nom[position:].strip()
	# « Dans un salon vocal (salon) » avec seulement « salon » dans l'arbre : il ne reste que la parenthèse
	# fermante, qui faisait une ligne « ) » sur la page Amis (comparaison du 15/12).
	if not re.search(r"\w", reste):
		return None
	return reste


# Date et heure à la fin du nom d'un message (« …, 23:39 », « …, 03/10/2026 16:40 », « …, 11:39 PM »).
HEURE_EN_FIN = re.compile(r"\s*,[^,\n]{0,30}\d{1,2}[:h.]\d{2}(\s*[APap]\.?\s*[Mm]\.?)?\s*$")


HEURE = re.compile(r"\d{1,2}[:h.]\d{2}(\s*[APap]\.?\s*[Mm]\.?)?")


def heureDuNom(nom):
	"""L'heure (sans la date) à la fin du nom d'un message, ou None."""
	fin = HEURE_EN_FIN.search(nom or "")
	if fin is None:
		return None
	heures = list(HEURE.finditer(fin.group(0)))
	return heures[-1].group(0).strip() if heures else None


def _feuilles(noeud):
	"""Les textes des éléments sans enfant, dans l'ordre de l'arbre, blancs réduits à une espace."""
	if not noeud.enfants:
		if noeud.nom:
			yield " ".join(noeud.nom.split())
		return
	for enfant in noeud.enfants:
		yield from _feuilles(enfant)


class _NomDeMessage:
	"""Le texte d'un message tel que le dit le nom de l'article (« Auteur , texte , 10:07 »), complet, alors que l'arbre
	perd des morceaux. Les places (débuts et fins) sont celles de « texte », où tout blanc est une espace : Phoenix met
	« \\n\\n » dans l'arbre et une espace à sa place dans le nom (16/12), et l'inverse."""

	def __init__(self, brut):
		heure = HEURE_EN_FIN.search(brut)
		auteur = brut.find(" , ")
		self.brut = brut[auteur + 3 if auteur >= 0 else 0:heure.start() if heure else len(brut)]
		self.texte = " ".join(self.brut.split())
		self.mots = None

	def retirerDeLaFin(self, texte):
		"""Le texte ne compte plus s'il finit le nom : aperçu d'un lien, que la page écrit à sa place. Le nom du site
		n'y est pas."""
		if texte and self.texte.endswith(texte):
			self.texte = self.texte[:-len(texte)].rstrip()

	def chercher(self, texte, depuis):
		"""(début, fin) du texte à partir de depuis, ou None. Juste après, il peut toucher ce qui précède ; plus loin,
		seulement des mots entiers (« e » n'est pas dans « perdu »)."""
		debut = depuis + 1 if self.texte.startswith(" ", depuis) else depuis
		if self.texte.startswith(texte, debut):
			return debut, debut + len(texte)
		while True:
			debut = self.texte.find(texte, debut)
			fin = debut + len(texte)
			if debut < 0:
				return None
			if not (self._dansUnMot(debut) or self._dansUnMot(fin)):
				return debut, fin
			debut += 1

	def _dansUnMot(self, place):
		return 0 < place < len(self.texte) and self.texte[place - 1].isalnum() and self.texte[place].isalnum()

	def entre(self, debut, fin):
		"""Ce qui sépare un morceau qui finit à debut d'un autre qui commence à fin, retours à la ligne compris."""
		if self.mots is None:
			self.mots, place = [], 0
			for mot in re.finditer(r"\S+", self.brut):
				self.mots.append((place, mot.start()))
				place += mot.end() - mot.start() + 1
		return self.brut[self._dansLeNom(debut - 1) + 1:self._dansLeNom(fin)]

	def _dansLeNom(self, place):
		if place >= len(self.texte):
			place = len(self.texte)
			if not place:
				return 0
			return self._dansLeNom(place - 1) + 1
		debut, origine = self.mots[bisect.bisect_right(self.mots, (place, len(self.brut))) - 1]
		return origine + place - debut


def _placeDe(noeud, nom, depuis):
	"""(début, fin) dans le nom des textes du noeud, dans l'ordre, ou None s'il en manque un."""
	debut = None
	for texte in _feuilles(noeud):
		trouve = nom.chercher(texte, depuis)
		if trouve is None:
			return None
		debut = trouve[0] if debut is None else debut
		depuis = trouve[1]
	return None if debut is None else (debut, depuis)


def completerMessage(article, corps):
	"""Remet dans le texte d'un message (un groupe « paragraph » parmi corps) ce que Phoenix ne laisse que dans le nom de
	l'article : le texte qui suit un lien (14/12), même quand un aperçu vient ensuite (boîte de réception du 26/12, tout
	un paragraphe perdu), et les retours à la ligne après un mot en gras. Un morceau absent du nom : rien n'est ajouté ni
	avant ni après lui, on ne sait pas où il est."""
	contenu = next((e for e in corps if e.roleWeb == "paragraph"), None)
	if contenu is None or not contenu.enfants or not article.brut:
		return
	if len(contenu.enfants) == 1 and _estTexteSimple(contenu.enfants[0]) and contenu.enfants[0].brut == contenu.brut:
		return  # neuf messages sur dix : un seul texte, complet
	nom = _NomDeMessage(article.brut)
	apercus = False
	for element in reversed(corps[corps.index(contenu) + 1:]):
		# Après le texte, le nom dit les aperçus, et ce qui est entre eux et lui (le bouton qui les retire).
		apercus = apercus or element.roleWeb == "article"
		for texte in reversed(list(_feuilles(element))) if apercus else ():
			nom.retirerDeLaFin(texte)
	enfants, fin, certain = [], 0, False
	for enfant in contenu.enfants:
		place = _placeDe(enfant, nom, fin)
		if place is None:
			certain = False
			enfants.append(enfant)
			continue
		debut, finDeLEnfant = place
		if certain:
			perdu = nom.entre(fin, debut)
			if perdu.strip() or "\n" in perdu:
				_ajouterTexte(enfants, perdu)
			enfant.colle = not perdu[-1:].isspace()
		enfants.append(enfant)
		fin, certain = finDeLEnfant, True
	if certain and fin < len(nom.texte):
		_ajouterTexte(enfants, nom.entre(fin, len(nom.texte)))
	contenu.enfants = enfants


def _ajouterTexte(enfants, texte):
	morceau = Noeud(Role.STATICTEXT, texte)
	morceau.colle = not texte[:1].isspace()
	enfants.append(morceau)


def enfantsAvecEtiquettes(noeud):
	"""Les enfants, chacun avec le nom à lui donner. Un bouton sans nom prend le texte qui le suit, qui n'est
	alors plus lu à part (boutons caméra, partage d'écran, activité)."""
	enfants = noeud.enfants
	rang = 0
	while rang < len(enfants):
		enfant = enfants[rang]
		suivant = enfants[rang + 1] if rang + 1 < len(enfants) else None
		if (enfant.role in ROLES_BOUTON or enfant.role in (Role.CHECKBOX, Role.SWITCH)) and not enfant.nom and suivant is not None and _estTexteSimple(suivant) and suivant.nom:
			yield enfant, suivant.nom
			rang += 2
			continue
		yield enfant, None
		rang += 1


def libelleDe(noeud, etiquette=None):
	if etiquette:
		return etiquette
	if noeud.nom:
		return noeud.nom
	if noeud.role == Role.EDITABLETEXT:
		return ""
	textes = []
	pile = list(reversed(noeud.enfants))
	while pile and len(textes) < 20:
		e = pile.pop()
		if e.nom and (e.role == Role.STATICTEXT or not e.enfants):
			textes.append(e.nom)
		else:
			pile.extend(reversed(e.enfants))
	return " ".join(textes)


class _Ecrivain:
	def __init__(self):
		self.page = Page()
		self.parts = []
		self.pos = 0
		self.pile = []
		self.ligneOuverte = False
		self.dernierTexte = None
		self.compte = 0
		self.region = None
		self.dialogue = None
		# Dans un message (article), à toute profondeur : aucune règle de titre de la page n'y vaut.
		self.message = False
		# Dans le texte d'un message ou l'aperçu d'un lien : chaque mot compte, rien n'y est « déjà dit ».
		self.texteCourant = False
		# Phoenix marque lui-même les titres de cette page : ils font foi (construirePage).
		self.titresDonnes = False
		# Dans le titre d'une section qui se replie (Soundboard), « réduit » reste dit.
		self.garderEtats = False
		self.enTeteMessage = False
		# Position juste après l'espace que separer() vient d'écrire : le texte suivant n'en ajoute pas un second.
		self.separeA = None

	def _ecrire(self, texte, pile):
		self.page.morceaux.append((self.pos, self.pos + len(texte), tuple(pile)))
		self.parts.append(texte)
		self.pos += len(texte)

	def finLigne(self):
		if self.ligneOuverte:
			self._ecrire("\n", self.pile)
			self.page.debutsDeLigne.append(self.pos)
			self.ligneOuverte = False

	def separer(self, colle=False):
		"""L'espace entre deux éléments d'une ligne. À écrire avant d'ouvrir l'élément : dedans, K, B et F y mettaient le
		curseur, un caractère avant l'élément (audit 1.4.2)."""
		if self.ligneOuverte and not colle and self.separeA != self.pos:
			self._ecrire(" ", self.pile)
			self.separeA = self.pos

	def segment(self, texte, numeroChamp=None, colle=False):
		self.separer(colle)
		pile = self.pile + [numeroChamp] if numeroChamp is not None else self.pile
		# Texte sur plusieurs lignes (brouillon écrit avec Maj+Entrée, nom de bouton) : chaque ligne est une ligne de
		# la page. Le « \n » écrit tel quel n'était pas compté et NVDA lisait deux lignes comme une (audit 1.3.4).
		for rang, partie in enumerate(texte.replace("\r\n", "\n").replace("\r", "\n").split("\n")):
			if rang:
				self._ecrire("\n", pile)
				self.page.debutsDeLigne.append(self.pos)
			if partie or not rang:
				self._ecrire(partie, pile)
		self.ligneOuverte = True
		self.dernierTexte = texte

	def ouvrir(self, noeud, champ, profondeur):
		if champ is not None and noeud.rid is not None:
			# Deux messages voisins ont des champs identiques : sans identifiant, NVDA les croyait un seul et ne
			# disait pas « article » en passant de l'un à l'autre (audit 1.3.4). Le rid UIA reste le même d'une
			# relecture à l'autre, comme l'identifiant des pages web.
			champ.setdefault("uniqueID", noeud.rid)
		fiche = Fiche(self.pos, noeud, champ, profondeur)
		self.page.fiches.append(fiche)
		numero = len(self.page.fiches) - 1
		if noeud.rid is not None:
			self.page.parRid.setdefault(noeud.rid, fiche)
		return numero

	def fermer(self, numero):
		self.page.fiches[numero].fin = self.pos

	def terminer(self):
		self.finLigne()
		page = self.page
		page.texte = "".join(self.parts)
		if not page.texte:
			page.texte = "\n"
			page.morceaux = [(0, 1, ())]
		if page.debutsDeLigne and page.debutsDeLigne[-1] >= len(page.texte):
			page.debutsDeLigne.pop()
		if not page.debutsDeLigne:
			page.debutsDeLigne = [0]
		return page


def _feuille(ecrivain, noeud, etiquette, profondeur, enLigne):
	libelle = libelleDe(noeud, etiquette)
	if not libelle and noeud.role in (Role.GRAPHIC, Role.SEPARATOR) :
		return
	if noeud.role == Role.SEPARATOR or (not enLigne):
		ecrivain.finLigne()
	if ecrivain.enTeteMessage and noeud.role in ROLES_BOUTON:
		# Auteur dans l'en-tête d'un message : Chrome le lit comme du texte (« pseudo 11/12/2026 22:49,
		# titre niveau 3 »), sans « bouton ». Entrée l'active toujours (la fiche garde l'élément).
		champ = None
	else:
		champ = champDeFeuille(noeud, libelle, enLigne and not ecrivain.garderEtats)
	ecrivain.separer(noeud.colle)
	numero = ecrivain.ouvrir(noeud, champ, profondeur)
	# Une zone d'édition montre son contenu ; son nom est dit par NVDA (alwaysReportName), pas écrit deux fois.
	texte = (noeud.valeur or "") if noeud.role in ROLES_NOM_A_DIRE else libelle
	if noeud.role == Role.LINK:
		# Conversation privée de la liste : « Personne (message privé), En ligne », puis « Joue à Jeu ».
		texte = " ".join([texte or ""] + [
			e.nom for e in noeud.enfants if e.role == Role.GROUPING and _estUnePhrase(e) and not dejaDit(e.nom, libelle)])
	ecrivain.segment(texte or " ", numero if champ is not None else None, noeud.colle)
	if noeud.role in (Role.RADIOBUTTON, Role.CHECKBOX, Role.SWITCH):
		# Description écrite dans l'élément (choix « Isolement de la voix » des paramètres) : lue après lui,
		# comme le texte d'une étiquette dans la page web.
		for description in _textesInterieurs(noeud):
			if not dejaDit(description, libelle) and not dejaDit(description, ecrivain.dernierTexte):
				ecrivain.segment(description)
	ecrivain.fermer(numero)
	carte = _suiteDeCarte(noeud)
	if carte:
		if not enLigne:
			_ecrireCarte(ecrivain, carte, profondeur)
		return
	if noeud.role in ROLES_BOUTON and not enLigne and not ecrivain.enTeteMessage and _ouvreQuelqueChose(noeud):
		# Textes dans un bouton qui ouvre une fenêtre, seul sur sa ligne : « Gérer le profil et le statut »
		# contient le nom, le pseudo et le statut. L'ancien Discord les lit sur leurs lignes après le bouton
		# (joueur, 15/12). Pas les autres boutons : salons vocaux (« Ouvrir la discussion »), messages transférés.
		for texte in _textesInterieurs(noeud):
			# « nouveau » sous « 200 Orbs NOUVEAU » : déjà dit, en majuscules.
			if not dejaDit(texte.lower(), (libelle or "").lower()):
				ecrivain.finLigne()
				ecrivain.segment(texte)
	dejaEcrits = set()
	for enfant in noeud.enfants:
		_interieursActifs(ecrivain, enfant, libelle, profondeur + 1, dejaEcrits)
	if not enLigne:
		ecrivain.finLigne()


def _ecrireCarte(ecrivain, elements, profondeur):
	"""La suite d'une carte de lien (_suiteDeCarte), sur la ligne d'après : une phrase peut y contenir des liens."""
	ecrivain.finLigne()
	for element in elements:
		_parcourir(ecrivain, element, profondeur + 1, True)
	ecrivain.finLigne()


def _ouvreQuelqueChose(noeud):
	"""Vrai pour un bouton réduit ou développé (il ouvre un menu ou une fenêtre)."""
	return bool(noeud.etats & {State.EXPANDED, State.COLLAPSED})


def _textesInterieurs(noeud):
	"""Les textes simples sous un élément. Des éléments actifs qu'il contient (lus à part), seulement ce que leur nom ne
	dit pas : le titre du jeu dans « Voir le profil du jeu » (colonne « En cours » de la page Amis, 26/12)."""
	pile = [(e, None) for e in reversed(noeud.enfants)]
	while pile:
		courant, actif = pile.pop()
		if courant.role in ROLES_FEUILLE and courant.focalisable:
			actif = courant.nom
		elif (_estTexteSimple(courant) and courant.nom and courant.classe not in CLASSES_IGNOREES
				and not (actif and dejaDit(courant.nom, actif))):
			yield courant.nom
		pile.extend((e, actif) for e in reversed(courant.enfants))


def _interieursActifs(ecrivain, noeud, libelleParent, profondeur, dejaEcrits=None):
	if noeud.role in ROLES_FEUILLE and noeud.role != Role.GRAPHIC and noeud.focalisable and noeud.nom and noeud.nom != libelleParent:
		if dejaEcrits is not None:
			# Carte d'un jeu (colonne « En cours ») : Phoenix y met quatre boutons « Voir le profil du jeu » (image,
			# titre...) qui font la même chose ; le premier suffit (comparaison du 15/12).
			if (noeud.role, noeud.nom) in dejaEcrits:
				return
			dejaEcrits.add((noeud.role, noeud.nom))
		_feuille(ecrivain, noeud, None, profondeur, True)
		return
	for enfant in noeud.enfants:
		_interieursActifs(ecrivain, enfant, libelleParent, profondeur + 1, dejaEcrits)


def dejaDit(nom, precedent):
	"""Vrai si le texte ne fait que répéter le précédent : « 3 » après « 3 mentions, Serveur »,
	« Créer un salon » après le bouton du même nom."""
	if not precedent:
		return False
	return re.search(r"(?<!\w)" + re.escape(nom) + r"(?!\w)", precedent) is not None


def _texte(ecrivain, noeud, profondeur, enLigne):
	if not noeud.nom:
		if ecrivain.texteCourant and "\n" in noeud.brut:
			ecrivain.finLigne()
		return
	if not ecrivain.texteCourant:
		if dejaDit(noeud.nom, ecrivain.dernierTexte):
			return
		precedente = ecrivain.page.fiches[-1].noeud if ecrivain.page.fiches else None
		if (precedente is not None and precedente.role == Role.SWITCH and precedente.nom
				and precedente.nom.lower() in noeud.nom.lower()):
			# Infobulle d'un interrupteur : « Ne plus rendre muet » après « Rendre muet » (micro coupé, 15/12).
			return
	if not enLigne:
		ecrivain.finLigne()
	numero = ecrivain.ouvrir(noeud, None, profondeur)
	# Message de plusieurs lignes : Phoenix met tout le texte, retours à la ligne compris, dans un seul texte
	# (« @mention » puis « \nligne 1\nligne 2\n » puis le lien). Chaque ligne du message est une ligne de la
	# page, comme dans Chrome ; un retour au début ou à la fin coupe la ligne avant ou après.
	for rang, ligne in enumerate(noeud.brut.split("\n")):
		if rang:
			ecrivain.finLigne()
		if ligne.strip():
			ecrivain.segment(ligne.strip(), colle=noeud.colle and not rang)
	ecrivain.fermer(numero)
	if not enLigne:
		ecrivain.finLigne()


def _estUnTexteCourant(ecrivain, noeud):
	"""Vrai pour le texte d'un message et, dans un message, pour l'aperçu d'un lien ou d'un bot."""
	return noeud.role == Role.GROUPING and (
		noeud.roleWeb == "paragraph" or (noeud.roleWeb == "article" and ecrivain.message))


def _texteCourant(ecrivain, noeud, profondeur):
	"""Texte d'un message : ses morceaux se suivent sur la ligne, comme dans une page web (gras, mention, lien, émoji),
	quel que soit leur nombre ; ses titres et ses listes ont leurs lignes. Aperçu d'un lien : le site, le titre et la
	description ont chacun leur ligne, sauf deux morceaux qu'une espace joint (« 🖥️ » puis « Titre »)."""
	ecrivain.finLigne()
	numero = ecrivain.ouvrir(noeud, None, profondeur)
	courantAvant, ecrivain.texteCourant = ecrivain.texteCourant, True
	apercu = noeud.roleWeb == "article"
	avant = None
	for enfant in noeud.enfants:
		if apercu and avant is not None and not (avant.brut[-1:].isspace() or enfant.brut[:1].isspace()):
			ecrivain.finLigne()
		avant = enfant
		niveau = niveauDonne(enfant)
		if niveau is not None:
			_ligneDeTitre(ecrivain, [enfant], profondeur + 1, niveau)
			continue
		premier = enfant
		while premier.role == Role.STATICTEXT and premier.enfants:
			premier.enfants[0].colle, premier = premier.colle, premier.enfants[0]
		_parcourir(ecrivain, enfant, profondeur + 1, enfant.role in ROLES_FEUILLE or _enLigne(enfant, True))
	ecrivain.texteCourant = courantAvant
	ecrivain.fermer(numero)
	ecrivain.finLigne()


def _parcourir(ecrivain, noeud, profondeur=0, enLigne=False, etiquette=None):
	ecrivain.compte += 1
	if ecrivain.compte > NOEUDS_MAX or noeud.classe in CLASSES_IGNOREES or noeud.role in ROLES_IGNORES:
		return
	if noeud.role in ROLES_FEUILLE:
		interieur = [e for e in noeud.enfants if e.focalisable]
		if (
			not noeud.focalisable and len(interieur) == 1 and interieur[0].role in ROLES_NOM_A_DIRE
			and interieur[0].nom == noeud.nom
		):
			# « Volume de l'utilisateur » dans un menu : l'option est le curseur qu'elle contient.
			_feuille(ecrivain, interieur[0], etiquette, profondeur + 1, enLigne)
			return
		_feuille(ecrivain, noeud, etiquette, profondeur, enLigne)
		return
	if not noeud.enfants or (not ecrivain.message and _estUnePhrase(noeud)):
		# Résultat de la navigation rapide (Ctrl+K), émoji : un élément de liste d'un seul texte, que la touche I trouve.
		element = noeud.role == Role.LISTITEM and noeud.nom and not enLigne
		if element:
			ecrivain.finLigne()
			numero = ecrivain.ouvrir(noeud, champDeConteneur(noeud, profondeur), profondeur)
			ecrivain.pile.append(numero)
		_texte(ecrivain, noeud, profondeur, enLigne)
		if element:
			ecrivain.pile.pop()
			ecrivain.fermer(numero)
		return
	if not enLigne and _estUnTexteCourant(ecrivain, noeud):
		_texteCourant(ecrivain, noeud, profondeur)
		return
	if enLigne or _enLigne(noeud, ecrivain.message):
		if not enLigne:
			ecrivain.finLigne()
		numero = ecrivain.ouvrir(noeud, None, profondeur)
		for enfant, etiquetteEnfant in enfantsAvecEtiquettes(noeud):
			_parcourir(ecrivain, enfant, profondeur + 1, True, etiquetteEnfant)
		reste = resteDuNom(noeud) if noeud.role == Role.GROUPING else None
		if reste:
			# Message de plusieurs lignes : Phoenix ne met que la première dans l'arbre, la suite est dans le nom.
			for ligne in reste.split("\n"):
				if ligne.strip():
					ecrivain.finLigne()
					ecrivain.segment(ligne.strip())
		ecrivain.fermer(numero)
		if not enLigne:
			ecrivain.finLigne()
		return
	enfants = list(enfantsAvecEtiquettes(noeud))
	if noeud.role == Role.LISTITEM:
		# La date du jour passe avant l'élément : la touche I arrive sur le message lui-même, comme avant.
		while enfants and enfants[0][0].role == Role.SEPARATOR:
			_parcourir(ecrivain, enfants[0][0], profondeur + 1, False, enfants[0][1])
			enfants.pop(0)
	if noeud.role == Role.POPUPMENU:
		# Menu de la touche Applications : les cases (« Rendre muet ») y sont des éléments de menu à cocher,
		# comme dans la page web (menuitemcheckbox).
		for enfant, _etiquette in enfants:
			if enfant.role == Role.CHECKBOX:
				enfant.role = Role.CHECKMENUITEM
	if profondeur + 1 == PROFONDEUR_REGION:
		classerRegions([e for e, _ in enfants], noeud.role == Role.WINDOW)
	ecrivain.finLigne()
	champ = champDeConteneur(noeud, profondeur)
	numero = ecrivain.ouvrir(noeud, champ, profondeur)
	if champ is not None:
		ecrivain.pile.append(numero)
	regionAvant = ecrivain.region
	dialogueAvant = ecrivain.dialogue
	messageAvant = ecrivain.message
	if champ is not None and champ.get("role") == Role.DIALOG:
		ecrivain.dialogue = noeud
		ecrivain.region = {"type": "dialog", "enTete": False, "titreUn": False, "faits": set()}
	elif champ is not None and champ.get("landmark"):
		ecrivain.region = {
			"type": champ["landmark"], "enTete": getattr(noeud, "enTeteDuSalon", False),
			"titreUn": getattr(noeud, "titreUn", False), "faits": set(), "nom": noeud.nom,
		}
	if champ is not None and champ.get("role") == Role.LIST and ecrivain.region is not None:
		# Le titre d'une partie est avant ses listes : un texte dans une liste (un message) n'en est jamais un.
		ecrivain.region["faits"].add("texte")
	dansUnMessage = champ is not None and champ.get("role") == Role.ARTICLE
	if dansUnMessage:
		ecrivain.message = True
	entete = _enteteDArticle(enfants) if dansUnMessage else None
	if dansUnMessage:
		completerMessage(noeud, [e for e, _ in enfants])
		if entete is None:
			# Message qui suit un autre de la même personne : pas d'en-tête, mais son heure en séparation
			# (demande du joueur, 15/12 ; la date est déjà dans les séparations des jours).
			heure = heureDuNom(noeud.brut)
			if heure:
				ecrivain.finLigne()
				ecrivain.segment(heure)
				ecrivain.finLigne()
	rang = 0
	while rang < len(enfants):
		if entete is not None and rang == entete[0]:
			_ligneDeTitre(
				ecrivain, [e for e, _ in enfants[entete[0]:entete[1]]], profondeur + 1,
				enfants[entete[0]][0].niveau or (2 if ecrivain.dialogue is not None else 3), enteteDeMessage=True,
			)
			rang = entete[1]
			continue
		enfant, etiquetteEnfant = enfants[rang]
		if entete is not None and (estLigneDeCommande(enfant) or _estLAvatar(enfant, enfants[entete[0]][0], rang < entete[0])):
			rang += 1
			continue
		if noeud.role == Role.PANE and rang + 1 < len(enfants) and _estUnSigle(enfant, enfants[rang + 1][0]):
			rang += 1
			continue
		niveau = niveauDeTitre(ecrivain, noeud, enfants, rang)
		if niveau is not None:
			_ligneDeTitre(ecrivain, [enfant], profondeur + 1, niveau, etiquetteEnfant)
			carte = _suiteDeCarte(enfant)
			if carte:
				_ecrireCarte(ecrivain, carte, profondeur + 1)
		else:
			_parcourir(ecrivain, enfant, profondeur + 1, False, etiquetteEnfant)
		rang += 1
	ecrivain.region = regionAvant
	ecrivain.dialogue = dialogueAvant
	ecrivain.message = messageAvant
	ecrivain.finLigne()
	if champ is not None:
		ecrivain.pile.pop()
	ecrivain.fermer(numero)


def estTitreImbrique(noeud):
	"""Phoenix écrit les titres de ses pages (paramètres, sections de la Soundboard) comme un texte qui contient
	un seul texte du même nom : ce sont exactement les titres de la page web."""
	return (
		noeud.role == Role.STATICTEXT and len(noeud.enfants) == 1 and _estTexteSimple(noeud.enfants[0])
		and noeud.enfants[0].nom == noeud.nom and bool(noeud.nom)
	)


def niveauDonne(noeud, parent=None):
	"""Le niveau de titre que Phoenix donne lui-même, ou None : à un texte, ou au texte d'un bouton ou d'un lien du même
	nom (la personne, en haut d'une conversation privée ; une carte des paramètres) ou d'un élément de liste (catégorie
	de salons). Un autre bouton qui dit plus que son titre (« Serveur, actions du serveur ») reste un simple bouton,
	comme dans l'ancien Discord."""
	if noeud.role == Role.STATICTEXT and noeud.nom:
		return noeud.niveau
	if (noeud.role in ROLES_BOUTON or noeud.role == Role.LINK) and noeud.nom:
		dansUneListe = parent is not None and parent.role == Role.LISTITEM
		return next((e.niveau for e in noeud.enfants if e.niveau and (dansUneListe or e.nom == noeud.nom)), None)
	return None


def niveauDeTitre(ecrivain, parent, enfants, rang):
	"""Le niveau de titre de l'enfant de ce rang, ou None. Dans l'ordre :
	- dans une fenêtre, le texte qui porte son nom (« Boîte de réception », « Fils ») : niveau 1 ;
	- le niveau que Phoenix donne lui-même (niveauDonne) ;
	- dans un message, rien d'autre : modifié, son texte est dans un groupe du même nom avec « (modifié) », que la règle
	  « au début d'une partie du même nom » prenait pour un titre 2 (joueur, 16/12) ;
	- un bouton qui contient un texte qui contient un seul texte du même nom (section de la Soundboard) : niveau 3 ;
	- si Phoenix ne marque aucun titre dans toute la page, la forme de l'arbre (_titreDApresLaForme)."""
	enfant = enfants[rang][0]
	if parent.role == Role.WINDOW and enfant.nom == parent.nom and (_estTexteSimple(enfant) or estTitreImbrique(enfant)):
		return 1
	donne = niveauDonne(enfant, parent)
	if (donne == 3 and not ecrivain.message and rang == 0 and parent.role == Role.GROUPING and enfant.nom == parent.nom
			and enfant.role == Role.STATICTEXT):
		# Rubriques d'un profil (« Membre depuis ») : touche 2 comme dans l'ancien Discord (demande du joueur, 15/12),
		# même si Phoenix les marque maintenant de niveau 3.
		return 2
	if donne or ecrivain.message:
		return donne
	if enfant.role in ROLES_BOUTON and len(enfant.enfants) == 1 and estTitreImbrique(enfant.enfants[0]):
		return 3
	return None if ecrivain.titresDonnes else _titreDApresLaForme(ecrivain.region, ecrivain.dialogue, parent, enfants, rang)


def _titreDApresLaForme(region, dialogue, parent, enfants, rang):
	"""Le niveau de titre de l'enfant quand Phoenix n'en donne aucun, comme dans la page de l'ancien Discord, ou None.

	Ne sert plus depuis que Phoenix marque ses titres (2.0.102170), et ne doit pas : la forme seule en inventait (la
	bannière de la page Amis en titre 1 et « Amis » en titre 2, le texte des messages non lus, « Ce salon n'a pas encore
	de message épinglé » ; comparaison du 26/12 sur 26 écrans).
	- un texte qui contient un seul texte du même nom (titres des paramètres) : niveau 1 directement dans une
	  fenêtre (nom de la page), niveau 2 ailleurs ;
	- un texte juste avant une liste du même nom (« Salons »), ou au début d'une partie du même nom
	  (« Encadré des paramètres ») : niveau 2 ;
	- le premier texte d'une liste (« En ligne — 21 ») : niveau 2, niveau 3 dans les membres ;
	- un texte composé dans une liste : niveau 2 dans une navigation (« Messages privés » avec ses boutons),
	  niveau 3 dans les membres (« BETA — 1 ») ;
	- un élément de liste non focalisable qui commence par un texte suivi d'autres éléments : niveau 3 s'il est nommé
	  (rubriques des paramètres), niveau 2 sinon (salon dans la boîte de réception) ;
	- le premier texte de la partie principale : niveau 1 sans en-tête de salon (page Amis), niveau 2 sinon
	  (« Discussion de… ») ; le premier texte des membres : niveau 2 ;
	- le nom du serveur (premier bouton de sa navigation) n'est PAS un titre : NVDA dans Chrome le lit
	  « bouton réduit », le premier titre 2 de la partie est « Salons » (vu au journal, 14/12) ;
	- dans l'en-tête du salon, le texte composé (nom du serveur et du salon) : niveau 1 ;
	- le premier bouton d'un élément de liste s'il se déplie (catégorie de salons) : niveau 3, hors d'une fenêtre
	  (« Ton statut », « Orbs » dans la fenêtre du profil : de simples boutons dans l'ancien Discord) ;
	- un texte de la classe des titres (« Membres récents », « Webhooks » des paramètres du serveur) : niveau 2.
	region : la région en cours (type, en-tête du salon, titres déjà posés) ou None ; dialogue : la fenêtre
	en cours ou None.
	"""
	enfant = enfants[rang][0]
	suivant = enfants[rang + 1][0] if rang + 1 < len(enfants) else None
	# Dans un élément de liste, un texte dans un texte du même nom est un nom de membre (en couleur), pas un titre
	# des paramètres (un pseudo titre 2 dans la liste des membres, journal du 15/12).
	if estTitreImbrique(enfant) and parent.role != Role.LISTITEM:
		return 1 if parent.role == Role.WINDOW else 2
	if _estTexteSimple(enfant) and suivant is not None and suivant.role == Role.LIST and suivant.nom == enfant.nom:
		return 2
	type_ = region["type"] if region is not None else None
	if type_ in ("main", "complementary") and _estTexteSimple(enfant) and enfant.nom and "texte" not in region["faits"]:
		region["faits"].add("texte")
		return 1 if region.get("titreUn") else 2
	if (rang == 0 and _estTexteSimple(enfant) and parent.role == Role.GROUPING and enfant.nom == parent.nom
			and (region is not None or (dialogue is not None and len(enfants) > 1))):
		# Dans une fenêtre : « Membre depuis », « Ami(e)s depuis le », « Note » d'un profil (titres 2 dans l'ancien).
		return 2
	if parent.role == Role.LIST and enfant.role == Role.STATICTEXT and enfant.nom and (
		not enfant.enfants or any(_estTexteSimple(e) for e in enfant.enfants)
	):
		if type_ == "complementary":
			return 3
		if rang == 0 or (enfant.enfants and type_ == "navigation"):
			return 2
	if (
		parent.role == Role.LISTITEM and not parent.focalisable and rang == 0
		and enfant.role == Role.STATICTEXT and enfant.nom and len(enfants) > 1
	):
		# Pas un élément focalisable : les rôles d'un profil (texte + « Supprimer le rôle ») restent, comme dans
		# Chrome, de simples éléments de liste.
		return 3 if parent.nom else 2
	if parent.role == Role.LISTITEM and rang == 0 and enfant.role in ROLES_BOUTON and dialogue is None and (
		State.EXPANDED in enfant.etats or State.COLLAPSED in enfant.etats
	):
		return 3
	if (region is not None and region["enTete"] and enfant.role == Role.STATICTEXT and enfant.enfants
			and "titre1" not in region["faits"]):
		region["faits"].add("titre1")
		return 1
	return 2 if enfant.role == Role.STATICTEXT and enfant.nom and enfant.classe == CLASSE_TITRE else None


def _estUneHeure(noeud):
	"""L'heure d'un en-tête de message (« 22:49 », « 27/11/2026 10:07 », « Hier à 10:07 PM ») : un texte simple et
	court qui contient une heure."""
	return _estTexteSimple(noeud) and len(noeud.nom) <= 40 and HEURE.search(noeud.nom) is not None


def _boutonDAuteur(noeud):
	"""Vrai si le premier bouton du noeud peut être un auteur : son nom a une lettre ou un chiffre. « 🖥️ » en tête
	d'un aperçu de bot n'en a pas."""
	while noeud.enfants and noeud.role not in ROLES_FEUILLE:
		noeud = noeud.enfants[0]
	return any(c.isalnum() for c in noeud.nom)


def _commenceParUnBouton(noeud):
	"""Vrai si le premier élément lisible du noeud est un bouton (le nom de l'auteur d'un message)."""
	while noeud.enfants and noeud.role not in ROLES_FEUILLE:
		noeud = noeud.enfants[0]
	return noeud.role in ROLES_BOUTON


def estLigneDeCommande(noeud):
	"""« pseudo a utilisé me » au-dessus d'un message d'application (commande /me) : groupe sans nom fait du
	bouton de la personne, d'un texte, puis du bouton de la commande. Une vraie ligne d'en-tête finit par
	l'heure, jamais par un bouton. L'ancien Discord ne la lisait pas (le joueur, 14/12)."""
	enfants = noeud.enfants
	return (
		noeud.role == Role.GROUPING and noeud.roleWeb != "paragraph" and not noeud.nom and not noeud.focalisable
		and len(enfants) >= 3
		and enfants[0].role in ROLES_BOUTON and enfants[-1].role in ROLES_BOUTON
		and any(_estTexteSimple(e) for e in enfants[1:-1])
	)


def _estLAvatar(noeud, entete, avant):
	"""L'image d'un auteur juste avant l'en-tête qui dit son nom (boîte de réception, « Personne » deux fois de suite).
	Dans un salon, elle n'a pas de nom ; l'ancien Discord ne la lisait pas."""
	return avant and noeud.role == Role.GRAPHIC and bool(noeud.nom) and entete.nom.startswith(noeud.nom)


def _enteteDArticle(enfants):
	"""(début, fin) des enfants d'un message qui forment son en-tête (auteur, heure), ou None.

	Phoenix en fait un titre, toujours avant le texte du message : un message qui commence par une mention
	(« @Ami bonjour @Personne, ça va ? ») était pris pour un en-tête, lu en titre et coupé ; une réaction aussi, après
	le texte, et l'heure manquait (26/12).
	Sans titre de Phoenix : un élément qui contient l'auteur puis l'heure, ou le bouton de l'auteur suivi de textes
	simples. Les boutons d'une réponse (« Aller à la réponse »...) ne sont suivis d'aucun texte : ils sont passés.
	"""
	texte = next((rang for rang, (e, _etiquette) in enumerate(enfants) if e.roleWeb == "paragraph"), len(enfants))
	enfants = enfants[:texte]
	for rang, (enfant, _etiquette) in enumerate(enfants):
		if enfant.niveau:
			return rang, rang + 1
	for rang, (enfant, _etiquette) in enumerate(enfants):
		if estLigneDeCommande(enfant):
			continue
		if enfant.role not in ROLES_FEUILLE and enfant.enfants and not enfant.focalisable and _commenceParUnBouton(enfant):
			# Un texte court avec l'heure, comme « 27/11/2026 10:07 » : un aperçu de bot qui commence par un bouton
			# émoji (« 🖥️ » puis titre, description, signature) n'est pas un en-tête. Pris pour un en-tête, il
			# perdait tout sauf son titre (joueur, 16/12 : messages épinglés incomplets, salon aussi).
			textes = [e for e in enfant.enfants if _estTexteSimple(e)]
			if textes and (_boutonDAuteur(enfant) or any(_estUneHeure(e) for e in textes)):
				return rang, rang + 1
		if (
			enfant.role in ROLES_BOUTON and rang + 1 < len(enfants) and _estTexteSimple(enfants[rang + 1][0])
			and (_boutonDAuteur(enfant) or _estUneHeure(enfants[rang + 1][0]))
		):
			# Le bouton de l'auteur, l'heure, puis la date longue si elle finit par la même heure ; le texte
			# du message, qui suit, n'en fait pas partie.
			fin = rang + 2
			heure = enfants[rang + 1][0].nom.split()[-1:] or [""]
			if fin < len(enfants) and _estTexteSimple(enfants[fin][0]) and enfants[fin][0].nom.endswith(heure[0]):
				fin += 1
			return rang, fin
	return None


def _ligneDeTitre(ecrivain, noeuds, profondeur, niveauTitre=3, etiquette=None, enteteDeMessage=False):
	"""Un titre sur une ligne. enteteDeMessage : l'auteur, son tag de serveur s'il en a un, l'heure courte ; la date
	longue (infobulle de l'heure) est sautée, comme dans l'ancien Discord."""
	ecrivain.finLigne()
	suite = []
	if not enteteDeMessage and len(noeuds) == 1 and noeuds[0].role == Role.STATICTEXT:
		parties = list(enfantsAvecEtiquettes(noeuds[0]))
		if (
			len(parties) > 1 and _estTexteSimple(parties[0][0])
			and all(e.focalisable for e, _ in parties[1:])
		):
			# Titre composé (« Messages privés » + Plus + Créer un MP) : dans Chrome le titre n'a que le texte,
			# les boutons viennent après lui.
			suite = parties[1:]
			noeuds = [parties[0][0]]
	numero = ecrivain.ouvrir(noeuds[0], _champ(Role.HEADING, level=niveauTitre), profondeur)
	# Un titre est toujours écrit, même s'il répète le texte d'avant (« Voix » après « Voix & Vidéo »).
	ecrivain.dernierTexte = None
	ecrivain.pile.append(numero)
	heureDite = False
	ecrivain.garderEtats = not enteteDeMessage
	ecrivain.enTeteMessage = enteteDeMessage
	# Une pile, pas une fonction interne qui s'appelle elle-même : celle-ci se retenait en mémoire, et avec elle la
	# page entière et ses éléments UIA, jusqu'au passage du ramasse-miettes de Python (mesuré le 26/12 : 840
	# éléments sur 840 encore là après chaque relecture).
	pile = [(noeud, etiquette if rang == 0 else None, profondeur) for rang, noeud in enumerate(noeuds)]
	pile.reverse()
	while pile:
		noeud, etiquetteDuNoeud, niveau = pile.pop()
		if noeud.classe in CLASSES_IGNOREES:
			continue
		if enteteDeMessage and _estTexteSimple(noeud):
			if heureDite:
				continue
			heureDite = _estUneHeure(noeud)
		if noeud.role in ROLES_BOUTON and niveauTitre == 1 and noeud.nom == noeuds[0].nom:
			# Titre 1 qui n'est qu'un bouton à son nom, dans le titre ou autour (le pseudo en tête d'une conversation) :
			# Chrome lit un simple texte (dans la boîte de réception, le titre 2 d'un salon garde son bouton, comme Chrome).
			ecrivain.enTeteMessage = True
			_parcourir(ecrivain, noeud, niveau, True, etiquetteDuNoeud)
			ecrivain.enTeteMessage = False
			continue
		if noeud.role in ROLES_FEUILLE or not noeud.enfants:
			_parcourir(ecrivain, noeud, niveau, True, etiquetteDuNoeud)
			continue
		pile.extend(reversed([(e, etiquetteEnfant, niveau + 1) for e, etiquetteEnfant in enfantsAvecEtiquettes(noeud)]))
	ecrivain.garderEtats = False
	ecrivain.enTeteMessage = False
	ecrivain.pile.pop()
	ecrivain.fermer(numero)
	ecrivain.finLigne()
	for enfant, etiquetteEnfant in suite:
		_parcourir(ecrivain, enfant, profondeur + 1, False, etiquetteEnfant)


def construirePage(racine):
	"""La page de tout l'arbre sous racine (un Noeud)."""
	_retirerInfobullesDesBarres(racine)
	_fusionnerBoutonsDoubles(racine)
	_textesAutourDesLiens(racine)
	_regrouperMotsSepares(racine)
	ecrivain = _Ecrivain()
	ecrivain.titresDonnes = _aDesTitres(racine)
	_parcourir(ecrivain, racine)
	return ecrivain.terminer()


def _aDesTitres(racine):
	"""Vrai si Phoenix marque au moins un titre dans la page."""
	pile = [racine]
	while pile:
		noeud = pile.pop()
		if noeud.niveau:
			return True
		pile.extend(noeud.enfants)
	return False


def _mots(texte):
	return set(re.findall(r"\w+", texte.lower()))


def _retirerInfobullesDesBarres(racine):
	"""Barre de boutons (actions du message sous la souris) : Phoenix 2.0.102170 y met après un bouton le texte de son
	infobulle, fait de mots de son nom : « Clique pour réagir avec joy », puis « :joy: » et « Clique pour réagir ».
	Trois lignes par réaction ; ces textes ne sont plus lus.
	Prudent : seulement dans un groupe fait en entier de boutons nommés (deux au moins) et de tels textes, jamais dans
	le texte d'un message (« @Ami @Personne ami »), et jamais un texte qui est dans le nom du groupe. Pas dans un texte
	composé : « Activité, 6 membres » (bouton) puis « Activité — 6 » y perdait son titre de niveau 3 (niveauDeTitre)."""
	pile = [racine]
	while pile:
		noeud = pile.pop()
		pile.extend(noeud.enfants)
		if noeud.role != Role.GROUPING or noeud.roleWeb == "paragraph":
			continue
		bouton, boutons, gardes = None, 0, []
		for enfant in noeud.enfants:
			if enfant.role in ROLES_BOUTON and enfant.nom:
				bouton = enfant
				boutons += 1
			elif enfant.classe not in CLASSES_IGNOREES:
				mots = _mots(enfant.nom) if bouton is not None and _estTexteSimple(enfant) else None
				if not mots or not mots <= _mots(bouton.nom) or enfant.nom in noeud.nom:
					break
				continue
			gardes.append(enfant)
		else:
			if boutons >= 2:
				noeud.enfants = gardes


def _fusionnerBoutonsDoubles(racine):
	"""Bouton suivi d'un autre bouton qui répète son nom et ne contient que des textes : « Détails de la voix » puis
	« Détails de la voix Voix connectée » (textes « Voix connectée », « Détails de la voix ») dans le panneau du bas
	en vocal (joueur, 15/12 : deux boutons). Le second devient ses textes qui ne répètent pas le premier : un
	bouton, puis « Voix connectée », comme l'état de la connexion dans l'ancien Discord.
	Phoenix 2.0.102170 met entre les deux une infobulle, le ping (« 7 ms ») : écrit après le bouton."""
	pile = [racine]
	while pile:
		noeud = pile.pop()
		enfants = noeud.enfants
		rang = 1
		while rang < len(enfants):
			precedent = rang - 1
			while precedent > 0 and enfants[precedent].classe in CLASSES_IGNOREES:
				precedent -= 1
			avant, courant = enfants[precedent], enfants[rang]
			if (
				avant.role in ROLES_BOUTON and courant.role in ROLES_BOUTON and avant.nom and courant.nom
				and courant.nom != avant.nom and courant.nom.startswith(avant.nom)
				and courant.enfants and all(_estTexteSimple(e) for e in courant.enfants)
			):
				textes = [e for e in courant.enfants if e.nom and e.nom != avant.nom]
				# Le ping, comme dans le panneau de l'ancien Discord (demande du joueur, 26/12) : une ligne après le bouton.
				textes[:0] = [Noeud(Role.STATICTEXT, bulle.nom, rid=bulle.rid) for bulle in enfants[precedent + 1:rang]
					if any(c.isdigit() for c in bulle.nom)]
				enfants[rang:rang + 1] = textes
				rang += len(textes)
				continue
			rang += 1
		pile.extend(enfants)


def _morceauxAutourDesEnfants(noeud):
	"""Le texte du nom avant chaque enfant, puis après le dernier, si les enfants s'y trouvent dans l'ordre ;
	sinon None."""
	morceaux = []
	position = 0
	for enfant in noeud.enfants:
		trouve = noeud.nom.find(enfant.nom, position) if enfant.nom else -1
		if trouve < 0:
			return None
		morceaux.append(noeud.nom[position:trouve])
		position = trouve + len(enfant.nom)
	morceaux.append(noeud.nom[position:])
	return morceaux


def _textesAutourDesLiens(racine):
	"""Paragraphes avec des liens (paramètres du serveur, comparaison du 15/12) :
	- Phoenix donne un texte dont le nom est tout le paragraphe et dont les enfants sont les liens ; la page n'en
	  écrivait que les liens. Le texte entre les liens devient des textes, sur la même ligne, comme dans Chrome.
	- Un texte suivi d'un lien qui répète sa fin (« … Modifier ce paramètre » puis le lien) : la fin est retirée
	  du texte, le lien n'est plus lu deux fois."""
	pile = [racine]
	while pile:
		noeud = pile.pop()
		if noeud.role == Role.STATICTEXT and noeud.nom and noeud.enfants and all(
			e.role == Role.LINK for e in noeud.enfants
		):
			morceaux = _morceauxAutourDesEnfants(noeud)
			if morceaux is not None and any(re.search(r"\w", m) for m in morceaux):
				enfants = []
				for morceau, lien in zip(morceaux, noeud.enfants + [None]):
					if morceau.strip():
						enfants.append(Noeud(Role.STATICTEXT, morceau.strip()))
					if lien is not None:
						enfants.append(lien)
				noeud.enfants = enfants
			continue
		for avant, apres in zip(noeud.enfants, noeud.enfants[1:]):
			if (
				avant.role == Role.STATICTEXT and not avant.enfants and apres.role == Role.LINK and apres.nom
				and avant.nom != apres.nom and avant.nom.endswith(apres.nom)
			):
				avant.nom = avant.nom[:-len(apres.nom)].rstrip()
				avant.brut = avant.nom
		pile.extend(noeud.enfants)


# Une phrase que Phoenix découpe en un texte par mot en compte au moins autant.
MOTS_SEPARES_MIN = 4


def _estUnMot(noeud):
	return (
		noeud.role == Role.STATICTEXT and not noeud.enfants and noeud.classe != CLASSE_TITRE
		and len(noeud.brut.split()) <= 1
	)


def _regrouperMotsSepares(racine):
	"""Phrase découpée par Phoenix en un texte par mot (« Accède », « à », « des »..., avec une image au milieu,
	page « Activer la communauté » des paramètres du serveur, comparaison du 15/12) : un mot par ligne dans la
	page. Les mots qui se suivent deviennent un texte, et la phrase (avec l'image) tient sur une ligne."""
	pile = [racine]
	while pile:
		noeud = pile.pop()
		enfants = noeud.enfants
		rang = 0
		while rang < len(enfants):
			fin = rang
			mots = 0
			while fin < len(enfants):
				courant = enfants[fin]
				if _estUnMot(courant):
					# Un morceau de phrase finit par son espace (« Accède  »), pas un nom seul.
					mots += 1 if courant.brut[-1:].isspace() else 0
					suivant = enfants[fin + 1] if fin + 1 < len(enfants) else None
					if not courant.brut[-1:].isspace() and not (
						suivant is not None and re.match(r"[\s,.;:!?)\]…]", suivant.brut)
					):
						# Mot collé au suivant seulement par une ponctuation (« serveur » puis « , ») : sinon
						# la phrase finit ici.
						fin += 1
						break
				elif not (
					courant.role in ROLES_FEUILLE and not courant.enfants and fin > rang
					and fin + 1 < len(enfants) and _estUnMot(enfants[fin + 1])
				):
					break
				fin += 1
			if mots < MOTS_SEPARES_MIN:
				rang += 1
				continue
			morceaux = []
			texte = ""
			for courant in enfants[rang:fin]:
				if courant.role == Role.STATICTEXT:
					texte += courant.brut
					continue
				if texte.strip():
					morceaux.append(Noeud(Role.STATICTEXT, " ".join(texte.split())))
				texte = ""
				morceaux.append(courant)
			if texte.strip():
				morceaux.append(Noeud(Role.STATICTEXT, " ".join(texte.split())))
			enfants[rang:fin] = [morceaux[0] if len(morceaux) == 1 else Noeud(Role.GROUPING, enfants=morceaux)]
			rang += 1
		pile.extend(enfants)



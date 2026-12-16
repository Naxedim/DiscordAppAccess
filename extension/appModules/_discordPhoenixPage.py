# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : la page que lit le mode navigation, faite à partir de l'arbre UIAutomation.

Phoenix ne fournit pas de document comme un navigateur : on le fabrique. Chaque élément de l'arbre devient
une ligne (bouton, lien, texte...) ou un conteneur (liste, région), comme le faisait l'ancien Discord.
Ce module ne dépend que de controlTypes : il s'essaie sans NVDA (test_phoenix.py).
"""

import bisect
import re

import controlTypes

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
# Classe des titres de Phoenix (paramètres du serveur), sans niveau ni rôle de titre dans l'arbre UIA.
CLASSE_TITRE = "mana-heading-named-by-text"
# Un groupe de petits éléments (texte d'un message avec ses émojis) tient sur une seule ligne.
ENFANTS_EN_LIGNE_MAX = 12
NOEUDS_MAX = 6000
# Fenêtre (0) > panneau Discord (1) > grandes parties (2).
PROFONDEUR_REGION = 2


class Noeud:
	"""Un élément de l'arbre, avec ce qu'il faut pour l'écrire. element : l'élément UIA (ou ce qu'on veut)."""

	def __init__(self, role, nom="", classe="", focalisable=False, etats=None, valeur=None, enfants=None,
			element=None, rid=None, niveau=None):
		self.role = role
		self.nom = (nom or "").strip()
		# Le nom tel que Phoenix le donne : ses retours à la ligne sont ceux du message.
		self.brut = nom or ""
		self.classe = classe or ""
		self.focalisable = focalisable
		self.etats = set(etats or ())
		if focalisable:
			self.etats.add(State.FOCUSABLE)
		self.valeur = valeur
		self.enfants = enfants or []
		self.element = element
		self.rid = rid
		self.niveau = niveau


class Fiche:
	"""La place d'un élément dans la page : du décalage debut à fin. champ : ce que NVDA annonce, ou None."""

	__slots__ = ("debut", "fin", "noeud", "champ", "profondeur")

	def __init__(self, debut, noeud, champ, profondeur):
		self.debut = debut
		self.fin = debut
		self.noeud = noeud
		self.champ = champ
		self.profondeur = profondeur


class Page:
	def __init__(self):
		self.texte = "\n"
		self.morceaux = []  # (debut, fin, pile) ; pile = numéros des fiches à champ qui l'entourent
		self.fiches = []
		self.debutsDeLigne = [0]
		self.parRid = {}

	def ligneDe(self, decalage):
		rang = bisect.bisect_right(self.debutsDeLigne, decalage) - 1
		debut = self.debutsDeLigne[max(rang, 0)]
		fin = self.debutsDeLigne[rang + 1] if rang + 1 < len(self.debutsDeLigne) else len(self.texte)
		return debut, fin

	def fichesContenant(self, decalage, filtre=None):
		"""Les fiches qui contiennent ce décalage, de la plus intérieure à la plus extérieure."""
		trouvees = [f for f in self.fiches if f.debut <= decalage < f.fin and (filtre is None or filtre(f))]
		trouvees.sort(key=lambda f: f.profondeur, reverse=True)
		return trouvees

	def champsEntre(self, debut, fin):
		"""Le contenu de debut à fin : ("start", champ), ("end", None) et du texte, bien imbriqués."""
		sortie = []
		ouverts = []
		for mDebut, mFin, pile in self.morceaux:
			if mFin <= debut or mDebut >= fin:
				continue
			commun = 0
			while commun < len(ouverts) and commun < len(pile) and ouverts[commun] == pile[commun]:
				commun += 1
			while len(ouverts) > commun:
				ouverts.pop()
				sortie.append(("end", None))
			for numero in pile[commun:]:
				fiche = self.fiches[numero]
				champ = dict(fiche.champ)
				champ["_startOfNode"] = fiche.debut >= debut
				champ["_endOfNode"] = fiche.fin <= fin
				sortie.append(("start", champ))
				ouverts.append(numero)
			sortie.append(self.texte[max(mDebut, debut):min(mFin, fin)])
		sortie.extend(("end", None) for _ in ouverts)
		return sortie


def roleEtEtatsDeBascule(role, bascule, deplie, nomme=True):
	"""Rôle et états d'un élément d'après ses valeurs UIA de bascule (0, 1, 2 ou None) et de dépliage.

	Comme dans l'ancien Discord (role="switch" dans la page web) : un bouton à bascule nommé qui n'ouvre rien
	(micro, son) est un interrupteur, activé ou non, la touche X y va. Sans nom (caméra, partage d'écran :
	leur phrase est à côté), c'est un bouton bascule, comme dans l'ancien Discord.
	Un bouton à bascule qui ouvre une fenêtre (réaction) reste un bouton bascule.
	None : l'élément ne fournit pas la valeur (jamais lu comme « semi-coché »).
	"""
	etats = set()
	if bascule is not None and role == Role.BUTTON and nomme:
		role = Role.TOGGLEBUTTON if deplie in (0, 1) else Role.SWITCH
	elif bascule is not None and role == Role.BUTTON:
		# Caméra, partage d'écran : l'ancien Discord les lit « bouton bascule, non enfoncé » (comparaison du 15/12).
		role = Role.TOGGLEBUTTON
	if bascule == 1:
		if role == Role.SWITCH:
			etats.add(State.ON)
		else:
			etats.add(State.CHECKED if role in (Role.CHECKBOX, Role.CHECKMENUITEM) else State.PRESSED)
	elif bascule == 2 and role in (Role.CHECKBOX, Role.CHECKMENUITEM):
		etats.add(State.HALFCHECKED)
	if deplie in (0, 1) and role in (Role.BUTTON, Role.TOGGLEBUTTON, Role.COMBOBOX, Role.TREEVIEWITEM, Role.MENUITEM, Role.SPLITBUTTON):
		etats.add(State.EXPANDED if deplie == 1 else State.COLLAPSED)
	return role, etats


def etatChoisi(role):
	"""L'état d'un élément choisi (SelectionItem) : coché pour un bouton radio, comme dans l'ancien Discord ;
	« sélectionné » faisait dire à NVDA « sélectionné non coché » (paramètres, comparaison du 15/12)."""
	return State.CHECKED if role == Role.RADIOBUTTON else State.SELECTED


def _champ(role, **valeurs):
	champ = {"role": role}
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
	return _champ(role, states=etats, value=noeud.valeur)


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
	if role == Role.GROUPING and noeud.focalisable and noeud.nom and profondeur >= PROFONDEUR_REGION:
		# Un message : dans l'ancien Discord, un article focalisable au même nom (auteur, texte, heure).
		# NVDA ne dit pas son nom en lisant (le contenu suit), comme avant.
		return _champ(Role.ARTICLE, states=set(noeud.etats))
	if role == Role.GROUPING:
		# Seules les grandes parties de la fenêtre (serveurs, salons, messages, membres) sont annoncées, comme
		# les régions d'une page (touche D). Les autres groupes répètent leur contenu (un message entier).
		if not noeud.nom or noeud.focalisable or profondeur > PROFONDEUR_REGION:
			return None
		if (
			getattr(noeud, "typeRegion", None) == "groupe" and len(noeud.enfants) > 1
			and _estTexteSimple(noeud.enfants[0]) and noeud.enfants[0].nom == noeud.nom
		):
			# Partie d'une fenêtre qui commence par son titre (« Membre depuis » d'un profil) : le titre la nomme
			# déjà. Pas les régions de la page : « Liste des membres » perdait sa région complémentaire (15/12).
			return None
		# Comme dans Chrome : « region » est une région (rôle REGION), les autres sont des points de repère
		# (« principale région », « navigation région »...), sinon NVDA dit « groupe ».
		type_ = getattr(noeud, "typeRegion", None) or "region"
		if type_ == "groupe":
			champ = _champ(Role.GROUPING, name=noeud.nom, states=set(noeud.etats))
			champ["alwaysReportName"] = True
			return champ
		champ = _champ(Role.REGION if type_ == "region" else Role.LANDMARK, name=noeud.nom, states=set(noeud.etats))
		champ["alwaysReportName"] = True
		champ["landmark"] = type_
		return champ
	if role == Role.LIST:
		elements = sum(1 for e in noeud.enfants if e.role == Role.LISTITEM) or len(noeud.enfants)
		champ = _champ(role, name=noeud.nom, states=set(noeud.etats) | {State.READONLY})
		champ["_childcontrolcount"] = elements
		return champ
	return _champ(role, name=noeud.nom, states=set(noeud.etats))


def _estTexteSimple(noeud):
	return noeud.role == Role.STATICTEXT and not noeud.enfants


def _estTexteEmboite(noeud):
	"""Texte sans nom qui ne contient que des textes (mise en forme) : le nombre tiré au dé par un bot (« … et
	obtient » puis un texte sans nom qui contient « 17 », puis le bouton 🎲, joueur 15/12) reste dans la phrase.
	Un texte nommé qui en contient d'autres (titre du salon dans l'en-tête) n'en est pas un."""
	return noeud.role == Role.STATICTEXT and not noeud.nom and bool(noeud.enfants) and all(
		_estTexteSimple(e) or _estTexteEmboite(e) for e in noeud.enfants)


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
	"""Donne à chaque grande partie le type de région de l'ancien Discord (page web), d'après sa structure :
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


def _enLigne(noeud):
	"""Vrai si les enfants tiennent sur une ligne : texte d'un message avec émojis, en-tête auteur et heure."""
	if noeud.role == Role.STATICTEXT:
		return True
	if noeud.role != Role.GROUPING or noeud.focalisable or len(noeud.enfants) > ENFANTS_EN_LIGNE_MAX:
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


def ficheAFocaliserPourEchap(page, position):
	"""Échap en mode navigation : la boîte de dialogue à fermer (celle du curseur, sinon la dernière ouverte) et
	l'élément où mettre le focus avant d'envoyer Échap (celui du curseur s'il est dans la boîte, sinon le premier
	élément focalisable de la boîte). None s'il n'y a pas de boîte de dialogue ou rien à focaliser."""
	dialogues = [f for f in page.fiches if f.champ is not None and f.champ.get("role") == Role.DIALOG]
	if not dialogues:
		return None
	autour = [d for d in dialogues if d.debut <= position < d.fin]
	dialogue = autour[-1] if autour else dialogues[-1]
	dedans = [
		f for f in page.fiches
		if f.noeud.focalisable and f is not dialogue and dialogue.debut <= f.debut and f.fin <= dialogue.fin
	]
	if not dedans:
		return dialogue if dialogue.noeud.focalisable else None
	sousLeCurseur = [f for f in dedans if f.debut <= position < f.fin]
	return sousLeCurseur[-1] if sousLeCurseur else dedans[0]


def dansUneBoite(page, position):
	"""Vrai si la position est dans une boîte de dialogue de la page."""
	return any(
		f.champ is not None and f.champ.get("role") == Role.DIALOG and f.debut <= position < f.fin
		for f in page.fiches
	)


def dansLaListeDesServeurs(page, position):
	"""Vrai si la position est dans une arborescence (liste des serveurs) de la page."""
	return any(f.noeud.role == Role.TREEVIEW and f.debut <= position < f.fin for f in page.fiches)


def heureDuNom(nom):
	"""L'heure (sans la date) à la fin du nom d'un message, ou None."""
	fin = HEURE_EN_FIN.search(nom or "")
	if fin is None:
		return None
	heures = list(HEURE.finditer(fin.group(0)))
	return heures[-1].group(0).strip() if heures else None


def _feuilles(noeud):
	"""Les textes des éléments sans enfant, dans l'ordre de l'arbre."""
	if not noeud.enfants:
		if noeud.nom:
			yield noeud.nom
		return
	for enfant in noeud.enfants:
		yield from _feuilles(enfant)


def _resteDejaPris(noeud):
	"""Vrai si un groupe sur une ligne dans ce noeud écrit déjà la suite de son nom (ancienne forme de Phoenix)."""
	for enfant in noeud.enfants:
		if enfant.role == Role.GROUPING and _enLigne(enfant) and resteDuNom(enfant):
			return True
		if _resteDejaPris(enfant):
			return True
	return False


def suiteDuMessage(article, enfants):
	"""Lignes d'un message que Phoenix ne met que dans le nom de l'article (après un lien, vu le 14/12 : le texte
	s'arrête au lien dans l'arbre). Rend (rang du dernier enfant dont le texte est dans le nom, lignes), ou None.
	Les textes du message sont cherchés dans le nom dans l'ordre ; on s'arrête au premier absent (réactions)."""
	if not article.brut or _resteDejaPris(article):
		return None
	position, dernier = 0, None
	for rang, enfant in enumerate(enfants):
		trouveTout = True
		for texte in _feuilles(enfant):
			trouve = article.brut.find(texte, position)
			if trouve < 0:
				trouveTout = False
				break
			position, dernier = trouve + len(texte), rang
		if not trouveTout:
			break
	if dernier is None:
		return None
	# La suite s'arrête où commence le texte d'un élément suivant (aperçu d'un lien, déjà lu par lui-même).
	fin = len(article.brut)
	for enfant in enfants[dernier + 1:]:
		for texte in _feuilles(enfant):
			trouve = article.brut.find(texte, position)
			if 0 <= trouve < fin:
				fin = trouve
	reste = HEURE_EN_FIN.sub("", article.brut[position:fin])
	lignes = [ligne.strip() for ligne in reste.split("\n") if ligne.strip()]
	return (dernier, lignes) if lignes else None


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
		# Dans le titre d'une section qui se replie (Soundboard), « réduit » reste dit.
		self.garderEtats = False
		self.enTeteMessage = False

	def _ecrire(self, texte, pile):
		self.page.morceaux.append((self.pos, self.pos + len(texte), tuple(pile)))
		self.parts.append(texte)
		self.pos += len(texte)

	def finLigne(self):
		if self.ligneOuverte:
			self._ecrire("\n", self.pile)
			self.page.debutsDeLigne.append(self.pos)
			self.ligneOuverte = False

	def segment(self, texte, numeroChamp=None):
		if self.ligneOuverte:
			self._ecrire(" ", self.pile)
		pile = self.pile + [numeroChamp] if numeroChamp is not None else self.pile
		self._ecrire(texte, pile)
		self.ligneOuverte = True
		self.dernierTexte = texte

	def ouvrir(self, noeud, champ, profondeur):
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
	numero = ecrivain.ouvrir(noeud, champ, profondeur)
	# Une zone d'édition montre son contenu ; son nom est dit par NVDA (alwaysReportName), pas écrit deux fois.
	texte = (noeud.valeur or "") if noeud.role in ROLES_NOM_A_DIRE else libelle
	ecrivain.segment(texte or " ", numero if champ is not None else None)
	if noeud.role in (Role.RADIOBUTTON, Role.CHECKBOX, Role.SWITCH):
		# Description écrite dans l'élément (choix « Isolement de la voix » des paramètres) : lue après lui,
		# comme le texte d'une étiquette dans la page web.
		for description in _textesInterieurs(noeud):
			if not dejaDit(description, libelle) and not dejaDit(description, ecrivain.dernierTexte):
				ecrivain.segment(description)
	ecrivain.fermer(numero)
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


def _ouvreQuelqueChose(noeud):
	"""Vrai pour un bouton réduit ou développé (il ouvre un menu ou une fenêtre)."""
	return bool(noeud.etats & {State.EXPANDED, State.COLLAPSED})


def _textesInterieurs(noeud):
	"""Les textes simples sous un élément, hors des éléments actifs qu'il contient (lus à part)."""
	pile = list(reversed(noeud.enfants))
	while pile:
		courant = pile.pop()
		if courant.role in ROLES_FEUILLE and courant.focalisable:
			continue
		if _estTexteSimple(courant) and courant.nom and courant.classe not in CLASSES_IGNOREES:
			yield courant.nom
		pile.extend(reversed(courant.enfants))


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
	if not noeud.nom or dejaDit(noeud.nom, ecrivain.dernierTexte):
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
			ecrivain.segment(ligne.strip())
	ecrivain.fermer(numero)
	if not enLigne:
		ecrivain.finLigne()


def _parcourir(ecrivain, noeud, profondeur=0, enLigne=False, etiquette=None):
	ecrivain.compte += 1
	if ecrivain.compte > NOEUDS_MAX or noeud.classe in CLASSES_IGNOREES:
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
	if not noeud.enfants:
		_texte(ecrivain, noeud, profondeur, enLigne)
		return
	if enLigne or _enLigne(noeud):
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
	entete = _enteteDArticle(enfants) if champ is not None and champ.get("role") == Role.ARTICLE else None
	suite = None
	if champ is not None and champ.get("role") == Role.ARTICLE:
		# Le texte du message sans l'en-tête (auteur, heure) ni la ligne d'une commande d'application.
		debutTexte = entete[1] if entete is not None else 0
		corps = [e for e, _ in enfants[debutTexte:]]
		suite = suiteDuMessage(noeud, corps)
		if suite is not None:
			suite = (suite[0] + debutTexte, suite[1])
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
		if suite is not None and rang > suite[0]:
			_ecrireLignes(ecrivain, suite[1])
			suite = None
		if entete is not None and rang == entete[0]:
			_ligneDeTitre(
				ecrivain, [e for e, _ in enfants[entete[0]:entete[1]]], profondeur + 1,
				2 if ecrivain.dialogue is not None else 3, enteteDeMessage=True,
			)
			rang = entete[1]
			continue
		enfant, etiquetteEnfant = enfants[rang]
		if entete is not None and estLigneDeCommande(enfant):
			rang += 1
			continue
		niveau = niveauDeTitre(ecrivain.region, noeud, enfants, rang, ecrivain.dialogue)
		if niveau is None and enfant.niveau and enfant.role == Role.STATICTEXT:
			niveau = enfant.niveau  # titre marqué par Phoenix lui-même, qu'aucune règle ne prend
		if niveau is None and enfant.role == Role.STATICTEXT and enfant.nom and enfant.classe == CLASSE_TITRE:
			# Titres des paramètres du serveur (« Membres récents », « Rôles », « Webhooks ») : Phoenix ne les
			# marque que par leur classe ; l'ancien Discord en fait des titres (comparaison du 15/12).
			niveau = 2
		if niveau is not None:
			_ligneDeTitre(ecrivain, [enfant], profondeur + 1, niveau, etiquetteEnfant)
		else:
			_parcourir(ecrivain, enfant, profondeur + 1, False, etiquetteEnfant)
		rang += 1
	if suite is not None:
		_ecrireLignes(ecrivain, suite[1])
	ecrivain.region = regionAvant
	ecrivain.dialogue = dialogueAvant
	ecrivain.finLigne()
	if champ is not None:
		ecrivain.pile.pop()
	ecrivain.fermer(numero)


def _ecrireLignes(ecrivain, lignes):
	for ligne in lignes:
		ecrivain.finLigne()
		ecrivain.segment(ligne)
	ecrivain.finLigne()


def estTitreImbrique(noeud):
	"""Phoenix écrit les titres de ses pages (paramètres, sections de la Soundboard) comme un texte qui contient
	un seul texte du même nom : ce sont exactement les titres de la page web."""
	return (
		noeud.role == Role.STATICTEXT and len(noeud.enfants) == 1 and _estTexteSimple(noeud.enfants[0])
		and noeud.enfants[0].nom == noeud.nom and bool(noeud.nom)
	)


def niveauDeTitre(region, parent, enfants, rang, dialogue=None):
	"""Le niveau de titre de l'enfant, comme dans la page de l'ancien Discord, ou None.

	- un texte qui contient un seul texte du même nom (titres des paramètres) : niveau 1 directement dans une
	  fenêtre (nom de la page), niveau 2 ailleurs ; un bouton qui contient un tel texte (section de la
	  Soundboard) : niveau 3 ;
	- dans une fenêtre, son premier texte s'il porte le nom de la fenêtre (« Boîte de réception ») : niveau 1 ;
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
	  (« Ton statut », « Orbs » dans la fenêtre du profil : de simples boutons dans l'ancien Discord).
	region : la région en cours (type, en-tête du salon, titres déjà posés) ou None ; dialogue : la fenêtre
	en cours ou None.
	"""
	enfant = enfants[rang][0]
	suivant = enfants[rang + 1][0] if rang + 1 < len(enfants) else None
	# Dans un élément de liste, un texte dans un texte du même nom est un nom de membre (en couleur), pas un titre
	# des paramètres (« Ryu » titre 2 dans la liste des membres, journal du 15/12).
	if estTitreImbrique(enfant) and parent.role != Role.LISTITEM:
		return 1 if parent.role == Role.WINDOW else 2
	if enfant.role in ROLES_BOUTON and len(enfant.enfants) == 1 and estTitreImbrique(enfant.enfants[0]):
		return 3
	if parent.role == Role.WINDOW and _estTexteSimple(enfant) and enfant.nom == parent.nom:
		return 1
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
	if region is None:
		return None
	faits = region["faits"]
	if region["enTete"] and enfant.role == Role.STATICTEXT and enfant.enfants and "titre1" not in faits:
		faits.add("titre1")
		return 1
	return None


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
		noeud.role == Role.GROUPING and not noeud.nom and not noeud.focalisable and len(enfants) >= 3
		and enfants[0].role in ROLES_BOUTON and enfants[-1].role in ROLES_BOUTON
		and any(_estTexteSimple(e) for e in enfants[1:-1])
	)


def _enteteDArticle(enfants):
	"""(début, fin) des enfants d'un message qui forment son en-tête (auteur, heure), ou None.

	Soit un élément qui contient l'auteur puis l'heure, soit le bouton de l'auteur suivi de textes simples.
	Les boutons d'une réponse (« Aller à la réponse »...) ne sont suivis d'aucun texte : ils sont passés.
	"""
	for rang, (enfant, _etiquette) in enumerate(enfants):
		if estLigneDeCommande(enfant):
			continue
		if enfant.role not in ROLES_FEUILLE and enfant.enfants and not enfant.focalisable and _commenceParUnBouton(enfant):
			if any(_estTexteSimple(e) for e in enfant.enfants):
				return rang, rang + 1
		if enfant.role in ROLES_BOUTON and rang + 1 < len(enfants) and _estTexteSimple(enfants[rang + 1][0]):
			# Le bouton de l'auteur, l'heure, puis la date longue si elle finit par la même heure ; le texte
			# du message, qui suit, n'en fait pas partie.
			fin = rang + 2
			heure = enfants[rang + 1][0].nom.split()[-1:] or [""]
			if fin < len(enfants) and _estTexteSimple(enfants[fin][0]) and enfants[fin][0].nom.endswith(heure[0]):
				fin += 1
			return rang, fin
	return None


def _ligneDeTitre(ecrivain, noeuds, profondeur, niveauTitre=3, etiquette=None, enteteDeMessage=False):
	"""Un titre sur une ligne. enteteDeMessage : auteur et heure courte, la date longue (infobulle de l'heure)
	est sautée, comme dans l'ancien Discord."""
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
	textes = [0]

	def poser(noeud, etiquette, niveau):
		if noeud.classe in CLASSES_IGNOREES:
			return
		if enteteDeMessage and _estTexteSimple(noeud):
			textes[0] += 1
			if textes[0] > 1:
				return
		if noeud.role in ROLES_BOUTON and niveauTitre == 1 and noeud is not noeuds[0] and noeud.nom == noeuds[0].nom:
			# Titre 1 qui n'est qu'un bouton à son nom (le pseudo en tête d'une conversation) : Chrome lit un
			# simple texte (dans la boîte de réception, le titre 2 d'un salon garde son bouton, comme Chrome).
			ecrivain.enTeteMessage = True
			_parcourir(ecrivain, noeud, niveau, True, etiquette)
			ecrivain.enTeteMessage = False
			return
		if noeud.role in ROLES_FEUILLE or not noeud.enfants:
			_parcourir(ecrivain, noeud, niveau, True, etiquette)
			return
		for enfant, etiquetteEnfant in enfantsAvecEtiquettes(noeud):
			poser(enfant, etiquetteEnfant, niveau + 1)

	ecrivain.garderEtats = not enteteDeMessage
	ecrivain.enTeteMessage = enteteDeMessage
	for rang, noeud in enumerate(noeuds):
		poser(noeud, etiquette if rang == 0 else None, profondeur)
	ecrivain.garderEtats = False
	ecrivain.enTeteMessage = False
	ecrivain.pile.pop()
	ecrivain.fermer(numero)
	ecrivain.finLigne()
	for enfant, etiquetteEnfant in suite:
		_parcourir(ecrivain, enfant, profondeur + 1, False, etiquetteEnfant)


def construirePage(racine):
	"""La page de tout l'arbre sous racine (un Noeud)."""
	_fusionnerBoutonsDoubles(racine)
	_textesAutourDesLiens(racine)
	_regrouperMotsSepares(racine)
	ecrivain = _Ecrivain()
	_parcourir(ecrivain, racine)
	return ecrivain.terminer()


def _fusionnerBoutonsDoubles(racine):
	"""Bouton suivi d'un autre bouton qui répète son nom et ne contient que des textes : « Détails de la voix » puis
	« Détails de la voix Voix connectée » (textes « Voix connectée », « Détails de la voix ») dans le panneau du bas
	en vocal (joueur, 15/12 : deux boutons). Le second devient ses textes qui ne répètent pas le premier : un
	bouton, puis « Voix connectée », comme l'état de la connexion dans l'ancien Discord."""
	pile = [racine]
	while pile:
		noeud = pile.pop()
		enfants = noeud.enfants
		rang = 1
		while rang < len(enfants):
			avant, courant = enfants[rang - 1], enfants[rang]
			if (
				avant.role in ROLES_BOUTON and courant.role in ROLES_BOUTON and avant.nom and courant.nom
				and courant.nom != avant.nom and courant.nom.startswith(avant.nom)
				and courant.enfants and all(_estTexteSimple(e) for e in courant.enfants)
			):
				textes = [e for e in courant.enfants if e.nom and e.nom != avant.nom]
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


# Éléments rapides du mode navigation (touches H, B, K, E, L, I, G, D, F...) : type NVDA -> test sur une fiche.
def _role(*roles):
	return lambda fiche: fiche.champ is not None and fiche.champ.get("role") in roles


TYPES_RAPIDES = {
	"heading": _role(Role.HEADING),
	"link": _role(Role.LINK),
	"button": _role(Role.BUTTON, Role.TOGGLEBUTTON, Role.SPLITBUTTON),
	"edit": _role(Role.EDITABLETEXT),
	"comboBox": _role(Role.COMBOBOX),
	"checkBox": _role(Role.CHECKBOX, Role.SWITCH),
	"radioButton": _role(Role.RADIOBUTTON),
	"list": _role(Role.LIST),
	"listItem": _role(Role.LISTITEM),
	"article": _role(Role.ARTICLE),
	"graphic": _role(Role.GRAPHIC),
	"separator": _role(Role.SEPARATOR),
	"landmark": lambda fiche: fiche.champ is not None and bool(fiche.champ.get("landmark")),
	"formField": _role(
		Role.BUTTON, Role.TOGGLEBUTTON, Role.SPLITBUTTON, Role.EDITABLETEXT, Role.COMBOBOX, Role.CHECKBOX, Role.SWITCH,
		Role.RADIOBUTTON, Role.SLIDER, Role.SPINBUTTON, Role.TREEVIEW,
	),
	"focusable": lambda fiche: fiche.noeud.focalisable,
}
for _niveau in range(1, 7):
	TYPES_RAPIDES["heading%d" % _niveau] = (
		lambda n: lambda fiche: _role(Role.HEADING)(fiche) and fiche.champ.get("level") == n
	)(_niveau)


def decrirePage(page, champs=False):
	"""La page en texte, une ligne par ligne lue, chaque rôle entre crochets : pour les rapports et les essais."""
	lignes = []
	for numero, debut in enumerate(page.debutsDeLigne):
		fin = page.debutsDeLigne[numero + 1] if numero + 1 < len(page.debutsDeLigne) else len(page.texte)
		morceaux = []
		for element in page.champsEntre(debut, fin):
			if isinstance(element, str):
				morceaux.append(element.rstrip("\n"))
			elif element[0] == "start" and (champs or element[1].get("_startOfNode")):
				champ = element[1]
				texte = getattr(champ["role"], "name", str(champ["role"])).lower()
				if champ.get("level"):
					texte += " %d" % champ["level"]
				if champ.get("landmark"):
					texte = {"region": "région"}.get(champ["landmark"], champ["landmark"])
				if champ.get("_childcontrolcount"):
					texte += " de %d" % champ["_childcontrolcount"]
				if champ.get("alwaysReportName") and champ.get("name"):
					texte += " « %s »" % champ["name"]
				etats = [getattr(e, "name", str(e)).lower() for e in champ.get("states", ())]
				etats = [e for e in etats if e != "focusable" or champs]
				if etats:
					texte += " " + ",".join(sorted(etats))
				morceaux.append("[%s] " % texte)
		lignes.append("".join(morceaux).rstrip())
	return "\n".join(lignes)


def decrireArbre(noeud, profondeur=0, lignes=None):
	"""L'arbre brut lu dans Phoenix (rôle, nom, classe, états), pour comprendre une page mal faite."""
	lignes = [] if lignes is None else lignes
	if len(lignes) >= NOEUDS_MAX:
		return lignes
	etats = ",".join(sorted(getattr(e, "name", str(e)).lower() for e in noeud.etats))
	lignes.append("%s%s %r%s%s" % (
		"  " * profondeur, getattr(noeud.role, "name", noeud.role), noeud.nom,
		" classe=%s" % noeud.classe if noeud.classe else "", " [%s]" % etats if etats else "",
	))
	for enfant in noeud.enfants:
		decrireArbre(enfant, profondeur + 1, lignes)
	return lignes


def casesACocher(page):
	"""Les cases à cocher de la page (micro, son...) : identifiant UIA -> (texte, cochée)."""
	cases = {}
	for fiche in page.fiches:
		if fiche.champ is not None and fiche.champ.get("role") == Role.SWITCH and fiche.noeud.rid is not None:
			coche = State.ON in fiche.champ.get("states", ())
			cases[fiche.noeud.rid] = (page.texte[fiche.debut:fiche.fin].strip(), coche)
	return cases


def casesChangees(avant, apres):
	"""Les cases dont l'état a changé entre deux lectures : [(texte, cochée)]. Aucun texte de Discord n'est attendu."""
	return [apres[rid] for rid in apres if rid in avant and avant[rid][1] != apres[rid][1]]


def nombreDeMessages(page):
	return sum(1 for f in page.fiches if f.champ is not None and f.champ.get("role") == Role.ARTICLE)


# Nombre de messages du haut de la liste où le curseur fait charger les plus anciens.
MESSAGES_EN_HAUT = 3


def listeEnHaut(page, decalage):
	"""La fiche de la liste de messages dont le curseur est en haut (sur l'un de ses MESSAGES_EN_HAUT premiers
	messages, ou avant), sinon None.

	Phoenix ne garde dans l'arbre que les messages chargés ; il charge les plus anciens quand on fait défiler la
	liste vers le haut. Comme Discord dans Chrome, le chargement part un peu avant d'arriver au tout premier.
	Liste de messages = liste qui contient des articles (structure, jamais les textes).
	"""
	for fiche in page.fichesContenant(decalage):
		if fiche.noeud.role != Role.LIST or fiche.champ is None:
			continue
		rang = 0
		for autre in page.fiches:
			if autre.debut >= fiche.fin:
				break
			if autre.debut >= fiche.debut and autre.champ is not None and autre.champ.get("role") == Role.ARTICLE:
				if decalage < autre.fin:
					return fiche
				rang += 1
				if rang >= MESSAGES_EN_HAUT:
					return None
		return None
	return None


def listeEnBas(page, decalage):
	"""La fiche de la liste de messages dont le curseur est en bas (sur l'un de ses MESSAGES_EN_HAUT derniers
	messages, ou après), sinon None. Après être remonté, Phoenix a retiré les messages récents : il les recharge
	quand on fait défiler la liste vers le bas."""
	for fiche in page.fichesContenant(decalage):
		if fiche.noeud.role != Role.LIST or fiche.champ is None:
			continue
		articles = [f for f in page.fiches if fiche.debut <= f.debut < fiche.fin
			and f.champ is not None and f.champ.get("role") == Role.ARTICLE]
		if not articles:
			return None
		return fiche if decalage >= articles[-MESSAGES_EN_HAUT:][0].debut else None
	return None


# Retour aux messages récents (joueur, 15/12 : l'ancien Discord avait un bouton, Phoenix n'en a aucun, revérifié
# après être remonté). La page en ajoute un, juste après la liste des messages, tant qu'on est remonté.
RID_BOUTON_RECENTS = ("discordAppAccess", "recents")


def _estListeDeMessages(noeud):
	"""Liste de messages dans l'arbre : ses éléments contiennent un groupe focalisable et nommé (le message).
	Les listes de serveurs (liens), de membres et d'amis (éléments focalisables) n'en ont pas."""
	return noeud.role == Role.LIST and any(
		enfant.role == Role.LISTITEM and any(g.role == Role.GROUPING and g.focalisable and g.nom for g in enfant.enfants)
		for enfant in noeud.enfants
	)


def noeudListeDesMessages(racine):
	"""Le noeud de la première liste de messages de l'arbre (en largeur, comme ajouterBoutonRecents), sinon None."""
	pile = [racine]
	while pile:
		noeud = pile.pop(0)
		if _estListeDeMessages(noeud):
			return noeud
		pile.extend(noeud.enfants)
	return None


def signatureDesEnfants(enfants):
	"""Ce qui change quand une liste change : nombre d'enfants, identifiant du premier, identifiant et nom du
	dernier. enfants : [(rid, nom tel que Phoenix le donne)]. Un message reçu ou envoyé change le dernier ; des
	anciens chargés en haut changent le premier ; Phoenix qui retire des messages change le nombre ou le premier."""
	if not enfants:
		return (0, None, None)
	return (len(enfants), enfants[0][0], tuple(enfants[-1]))


def signature(noeud):
	"""La signature des enfants d'un noeud lu en entier (même calcul que la sonde, qui ne lit que les enfants)."""
	return signatureDesEnfants([(enfant.rid, enfant.brut) for enfant in noeud.enfants])


def ajouterBoutonRecents(racine, nom):
	"""Met le bouton juste après la première liste de messages de l'arbre. Vrai s'il a été mis."""
	pile = [racine]
	while pile:
		noeud = pile.pop(0)
		for rang, enfant in enumerate(noeud.enfants):
			if _estListeDeMessages(enfant):
				noeud.enfants.insert(rang + 1, Noeud(Role.BUTTON, nom, focalisable=True, rid=RID_BOUTON_RECENTS))
				return True
		pile.extend(noeud.enfants)
	return False


def _articlesDe(page, fiche):
	return [f for f in page.fiches if fiche.debut <= f.debut < fiche.fin
		and f.champ is not None and f.champ.get("role") == Role.ARTICLE]


def listeDesMessages(page):
	"""La fiche de la liste des messages (la première liste qui contient des articles), sinon None."""
	for fiche in page.fiches:
		if fiche.noeud.role == Role.LIST and fiche.champ is not None and _articlesDe(page, fiche):
			return fiche
	return None


def dernierMessage(page):
	liste = listeDesMessages(page)
	articles = _articlesDe(page, liste) if liste is not None else []
	return articles[-1] if articles else None


def boutonRecents(page):
	return page.parRid.get(RID_BOUTON_RECENTS)


def dansLaListeDesMessages(page, decalage):
	"""Vrai si le curseur est dans la liste des messages ou sur le bouton des messages récents."""
	for fiche in (listeDesMessages(page), boutonRecents(page)):
		if fiche is not None and fiche.debut <= decalage < max(fiche.fin, fiche.debut + 1):
			return True
	return False


# Liste d'amis, de MP, de membres : Phoenix n'y garde qu'une fenêtre d'une trentaine d'éléments et charge la suite
# en défilant (vu de l'extérieur le 15/12 : 64 amis annoncés, 35 dans l'arbre ; après défilement vers le bas, la
# fin de la liste arrive et le haut s'en va). En dessous de ce nombre d'éléments, la liste n'est pas coupée.
ELEMENTS_AU_BORD = 3
ELEMENTS_MIN_LISTE_COUPEE = 8


def bordDeListe(page, decalage):
	"""(fiche de la liste, sens) quand le curseur est sur l'un des premiers (sens 1, défiler vers le haut) ou des
	derniers (sens -1, vers le bas) éléments d'une liste sans messages, sinon (None, 0).
	Les éléments comptés sont ceux de la liste elle-même, pas ceux d'une liste incluse."""
	for fiche in page.fichesContenant(decalage):
		if fiche.noeud.role != Role.LIST or fiche.champ is None:
			continue
		dedans = [f for f in page.fiches if fiche.debut <= f.debut < fiche.fin and f is not fiche and f.champ is not None]
		if any(f.champ.get("role") == Role.ARTICLE for f in dedans):
			return None, 0
		incluses = [f for f in dedans if f.noeud.role == Role.LIST]
		elements = [f for f in dedans if f.champ.get("role") == Role.LISTITEM
			and not any(l.debut <= f.debut < l.fin for l in incluses)]
		if len(elements) < ELEMENTS_MIN_LISTE_COUPEE:
			return None, 0
		if decalage >= elements[-ELEMENTS_AU_BORD].debut:
			return fiche, -1
		if decalage < elements[ELEMENTS_AU_BORD - 1].fin:
			return fiche, 1
		return None, 0
	return None, 0


def fichesDuType(page, type_, direction, decalage):
	"""Les fiches d'un type, dans l'ordre où le mode navigation les parcourt depuis decalage (None : le début)."""
	test = TYPES_RAPIDES.get(type_)
	if test is None:
		raise NotImplementedError(type_)
	if direction == "up":
		return page.fichesContenant(decalage or 0, test)
	choisies = [f for f in page.fiches if f.fin > f.debut and test(f)]
	choisies.sort(key=lambda f: (f.debut, f.profondeur))
	if direction == "next":
		return [f for f in choisies if decalage is None or f.debut > decalage]
	if direction == "previous":
		return [f for f in reversed(choisies) if decalage is None or f.debut < decalage]
	raise ValueError(direction)

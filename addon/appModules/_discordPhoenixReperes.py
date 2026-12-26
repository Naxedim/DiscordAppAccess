# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : repères dans la page.

Où est le curseur (liste des messages, des serveurs, boîte de dialogue), quelle liste faire défiler, quels
éléments pour les touches rapides, ce qui a changé entre deux lectures, et la page en texte pour les rapports.
La page elle-même est écrite par _discordPhoenixPage. Ce module ne dépend que de controlTypes : il s'essaie
sans NVDA (test_phoenix.py).
"""

import controlTypes

try:
	from ._discordPhoenixStructure import NOEUDS_MAX, Noeud
except ImportError:  # chargé hors du paquet appModules (page_phoenix.py, essais)
	from _discordPhoenixStructure import NOEUDS_MAX, Noeud

Role = controlTypes.Role
State = controlTypes.State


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


# Éléments rapides du mode navigation (touches H, B, K, E, L, I, G, D, F...) : type NVDA -> test sur une fiche.
def _role(*roles):
	return lambda fiche: fiche.champ is not None and fiche.champ.get("role") in roles


TYPES_RAPIDES = {
	"heading": _role(Role.HEADING),
	"link": _role(Role.LINK),
	# Phoenix ne dit pas quels liens ont été suivis.
	"unvisitedLink": _role(Role.LINK),
	"tab": _role(Role.TAB),
	"slider": _role(Role.SLIDER),
	"progressBar": _role(Role.PROGRESSBAR),
	"toggleButton": _role(Role.TOGGLEBUTTON),
	"menuItem": _role(Role.MENUITEM, Role.CHECKMENUITEM, Role.RADIOMENUITEM),
	"grouping": _role(Role.GROUPING),
	"button": _role(Role.BUTTON, Role.TOGGLEBUTTON, Role.SPLITBUTTON),
	"edit": _role(Role.EDITABLETEXT),
	"comboBox": _role(Role.COMBOBOX),
	"checkBox": _role(Role.CHECKBOX, Role.SWITCH),
	"radioButton": _role(Role.RADIOBUTTON),
	"list": _role(Role.LIST),
	"listItem": _role(Role.LISTITEM),
	"article": _role(Role.ARTICLE),
	# Virgule et Maj+virgule (début et fin du conteneur) : sans ce type, NVDA ne connaissait que les régions
	# (audit 1.3.4). Comme dans une page web : liste, message, boîte, arborescence.
	"container": _role(Role.LIST, Role.ARTICLE, Role.DIALOG, Role.TREEVIEW),
	"graphic": _role(Role.GRAPHIC),
	"separator": _role(Role.SEPARATOR),
	"landmark": lambda fiche: fiche.champ is not None and bool(fiche.champ.get("landmark")),
	"formField": _role(
		Role.BUTTON, Role.TOGGLEBUTTON, Role.SPLITBUTTON, Role.EDITABLETEXT, Role.COMBOBOX, Role.CHECKBOX, Role.SWITCH,
		Role.RADIOBUTTON, Role.SLIDER, Role.SPINBUTTON, Role.TREEVIEW,
	),
	# Le bouton des messages récents n'est pas dans Discord : NVDA ne pourrait pas lui donner le focus (Tab).
	"focusable": lambda fiche: fiche.noeud.focalisable and fiche.noeud.rid != RID_BOUTON_RECENTS,
}
for _niveau in range(1, 7):
	TYPES_RAPIDES["heading%d" % _niveau] = (
		lambda n: lambda fiche: _role(Role.HEADING)(fiche) and fiche.champ.get("level") == n
	)(_niveau)


def decrirePage(page, champs=False, masque=None):
	"""La page en texte, une ligne par ligne lue, chaque rôle entre crochets : pour les rapports et les essais.
	masque : fonction appliquée à chaque texte venu de Discord (rapports : rien de personnel)."""
	masque = masque or (lambda texte: texte)
	lignes = []
	for numero, debut in enumerate(page.debutsDeLigne):
		fin = page.debutsDeLigne[numero + 1] if numero + 1 < len(page.debutsDeLigne) else len(page.texte)
		morceaux = []
		for element in page.champsEntre(debut, fin):
			if isinstance(element, str):
				morceaux.append(masque(element.rstrip("\n")))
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
					texte += " « %s »" % masque(champ["name"])
				etats = [getattr(e, "name", str(e)).lower() for e in champ.get("states", ())]
				etats = [e for e in etats if e != "focusable" or champs]
				if etats:
					texte += " " + ",".join(sorted(etats))
				if champ.get("current"):
					texte += " page courante"
				morceaux.append("[%s] " % texte)
		lignes.append("".join(morceaux).rstrip())
	return "\n".join(lignes)


def decrireArbre(noeud, profondeur=0, lignes=None, masque=None):
	"""L'arbre brut lu dans Phoenix (rôle, nom, classe, états), pour comprendre une page mal faite. masque : comme
	pour decrirePage (la classe vient du programme, elle reste)."""
	masque = masque or (lambda texte: texte)
	lignes = [] if lignes is None else lignes
	if len(lignes) >= NOEUDS_MAX:
		return lignes
	etats = ",".join(sorted(getattr(e, "name", str(e)).lower() for e in noeud.etats))
	lignes.append("%s%s %r%s%s" % (
		"  " * profondeur, getattr(noeud.role, "name", noeud.role), masque(noeud.nom),
		" classe=%s" % noeud.classe if noeud.classe else "", " [%s]" % etats if etats else "",
	))
	for enfant in noeud.enfants:
		decrireArbre(enfant, profondeur + 1, lignes, masque)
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


def serveursDuPremierNiveau(racine):
	"""Les éléments du premier niveau de la liste des serveurs (« Messages privés », serveurs, dossiers), dans
	l'ordre, lus dans l'arbre déjà relu : comme ouvrirServeur dans la fenêtre, sans les éléments rangés dans un
	dossier. Joueur, 16/12 : Ctrl+6 prenait 0,5 à 1 s à chercher la liste dans toute la fenêtre."""
	pile = [racine]
	arbre = None
	while pile:
		noeud = pile.pop(0)
		if noeud.role == Role.TREEVIEW:
			arbre = noeud
			break
		pile.extend(noeud.enfants)
	if arbre is None:
		return []

	def elementsDuGroupe(noeud):
		trouves = []
		for enfant in noeud.enfants:
			if enfant.role == Role.TREEVIEWITEM:
				trouves.append(enfant)
			else:
				trouves.extend(elementsDuGroupe(enfant))
		return trouves
	return premierNiveauDesServeurs(
		[enfant if enfant.role == Role.TREEVIEWITEM else elementsDuGroupe(enfant) for enfant in arbre.enfants])


def premierNiveauDesServeurs(blocs):
	"""Les éléments que compte Ctrl+chiffre, dans l'ordre : ceux posés directement dans la liste (« Messages
	privés » en premier) et ceux du DERNIER groupe (les serveurs, un dossier compte pour un). blocs : les enfants
	de la liste, un élément tel quel, un groupe sous forme de la liste de ses éléments (sans ceux d'un dossier).
	Le groupe des MP non lus, avant celui des serveurs, n'est pas compté (joueur, 16/12 : avec un MP non lu,
	Ctrl+6 ouvrait le serveur d'avant ; relevé UIA : élément, groupe de 1, groupe de 32, élément, élément).
	Sert à la page et à la lecture directe dans la fenêtre (ouvrirServeur)."""
	groupes = [bloc for bloc in blocs if isinstance(bloc, list) and bloc]
	serveurs = groupes[-1] if groupes else None
	elements = []
	for bloc in blocs:
		if not isinstance(bloc, list):
			elements.append(bloc)
		elif bloc is serveurs:
			elements.extend(bloc)
	return elements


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
	return signatureDesBouts(len(enfants), enfants[0], enfants[-1])


def signatureDesBouts(nombre, premier, dernier):
	"""La même signature quand seuls le nombre, le premier et le dernier enfant ont été lus (sonde)."""
	if not nombre:
		return (0, None, None)
	return (nombre, premier[0], tuple(dernier))


def signature(noeud):
	"""La signature des enfants d'un noeud lu en entier (même calcul que la sonde, qui ne lit que les enfants) : sans
	l'infobulle affichée à la fin de la fenêtre."""
	enfants = [(enfant.rid, enfant.brut) for enfant in noeud.enfants]
	while enfants and noeud.enfants[len(enfants) - 1].role == Role.TOOLTIP:
		enfants.pop()
	return signatureDesEnfants(enfants)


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


def premierMessage(page):
	liste = listeDesMessages(page)
	articles = _articlesDe(page, liste) if liste is not None else []
	return articles[0] if articles else None


def boutonRecents(page):
	return page.parRid.get(RID_BOUTON_RECENTS)


def zoneDEcriture(page):
	"""La zone pour écrire un message : la première zone d'édition après la liste des messages, sinon None."""
	liste = listeDesMessages(page)
	if liste is None:
		return None
	for fiche in page.fiches:
		if fiche.debut >= liste.fin and fiche.noeud.role == Role.EDITABLETEXT and fiche.noeud.element is not None:
			return fiche
	return None


def avisSansZone(page):
	"""Vrai si un avis (barre d'état écrite dans la page) est après la liste des messages, sans zone pour écrire :
	salon d'annonces d'un autre serveur (relevé du 26/12)."""
	liste = listeDesMessages(page)
	return liste is not None and zoneDEcriture(page) is None and any(
		fiche.debut >= liste.fin and fiche.fin > fiche.debut and fiche.noeud.role == Role.STATUSBAR
		for fiche in page.fiches)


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
	"""Les fiches d'un type, dans l'ordre où le mode navigation les parcourt depuis decalage (None : le début).
	Un type que Phoenix n'a jamais (tableau, cadre, citation...) : aucune, et NVDA dit « pas de tableau suivant » comme
	sur une page web ; NotImplementedError lui faisait dire « Non supporté dans ce document » (touche T, 26/12)."""
	test = TYPES_RAPIDES.get(type_)
	if test is None:
		return []
	if direction == "up":
		return page.fichesContenant(decalage or 0, test)
	choisies = [f for f in page.fiches if f.fin > f.debut and test(f)]
	choisies.sort(key=lambda f: (f.debut, f.profondeur))
	if direction == "next":
		return [f for f in choisies if decalage is None or f.debut > decalage]
	if direction == "previous":
		return [f for f in reversed(choisies) if decalage is None or f.debut < decalage]
	raise ValueError(direction)

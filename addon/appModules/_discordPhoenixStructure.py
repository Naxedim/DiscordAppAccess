# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : ce dont la page est faite.

Noeud : un élément de l'arbre de Phoenix (lu par _discordPhoenixLecture, ou fabriqué dans les essais).
Fiche : la place d'un élément dans la page. Page : le texte lu par NVDA et ses fiches.
Ce module ne dépend que de controlTypes : il s'essaie sans NVDA (test_phoenix.py).
"""

import bisect

import controlTypes

Role = controlTypes.Role
State = controlTypes.State

# Au plus tant d'éléments écrits ou décrits : une page jamais sans fin, même si Phoenix boucle.
NOEUDS_MAX = 6000
# Rôles web qui font d'un groupe une région (touche D), à toute profondeur : Phoenix les donne depuis la 2.0.102170.
ROLES_REGION = {"navigation", "main", "complementary", "region", "banner", "contentinfo", "search", "form"}

class Noeud:
	"""Un élément de l'arbre, avec ce qu'il faut pour l'écrire. element : l'élément UIA (ou ce qu'on veut)."""

	def __init__(self, role, nom="", classe="", focalisable=False, etats=None, valeur=None, enfants=None,
			element=None, rid=None, niveau=None, roleWeb=None, courant=False):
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
		# Pour un groupe, le rôle qu'il aurait dans une page web (ARIA) : « article » (message, aperçu d'un lien),
		# « paragraph » (texte d'un message), « navigation », « main »... Phoenix le donne lui-même.
		self.roleWeb = roleWeb
		# Lien de ce qui est ouvert (le salon, la page Amis) : « aria-current » d'une page web.
		self.courant = courant
		# Morceau d'un message qui touche le morceau d'avant (« @mention » puis « , »), sans espace entre les deux.
		self.colle = False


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
	if deplie in (0, 1) and role == Role.MENUITEM:
		# Option qui en ouvre d'autres (« Rôles ») : « sous-menu », comme dans l'ancien Discord, pas « réduit ».
		etats.add(State.HASPOPUP)
	elif deplie in (0, 1) and role in (Role.BUTTON, Role.TOGGLEBUTTON, Role.COMBOBOX, Role.TREEVIEWITEM, Role.SPLITBUTTON):
		etats.add(State.EXPANDED if deplie == 1 else State.COLLAPSED)
	return role, etats


def estCourant(proprietesWeb):
	"""Vrai si les propriétés web d'un élément (UIA AriaProperties, « level=2;current=page ») le marquent comme la page
	ouverte. Pas « current=location » (partie visible des paramètres) : elle change en défilant, sans être relue."""
	return "current=page" in (proprietesWeb or "").split(";")


def etatChoisi(role):
	"""L'état d'un élément choisi (SelectionItem) : coché pour un bouton radio, comme dans l'ancien Discord ;
	« sélectionné » faisait dire à NVDA « sélectionné non coché » (paramètres, comparaison du 15/12)."""
	return State.CHECKED if role == Role.RADIOBUTTON else State.SELECTED

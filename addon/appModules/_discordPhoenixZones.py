# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : relire une zone de la fenêtre, pas toute la page.

Idée du joueur (26/12) : une information ne sert que lue, donc sous le curseur de NVDA ; relire surtout la zone où il est.
Une zone est une grande partie de la fenêtre (serveurs, salons, messages, membres...). L'arbre brut, tel que Phoenix le
donne, est gardé ici ; une relecture n'en remplace que ce qui a pu changer, et la page est faite d'une copie (la page
modifie l'arbre qu'on lui donne).

Mesuré hors de NVDA (964 éléments, 61 messages) : toute la page 63 ms, serveurs 12, membres 5, un message 0,6, les noms
de tous les messages 10. Dans la liste des messages, un message n'est donc relu que si son nom a changé, si Phoenix a
signalé un changement dedans, ou si le curseur y est (une réaction n'est pas dans le nom).

Rien ici ne parle à UIA : lire(element) rend un Noeud entier, enfantsDe(element) rend [(rid, nom, element)] des enfants.
Quand relire est décidé par _discordPhoenixSurveillance.
"""

import time

try:
	from . import _discordPhoenixReperes as reperes
except ImportError:  # hors du paquet (page_phoenix.py)
	import _discordPhoenixReperes as reperes

# Marques d'une zone à relire, en plus de l'identifiant d'un message.
RESTE = "reste"  # tout, sauf les messages de la liste
LISTE = "liste"  # messages ajoutés, retirés ou renommés
TOUS = "tous"  # tous les messages en détail : une réaction n'est pas dans le nom du message
# Au-delà de tant de messages à relire, la liste entière coûte moins cher.
MESSAGES_UN_PAR_UN = 15


class ZonePerdue(Exception):
	"""La fenêtre n'a plus la même forme : seule une lecture complète la retrouvera."""


def copie(noeud):
	"""Copie de l'arbre pour la page. Les éléments UIA sont partagés, jamais relus."""
	neuf = noeud.__class__.__new__(noeud.__class__)
	neuf.__dict__.update(noeud.__dict__)
	neuf.etats = set(noeud.etats)
	neuf.enfants = [copie(enfant) for enfant in noeud.enfants]
	return neuf


def pareils(a, b):
	"""Vrai si les deux arbres donneraient la même page."""
	if a is b:
		return True
	return (
		a.role == b.role and a.brut == b.brut and a.rid == b.rid and a.valeur == b.valeur and a.etats == b.etats
		and a.classe == b.classe and a.focalisable == b.focalisable and a.niveau == b.niveau
		and a.roleWeb == b.roleWeb and a.courant == b.courant and len(a.enfants) == len(b.enfants)
		and all(pareils(x, y) for x, y in zip(a.enfants, b.enfants))
	)


class Zone:
	"""Une grande partie de la fenêtre. marques : ce qui y est à relire. lueA : heure de sa dernière lecture."""

	def __init__(self, parent, rang, chemin, lueA):
		self.parent, self.rang = parent, rang
		# De la zone à la liste des messages, les deux comprises ; vide si la liste n'est pas dans cette zone.
		self.chemin = chemin
		# marques : RESTE, LISTE, TOUS, et des identifiants de messages.
		self.marques = set()
		self.lueA = lueA
		# Heure de la dernière lecture en détail de tous les messages.
		self.listeLueA = lueA
		self.indexer()

	noeud = property(lambda self: self.parent.enfants[self.rang])

	def indexer(self):
		"""Où est chaque élément : LISTE, RESTE, ou l'identifiant du message (élément de la liste) qui le contient."""
		self.places = {}
		self._indexer(self.noeud, RESTE)

	def _indexer(self, noeud, place):
		liste = self.chemin[-1] if self.chemin else None
		pile = [(noeud, place)]
		while pile:
			courant, place = pile.pop()
			if courant.rid is not None:
				self.places[courant.rid] = LISTE if courant is liste else place
			for enfant in courant.enfants:
				pile.append((enfant, enfant.rid or LISTE if courant is liste else place))


class Zones:
	"""L'arbre brut de la fenêtre et ses zones."""

	def __init__(self, racine, maintenant=None):
		maintenant = time.monotonic() if maintenant is None else maintenant
		self.racine = racine
		self.liste = reperes.noeudListeDesMessages(racine)
		# Le grand volet de la fenêtre : ses enfants sont les zones. Une fenêtre interne ou un menu est une zone entière.
		self.volet = max(racine.enfants, key=lambda n: len(n.enfants), default=None)
		if self.volet is not None and self.volet.role.name != "PANE":
			self.volet = None
		self.zones = []
		for rang, enfant in enumerate(racine.enfants):
			if enfant is not self.volet:
				self._ajouter(racine, rang, maintenant)
				continue
			for rangZone in range(len(enfant.enfants)):
				self._ajouter(enfant, rangZone, maintenant)

	def _ajouter(self, parent, rang, maintenant):
		chemin = self._cheminVers(parent.enfants[rang]) if self.liste is not None else []
		self.zones.append(Zone(parent, rang, chemin, maintenant))

	def _cheminVers(self, noeud):
		if noeud is self.liste:
			return [noeud]
		for enfant in noeud.enfants:
			suite = self._cheminVers(enfant)
			if suite:
				return [noeud] + suite
		return []

	def chercherLaListe(self):
		"""Une liste de messages est-elle apparue ? Un salon peut être lu avant l'arrivée de ses messages, ou une conversation
		vide recevoir le premier : sans la liste, chaque message suivant n'était vu qu'au bout de 10 s (audit 1.4.2)."""
		if self.liste is not None:
			return False
		self.liste = reperes.noeudListeDesMessages(self.racine)
		if self.liste is None:
			return False
		for zone in self.zones:
			zone.chemin = self._cheminVers(zone.noeud)
			if zone.chemin:
				zone.indexer()
		return True

	def ridsDuVolet(self):
		"""Les zones du grand volet : une de plus ou de moins (liste des membres montrée, cachée) = tout relire."""
		return [enfant.rid for enfant in self.volet.enfants] if self.volet is not None else None

	def noeudDEtat(self):
		"""L'élément où Discord écrit qui est en train d'écrire, ou None : la barre d'état posée dans le grand volet, après la
		conversation. Un avis (« Suis ce salon... ») est aussi une barre d'état, mais dans la conversation."""
		enfants = self.volet.enfants if self.volet is not None else ()
		return next((enfant for enfant in reversed(enfants) if enfant.role.name == "STATUSBAR"), None)

	def zoneDe(self, rid):
		"""(zone, place) d'un élément, ou (None, None) s'il n'est pas dans l'arbre lu."""
		if rid is not None:
			for zone in self.zones:
				place = zone.places.get(rid)
				if place is not None:
					return zone, place
		return None, None

	def zoneDesMessages(self):
		return next((zone for zone in self.zones if zone.chemin), None)

	def relire(self, zone, lire, enfantsDe, maintenant=None):
		"""Relit ce qui est marqué dans la zone. Vrai si quelque chose y a changé."""
		marques, zone.marques = zone.marques, set()
		if maintenant is None:
			maintenant = time.monotonic()
		if not zone.chemin:
			neuf = lire(zone.noeud.element)
			change = self._remplacer(zone.parent, zone.rang, neuf)
			zone.lueA = zone.listeLueA = maintenant
		else:
			change = False
			if RESTE in marques:
				change = self._relireAutourDeLaListe(zone, lire, enfantsDe)
			messages = marques - {RESTE, LISTE, TOUS}
			if TOUS in marques:
				change = self._relireTout(lire) or change
				zone.listeLueA = maintenant
			elif LISTE in marques or len(messages) > MESSAGES_UN_PAR_UN:
				change = self._relireListe(lire, enfantsDe, messages) or change
			elif messages:
				change = self._relireMessages(lire, messages) or change
			if RESTE in marques and marques & {LISTE, TOUS}:
				zone.lueA = maintenant
		if change:
			zone.indexer()
		return change

	@staticmethod
	def _remplacer(parent, rang, neuf):
		"""Met le noeud relu à la place de l'ancien, seulement s'il est différent."""
		ancien = parent.enfants[rang]
		if neuf.rid != ancien.rid:
			raise ZonePerdue("autre élément")
		if pareils(ancien, neuf):
			return False
		parent.enfants[rang] = neuf
		return True

	@staticmethod
	def _renommer(noeud, vus):
		"""Le nom d'un élément du chemin, qui n'est jamais relu en entier (« Messages dans ... », nom du salon) : pris dans les
		enfants de son parent. Vrai s'il a changé (audit 1.4.2 : l'ancien nom restait jusqu'à la lecture complète)."""
		nom = next((nom for rid, nom, _element in vus if rid == noeud.rid), None)
		if nom is None or nom == noeud.brut:
			return False
		noeud.brut, noeud.nom = nom, nom.strip()
		return True

	def _relireAutourDeLaListe(self, zone, lire, enfantsDe):
		change = False
		if zone.parent.element is not None:
			change = self._renommer(zone.noeud, enfantsDe(zone.parent.element))
		for noeud, suivant in zip(zone.chemin, zone.chemin[1:]):
			vus = enfantsDe(noeud.element)
			change = self._renommer(suivant, vus) or change
			if [rid for rid, _nom, _element in vus] != [enfant.rid for enfant in noeud.enfants]:
				# Un avis, une zone pour écrire de plus : la forme a changé, mais seulement ici.
				anciens = {enfant.rid: enfant for enfant in noeud.enfants}
				if suivant.rid not in [rid for rid, _nom, _element in vus]:
					raise ZonePerdue("liste des messages partie")
				noeud.enfants[:] = [suivant if rid == suivant.rid else self._neufOuAncien(anciens.get(rid), lire(element))
					for rid, _nom, element in vus]
				change = True
				continue
			for rang, enfant in enumerate(noeud.enfants):
				if enfant is not suivant:
					change = self._remplacer(noeud, rang, lire(enfant.element)) or change
		return change

	@staticmethod
	def _neufOuAncien(ancien, neuf):
		return ancien if ancien is not None and pareils(ancien, neuf) else neuf

	def _relireListe(self, lire, enfantsDe, messages):
		"""La liste vue de haut (identifiants et noms) ; en détail, seulement les messages nouveaux, renommés ou marqués."""
		liste = self.liste
		vus = enfantsDe(liste.element)
		if not vus and liste.enfants:
			raise ZonePerdue("liste des messages vide")
		anciens = {enfant.rid: enfant for enfant in liste.enfants if enfant.rid is not None}

		def garde(rid, nom):
			ancien = anciens.get(rid)
			return ancien if ancien is not None and rid not in messages and ancien.brut == nom else None

		gardes = [garde(rid, nom) for rid, nom, _element in vus]
		if gardes.count(None) > MESSAGES_UN_PAR_UN:
			return self._relireTout(lire)
		return self._garnir([
			ancien or self._neufOuAncien(anciens.get(rid), lire(element))
			for ancien, (rid, _nom, element) in zip(gardes, vus)
		])

	def _relireTout(self, lire):
		"""Tous les messages en détail, en une seule lecture."""
		neufs = lire(self.liste.element).enfants
		if not neufs and self.liste.enfants:
			raise ZonePerdue("liste des messages vide")
		anciens = {enfant.rid: enfant for enfant in self.liste.enfants if enfant.rid is not None}
		return self._garnir([self._neufOuAncien(anciens.get(neuf.rid), neuf) for neuf in neufs])

	def _garnir(self, enfants):
		"""Met ces messages dans la liste. Vrai s'ils ont changé."""
		liste = self.liste
		if len(enfants) == len(liste.enfants) and all(a is b for a, b in zip(enfants, liste.enfants)):
			return False
		liste.enfants[:] = enfants
		return True

	def _relireMessages(self, lire, messages):
		change = False
		for rang, enfant in enumerate(self.liste.enfants):
			if enfant.rid in messages:
				change = self._remplacer(self.liste, rang, lire(enfant.element)) or change
		return change

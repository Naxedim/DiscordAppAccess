# -*- coding: utf-8 -*-
"""Vérifie la page que l'extension lit dans Discord Phoenix : après une mise à jour de Discord, ou avant et après un
changement des règles de la page. Sans NVDA ; lecture seule, ni touche ni clic envoyés.

Usage :
  python verifier_phoenix.py [ARBRE.json] [--noms]
      La fenêtre ouverte (ou un relevé d'arbre_phoenix.py) : les parties trouvées, puis ce qui est à regarder (bouton
      lu deux fois, texte qui répète un bouton, message sans heure, mots d'un message perdus ou lus deux fois, texte de
      Discord absent de la page, titre ou région de Discord qui n'en est pas dans la page, ou l'inverse).
  python verifier_phoenix.py --garder NOM [ARBRE.json]
      En plus, garde ce relevé comme modèle : l'arbre et la page attendue, chaque mot remplacé par un mot neutre.
  python verifier_phoenix.py --comparer [--accepter]
      Refait la page de chaque modèle avec les règles actuelles et montre les lignes qui changent. --accepter : ces
      changements sont voulus, les pages attendues sont remplacées.

Les textes sont masqués (chaque mot -> un numéro) ; --noms les montre : ce sont des noms de personnes, ne rien en committer.
Modèles : rapports/modeles, dossier ignoré par Git. Code de sortie : 0 rien à signaler, 1 sinon.
"""

import bisect
import collections
import difflib
import glob
import json
import os
import re
import sys
import types

import page_phoenix
from page_phoenix import Role, pagePhoenix, reperes

# _discordCommun (masquer) demande deux modules de NVDA.
sys.modules.setdefault("globalVars", types.ModuleType("globalVars"))
sys.modules.setdefault("logHandler", types.SimpleNamespace(log=None))
from _discordCommun import PONCTUATION, masquer  # noqa: E402

MODELES = os.path.join(page_phoenix.ICI, "rapports", "modeles")
# Ce qu'un modèle garde d'un élément, en plus de son nom et de sa valeur rendus neutres : rien d'autre n'y entre.
CLES_SANS_TEXTE = (
	"type", "classe", "focalisable", "actif", "bascule", "deplie", "choisi", "rid", "niveau", "ariaRole", "aria",
)
# Une ligne plus courte peut revenir dans un message (« ok », le nom d'un bouton).
LIGNE_LONGUE = 12


def mots(texte):
	return set(re.findall(r"\w+", (texte or "").lower()))


def _estTexteSimple(noeud):
	return noeud.role == Role.STATICTEXT and not noeud.enfants and bool(noeud.nom)


def lignesDe(page):
	"""[texte, boutons (nom, noeud), vrai si c'est un titre] de chaque ligne de la page, dans l'ordre."""
	debuts = sorted(set(page.debutsDeLigne))
	lignes = [[page.texte[debut:page.ligneDe(debut)[1]].strip(), [], False] for debut in debuts]
	for fiche in page.fiches:
		role = (fiche.champ or {}).get("role")
		ligne = lignes[bisect.bisect_right(debuts, fiche.debut) - 1]
		if role in pagePhoenix.ROLES_BOUTON:
			ligne[1].append((page.texte[fiche.debut:fiche.fin].strip(), fiche.noeud))
		elif role == Role.HEADING:
			ligne[2] = True
	return lignes


def _repetitions(page):
	bouton = None
	for texte, boutons, titre in lignesDe(page):
		# Un bouton double contient des textes ; « Plus » (d'un message) puis « Plus d'options » (la zone pour écrire)
		# sont deux boutons.
		if bouton and boutons and boutons[0][1].enfants and boutons[0][0] != bouton and boutons[0][0].startswith(bouton):
			yield "bouton lu deux fois", boutons[0][0]
		elif bouton and not boutons and not titre and mots(texte) and mots(texte) <= mots(bouton):
			yield "texte qui répète le bouton d'avant", texte
			continue
		bouton = boutons[-1][0] if boutons else None


def _messagesSansHeure(page):
	"""L'heure est dans la première ligne, ou dans l'en-tête (une réponse commence par ce à quoi elle répond)."""
	titres = [f for f in page.fiches if (f.champ or {}).get("role") == Role.HEADING]
	for fiche in page.fiches:
		if fiche.champ is not None and fiche.champ.get("role") == Role.ARTICLE:
			premiere = page.texte[fiche.debut:page.ligneDe(fiche.debut)[1]].strip()
			entetes = [page.texte[t.debut:t.fin] for t in titres if fiche.debut <= t.debut < fiche.fin]
			if not any(c.isdigit() for ligne in [premiere] + entetes for c in ligne):
				yield "message sans heure", premiere


def _messagesIncomplets(page):
	"""Phoenix met le texte entier d'un message dans le nom de l'article : la page doit en avoir chaque mot, une fois."""
	def compter(texte):
		return collections.Counter(re.findall(r"\w+", texte.lower()))
	for fiche in page.fiches:
		if (fiche.champ or {}).get("role") != Role.ARTICLE or not fiche.noeud.brut:
			continue
		attendu, lu = pagePhoenix._NomDeMessage(fiche.noeud.brut).texte, page.texte[fiche.debut:fiche.fin]
		# L'icône d'un salon cité (« Texte ») est dans le nom de l'article, pas dans la page : le lien suffit.
		icones, pile = [], [fiche.noeud]
		while pile:
			noeud = pile.pop()
			icones.extend(e.nom for e in noeud.enfants if noeud.role == Role.LINK and e.role == Role.GRAPHIC)
			pile.extend(noeud.enfants)
		perdus = compter(attendu) - compter(lu) - compter(" ".join(icones))
		if perdus:
			yield "mots d'un message absents de la page", " ".join(perdus)
		lignes = collections.Counter(ligne.strip() for ligne in lu.split("\n") if len(ligne.strip()) > LIGNE_LONGUE)
		for ligne, fois in lignes.items():
			if fois > max(1, attendu.count(ligne)):
				yield "ligne d'un message lue deux fois", ligne


def _textesAbsents(racine, page):
	"""Textes, et phrases entières (« Joue à Jeu » d'un groupe dont l'arbre ne donne que « Jeu »), que la page n'a pas."""
	dits = mots(page.texte)
	for fiche in page.fiches:
		dits |= mots((fiche.champ or {}).get("name"))
	pile = [(racine, False)]
	while pile:
		noeud, dansUneListe = pile.pop()
		if noeud.classe in pagePhoenix.CLASSES_IGNOREES or noeud.role == Role.TOOLTIP:
			continue
		if noeud.role in pagePhoenix.ROLES_FEUILLE and dansUneListe:
			# Un serveur, un salon, une conversation : son nom dit déjà ce qu'il contient (icône, badges).
			continue
		avant = None
		for enfant in noeud.enfants:
			if enfant.roleWeb == "paragraph":  # texte d'un message : vérifié mot par mot (_messagesIncomplets)
				continue
			dateLongue = (
				avant is not None and _estTexteSimple(avant) and _estTexteSimple(enfant)
				and enfant.nom.endswith(avant.nom.split()[-1]))
			if ((_estTexteSimple(enfant) or pagePhoenix._estUnePhrase(enfant)) and not dateLongue
					and enfant.classe not in pagePhoenix.CLASSES_IGNOREES and not mots(enfant.nom) <= dits
					and not (avant is None and noeud.role == Role.PANE and _estUnSigle(noeud))):
				yield "texte de Discord absent de la page", enfant.nom
			avant = enfant
		dansUneListe = dansUneListe or noeud.role in (Role.LISTITEM, Role.TREEVIEW)
		pile.extend((enfant, dansUneListe) for enfant in reversed(noeud.enfants) if enfant.roleWeb != "paragraph")


def _estUnSigle(barre):
	"""Vrai si la barre du haut commence par le sigle d'un serveur sans icône : la page ne le lit pas, exprès."""
	return len(barre.enfants) > 1 and pagePhoenix._estUnSigle(*barre.enfants[:2])


def _regionsPerdues(racine, page):
	"""Parties que Phoenix marque et où la touche D ne va pas. Pas « region » : la page en tait quelques-unes, exprès."""
	lues = {fiche.noeud.rid for fiche in page.fiches if (fiche.champ or {}).get("landmark")}
	pile = [racine]
	while pile:
		noeud = pile.pop()
		if noeud.roleWeb in pagePhoenix.ROLES_REGION - {"region"} and noeud.rid not in lues:
			yield "région de Discord absente de la page", noeud.nom
		pile.extend(reversed(noeud.enfants))


def _titres(racine, page):
	"""Titres que Phoenix marque et que la page n'a pas, puis titres que la page est seule à voir."""
	lus = {fiche.noeud.rid: fiche for fiche in page.fiches if (fiche.champ or {}).get("role") == Role.HEADING}
	if not pagePhoenix._aDesTitres(racine):
		return
	pile = [(racine, None)]
	while pile:
		noeud, parent = pile.pop()
		niveau = pagePhoenix.niveauDonne(noeud, parent)
		# La fiche d'un titre est celle du titre, ou de son premier morceau.
		trouves = [rid for rid in [noeud.rid] + [e.rid for e in noeud.enfants] if rid in lus]
		if niveau and not trouves:
			yield "titre de Discord absent de la page", noeud.nom
		if niveau or (parent is not None and parent.role == Role.WINDOW and noeud.nom == parent.nom):
			for rid in trouves:
				del lus[rid]
		if noeud.role not in pagePhoenix.ROLES_FEUILLE:
			pile.extend((enfant, noeud) for enfant in reversed(noeud.enfants))
	for fiche in lus.values():
		if fiche.noeud.role not in pagePhoenix.ROLES_BOUTON:  # section de la Soundboard : un bouton
			yield "titre que Discord ne marque pas", page.texte[fiche.debut:fiche.fin].strip()


def aRegarder(racine, page):
	"""[(ce qui semble mal lu, texte)]. racine : l'arbre tel que relevé, pas celui que construirePage a modifié."""
	return (list(_repetitions(page)) + list(_messagesSansHeure(page)) + list(_messagesIncomplets(page))
		+ list(_textesAbsents(racine, page)) + list(_titres(racine, page)) + list(_regionsPerdues(racine, page)))


def parties(racine, page):
	"""Ce qui a été trouvé, en une ligne : pour voir qu'une partie de la fenêtre n'est plus reconnue."""
	roles = [fiche.champ.get("role") for fiche in page.fiches if fiche.champ is not None]
	niveaux = [fiche.champ.get("level") for fiche in page.fiches if (fiche.champ or {}).get("role") == Role.HEADING]
	return "serveurs %d, messages %d, zones d'édition %d, régions %d, titres %s, boutons %d, lignes %d" % (
		len(reperes.serveursDuPremierNiveau(racine)), reperes.nombreDeMessages(page), roles.count(Role.EDITABLETEXT),
		roles.count(Role.LANDMARK), ", ".join("%d de niveau %s" % (niveaux.count(n), n) for n in sorted(set(niveaux))) or "0",
		sum(1 for role in roles if role in pagePhoenix.ROLES_BOUTON), len(page.debutsDeLigne))


class Neutre:
	"""Remplace chaque mot par un mot neutre, toujours le même : les noms disparaissent, les répétitions que suivent les
	règles de la page restent. Un nombre garde sa longueur (une heure reste une heure), un émoji devient 🙂."""

	def __init__(self):
		self.connus = {}
		self.nombres = {}

	def _mot(self, trouve):
		mot = trouve.group(0)
		cle = mot.lower()
		if cle not in self.connus:
			if re.fullmatch("[0-9]+", cle):
				rang = self.nombres.get(len(cle), 0)
				self.nombres[len(cle)] = rang + 1
				self.connus[cle] = str(rang).zfill(len(cle))
			else:
				self.connus[cle] = "mot%d" % len(self.connus)
		neutre = self.connus[cle]
		if len(mot) > 1 and mot.isupper():
			return neutre.upper()
		return neutre.capitalize() if mot[0].isupper() else neutre

	def __call__(self, texte):
		texte = re.sub(r"\w+", self._mot, texte)
		return "".join(c if c.isalnum() or c.isspace() or c in PONCTUATION else "🙂" for c in texte)


def neutraliser(releve, neutre):
	"""Le relevé sans aucun texte venu de Discord."""
	copie = {cle: releve[cle] for cle in CLES_SANS_TEXTE if cle in releve}
	for cle in ("nom", "valeur"):
		if releve.get(cle) is not None:
			copie[cle] = neutre(str(releve[cle]))
	copie["enfants"] = [neutraliser(enfant, neutre) for enfant in releve.get("enfants") or []]
	return copie


def _page(releve):
	return pagePhoenix.construirePage(page_phoenix.noeud(releve))


def _forme(page):
	"""Les rôles de la page, sans aucun texte."""
	return [(fiche.champ.get("role"), fiche.champ.get("level")) for fiche in page.fiches if fiche.champ is not None]


def _ecrire(chemin, texte):
	with open(chemin, "w", encoding="utf-8", newline="\n") as f:
		f.write(texte)


def garder(nom, releve):
	"""Ajoute un modèle ; vrai si la page neutre a la même forme que la vraie."""
	propre = neutraliser(releve, Neutre())
	page = _page(propre)
	os.makedirs(MODELES, exist_ok=True)
	chemin = os.path.join(MODELES, re.sub(r"[^\w.-]+", "-", nom))
	_ecrire(chemin + ".json", json.dumps(propre, ensure_ascii=False, separators=(",", ":")))
	_ecrire(chemin + ".txt", page_phoenix.montrer(page))
	return _forme(page) == _forme(_page(releve))


def comparer(accepter=False):
	"""Nombre de modèles dont la page a changé."""
	changes = 0
	chemins = sorted(glob.glob(os.path.join(MODELES, "*.json")))
	if not chemins:
		print("Aucun modèle : en garder un avec --garder NOM.")
	for chemin in chemins:
		with open(chemin, encoding="utf-8") as f:
			obtenue = page_phoenix.montrer(_page(json.load(f)))
		with open(chemin[:-5] + ".txt", encoding="utf-8") as f:
			attendue = f.read()
		# Sans les deux lignes d'en-tête du format.
		ecarts = list(difflib.unified_diff(attendue.split("\n"), obtenue.split("\n"), n=0, lineterm=""))[2:]
		ecarts = [ligne for ligne in ecarts if not ligne.startswith("@@")]
		print("%s : %s" % (os.path.basename(chemin)[:-5], "%d lignes changées" % len(ecarts) if ecarts else "identique"))
		for ligne in ecarts:
			print("  " + ligne)
		changes += bool(ecarts)
		if ecarts and accepter:
			_ecrire(chemin[:-5] + ".txt", obtenue)
	return changes


def main(arguments):
	options = {a for a in arguments if a.startswith("--")}
	reste = [a for a in arguments if not a.startswith("--")]
	if options - {"--noms", "--garder", "--comparer", "--accepter"} or ("--garder" in options and not reste):
		print(__doc__)
		return 2
	if "--comparer" in options:
		return 1 if comparer("--accepter" in options) else 0
	nom = reste.pop(0) if "--garder" in options else None
	releve = page_phoenix.lireJson(reste[0] if reste else None)
	racine, page = page_phoenix.noeud(releve), _page(releve)
	print("Trouvé : " + parties(racine, page))
	trouves = aRegarder(racine, page)
	print("À regarder : %d" % len(trouves))
	for quoi, texte in trouves:
		print("  %s : %s" % (quoi, texte if "--noms" in options else masquer(texte)))
	if nom is not None:
		fidele = garder(nom, releve)
		print("Modèle gardé, sans aucun nom." if fidele else "Modèle gardé, mais sa page n'a pas la forme de la vraie.")
	return 1 if trouves else 0


if __name__ == "__main__":
	sys.stdout.reconfigure(encoding="utf-8")
	sys.exit(main(sys.argv[1:]))

# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : texte du rapport NVDA+alt+r.

Ce que NVDA et UIAutomation savent du focus et de ses parents, l'arbre autour, puis la page du mode navigation.
"""

from appModules._discordCommun import _lire, masquer, repond
from appModules._discordPhoenixObjets import ELEMENTS_MAX, documentPhoenixDuFocus
from appModules._discordPhoenixVoixEtServeurs import PROFONDEUR_MAX


def decrire(obj):
	"""Une ligne qui résume ce que NVDA et UIAutomation savent d'un élément. Textes de Discord masqués (rien de
	personnel dans un rapport) ; la classe, qui vient du programme, reste."""
	role = _lire(obj, "role")
	morceaux = ["rôle=%s" % getattr(role, "name", role), "nom=%r" % masquer(_lire(obj, "name"))]
	for attribut, titre, masque in (
		("description", "description", True),
		("value", "valeur", True),
		("UIAClassName", "classe", False),
		("UIAAutomationId", "id", True),
	):
		valeur = _lire(obj, attribut)
		if valeur:
			morceaux.append("%s=%r" % (titre, masquer(valeur) if masque else valeur))
	etats = _lire(obj, "states") or set()
	if etats:
		morceaux.append("états=%s" % ",".join(sorted(str(getattr(e, "name", e)) for e in etats)))
	return " ; ".join(morceaux)


# L'arbre du rapport : Discord est interrogé de nouveau tous les tant d'éléments, il peut se figer en route.
ELEMENTS_ENTRE_DEUX_TESTS = 20


def arbre(obj, profondeur=0, compte=None):
	compte = [0] if compte is None else compte
	compte[0] += 1
	if compte[0] > ELEMENTS_MAX:
		return []
	if compte[0] % ELEMENTS_ENTRE_DEUX_TESTS == 0 and not repond(_lire(obj, "windowHandle")):
		compte[0] = ELEMENTS_MAX
		return ["(Discord ne répond plus, la suite n'est pas lue)"]
	lignes = ["  " * profondeur + decrire(obj)]
	if profondeur < PROFONDEUR_MAX:
		for enfant in _lire(obj, "children") or []:
			lignes.extend(arbre(enfant, profondeur + 1, compte))
	return lignes


def texteDuRapport(focus, ancetres):
	"""Le rapport de NVDA+alt+r dans Phoenix : l'élément, ses ancêtres, ce qui l'entoure, puis la page du mode
	navigation et l'arbre de Phoenix tels que NVDA les voit. Discord figé : seulement la page déjà lue (audit 1.4.2 :
	chaque élément demandé attendait avec lui, jusqu'à 400)."""
	if repond(_lire(focus, "windowHandle")):
		lignes = ["Élément en cours :", decrire(focus), "", "Ancêtres (du plus loin au plus proche) :"]
		lignes.extend(decrire(a) for a in ancetres)
		parent = _lire(focus, "parent")
		racine = _lire(parent, "parent") or parent or focus
		lignes.extend(["", "Contenu autour :"])
		lignes.extend(arbre(racine))
	else:
		lignes = ["Discord ne répond pas : page de la dernière lecture."]
	texte = "\n".join(lignes) + "\n"
	document = documentPhoenixDuFocus()
	if document is not None:
		texte += "\n" + document.texteDuRapport()
	return texte


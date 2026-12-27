# -*- coding: utf-8 -*-
"""Écrit l'arbre UIAutomation de la fenêtre Discord Phoenix en JSON (lecture seule, rien n'est touché).

Usage : python arbre_phoenix.py SORTIE.json
Lu comme NVDA le lit, niveaux de titre et rôles ARIA compris, avec « boite a outils/nvda/uia.py ». Ce relevé est fait de
noms de personnes et de messages : ne rien en committer. Après un changement d'onglet, de salon ou de fenêtre, attendre
4 s : Phoenix a planté trois fois pendant un relevé complet fait trop tôt (15/12).
"""

import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "boite a outils", "nvda"))
import uia  # noqa: E402

# L'ancien Discord a une autre classe de fenêtre : les deux peuvent être ouverts.
CLASSE = "Zed::Window"


def lire():
	"""L'arbre de la fenêtre ouverte, en dictionnaires (clés : uia.PROPRIETES et « enfants »)."""
	fenetre = uia.fenetre(CLASSE)
	if fenetre is None:
		raise SystemExit("Discord Phoenix n'est pas ouvert.")
	return uia.lireArbre(uia.Client(), fenetre)


if __name__ == "__main__":
	if len(sys.argv) != 2:
		raise SystemExit(__doc__)
	with open(sys.argv[1], "w", encoding="utf-8") as sortie:
		json.dump(lire(), sortie, ensure_ascii=False)

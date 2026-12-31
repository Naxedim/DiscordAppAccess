# -*- coding: utf-8 -*-
"""Guide de l'extension dans les 30 langues de Discord : docs/LANGUE.md -> addon/doc/LANGUE/readme.html.

NVDA ouvre addon/doc/LANGUE/readme.html (docFileName du manifeste) depuis le bouton Aide du gestionnaire
d'extensions et de l'Add-on Store, dans sa langue, sinon en anglais.

Usage :
  python documentation.py              écrit les pages HTML de toutes les langues
  python documentation.py --verifier   vérifie chaque guide contre l'anglais (structure, touches, liens)

Les guides sont en Markdown simple : titres # à ####, paragraphes, listes - et 1., tableaux, **gras**,
`code` et [liens](adresse). Rien d'autre n'est reconnu : le guide reste lisible tel quel.
"""

import html
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCES = os.path.join(ICI, "docs")
SORTIE = os.path.join(ICI, "addon", "doc")
NOM_DU_FICHIER = "readme.html"
# Ce qui doit se retrouver tel quel dans chaque langue : touches NVDA, dossier des rapports, noms propres.
REPERES = (
	"NVDA+F5", "NVDA+F7", "NVDA+alt+f", "NVDA+alt+p", "NVDA+alt+m", "NVDA+alt+r", "Phoenix",
	"%APPDATA%\\nvda\\discordAppAccess-reports", "2025.1", "GitHub",
)


def langues():
	return sorted(nom[:-3] for nom in os.listdir(SOURCES) if nom.endswith(".md"))


def lire(langue):
	with open(os.path.join(SOURCES, langue + ".md"), encoding="utf-8") as f:
		return f.read()


def blocs(texte):
	"""Le guide en blocs : (genre, contenu). genre : h1 à h4, p, ul, ol (liste de points), table (lignes)."""
	sortie, paragraphe, liste, genreListe, tableau = [], [], [], None, []

	def fermer():
		nonlocal paragraphe, liste, genreListe, tableau
		if paragraphe:
			sortie.append(("p", " ".join(paragraphe)))
		if liste:
			sortie.append((genreListe, liste))
		if tableau:
			sortie.append(("table", tableau))
		paragraphe, liste, genreListe, tableau = [], [], None, []

	for ligne in texte.splitlines():
		brute = ligne.strip()
		titre = re.match(r"(#{1,4}) (.*)", brute)
		point = re.match(r"(-|\d+\.) (.*)", brute)
		if not brute:
			fermer()
		elif titre:
			fermer()
			sortie.append(("h%d" % len(titre.group(1)), titre.group(2)))
		elif brute.startswith("|"):
			if paragraphe or liste:
				fermer()
			cellules = [c.strip() for c in brute.strip("|").split("|")]
			if not all(re.fullmatch(r":?-+:?", c) for c in cellules):
				tableau.append(cellules)
		elif point:
			genre = "ul" if point.group(1) == "-" else "ol"
			if paragraphe or tableau or (liste and genre != genreListe):
				fermer()
			genreListe = genre
			liste.append(point.group(2))
		elif liste and ligne.startswith("  "):
			liste[-1] += " " + brute
		else:
			if liste or tableau:
				fermer()
			paragraphe.append(brute)
	fermer()
	return sortie


def enLigne(texte):
	"""Gras, code et liens d'une ligne, le reste échappé pour HTML."""
	morceaux = re.split(r"(`[^`]+`|\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\))", texte)
	sortie = []
	for morceau in morceaux:
		if morceau.startswith("`") and morceau.endswith("`") and len(morceau) > 1:
			sortie.append("<code>%s</code>" % html.escape(morceau[1:-1]))
		elif morceau.startswith("**") and morceau.endswith("**"):
			sortie.append("<strong>%s</strong>" % html.escape(morceau[2:-2]))
		elif re.fullmatch(r"\[[^\]]+\]\([^)]+\)", morceau):
			texteLien, adresse = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", morceau).groups()
			sortie.append('<a href="%s">%s</a>' % (html.escape(adresse, quote=True), html.escape(texteLien)))
		else:
			sortie.append(html.escape(morceau))
	return "".join(sortie)


def versHTML(langue, texte):
	contenu = []
	titre = "Discord App Access"
	for genre, valeur in blocs(texte):
		if genre == "h1":
			titre = valeur
			contenu.append("<h1>%s</h1>" % enLigne(valeur))
		elif genre in ("h2", "h3", "h4"):
			contenu.append("<%s>%s</%s>" % (genre, enLigne(valeur), genre))
		elif genre == "p":
			contenu.append("<p>%s</p>" % enLigne(valeur))
		elif genre in ("ul", "ol"):
			points = "".join("<li>%s</li>" % enLigne(p) for p in valeur)
			contenu.append("<%s>%s</%s>" % (genre, points, genre))
		elif genre == "table":
			entete, lignes = valeur[0], valeur[1:]
			contenu.append(
				"<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % (
					"".join('<th scope="col">%s</th>' % enLigne(c) for c in entete),
					"".join("<tr>%s</tr>" % "".join("<td>%s</td>" % enLigne(c) for c in ligne) for ligne in lignes),
				)
			)
	codeLangue = langue.replace("_", "-")
	return (
		'<!DOCTYPE html>\n<html lang="%s">\n<head>\n<meta charset="utf-8">\n<title>%s</title>\n'
		"<style>body{font-family:sans-serif;max-width:50em;margin:auto;padding:1em;line-height:1.5}"
		"table{border-collapse:collapse}th,td{border:1px solid #888;padding:.3em .6em;text-align:left}</style>\n"
		"</head>\n<body>\n%s\n</body>\n</html>\n"
	) % (codeLangue, html.escape(titre), "\n".join(contenu))


def forme(texte):
	"""La forme d'un guide, à comparer d'une langue à l'autre : genres des blocs, nombre de points et de lignes."""
	return [(genre, len(valeur) if isinstance(valeur, list) else 1) for genre, valeur in blocs(texte)]


def liens(texte):
	return re.findall(r"\]\(([^)]+)\)", texte)


def versions(texte):
	"""Les versions des notes de version, dans l'ordre du guide."""
	return [titre.group() for genre, valeur in blocs(texte) if genre == "h3" for titre in [re.match(r"\d+\.\d+\.\d+", valeur)] if titre]


def versionDuManifeste():
	with open(os.path.join(ICI, "addon", "manifest.ini"), encoding="utf-8") as f:
		return re.search(r"^version\s*=\s*(\S+)", f.read(), re.M).group(1)


def libelles(langue):
	"""Les cases, les listes et les deux boutons du panneau, comme NVDA les dit dans cette langue : sans la lettre de raccourci, ni
	l'explication entre parenthèses de la case des préversions, que le guide donne en toutes lettres."""
	import traductions
	return [re.sub(r"\s*[(（][^)）]*[)）]", "", re.sub(r"\(&\w\)$", "", re.sub(r"\s*:$", "", texte))).replace("&", "") for texte in (
		p if langue == "en" else traductions.TRADUCTIONS[langue][traductions.PHRASES.index(p)] for p in (
			"Use &browse mode in the new Discord app", "Read &new messages of the open channel automatically",
			"Report who is &typing in the open conversation", "Check for &updates on GitHub automatically",
			"Also offer &pre-release versions (test versions)", "Check for a &stable update", "Check for a pre-&release",
			"&Announce new messages as:", "&Maximum number of new messages read at once:", "&Length of new messages:",
			"Message t&ime:", "Spell &checker language:", "Focus when a channel &opens:", "Use anc&hors on channels and servers (experimental)"))]


def fois(libelle, texte):
	"""Combien de fois ce nom est dans le texte, sans compter les blancs (« プレリリース版 (テスト版) も » sans sa parenthèse)."""
	return "".join(texte.split()).count("".join(libelle.split()))


def verifier():
	erreurs = []
	modele = lire("en")
	if versions(modele)[:1] != [versionDuManifeste()]:
		erreurs.append("en : pas de notes pour la version %s en tête des notes de version" % versionDuManifeste())
	attendues = set(__import__("traductions").DESCRIPTIONS)
	presentes = set(langues())
	if presentes != attendues:
		erreurs.append("langues : manquantes %s ; en trop %s" % (sorted(attendues - presentes), sorted(presentes - attendues)))
	for langue in sorted(presentes):
		texte = lire(langue)
		if forme(texte) != forme(modele):
			erreurs.append("%s : la structure n'est pas celle de l'anglais (titres, paragraphes, points, lignes)" % langue)
		if versions(texte) != versions(modele):
			erreurs.append("%s : les versions des notes ne sont pas celles de l'anglais" % langue)
		if liens(texte) != liens(modele):
			erreurs.append("%s : les liens ne sont pas ceux de l'anglais" % langue)
		for repere in REPERES:
			if repere.lower() not in texte.lower():
				erreurs.append("%s : %r manque" % (langue, repere))
		for anglais, libelle in zip(libelles("en"), libelles(langue)):
			if fois(libelle, texte) < fois(anglais, modele):
				erreurs.append("%s : %r manque (nom exact dans les paramètres de NVDA)" % (langue, libelle))
		if texte.count("`") != modele.count("`"):
			erreurs.append("%s : nombre de ` différent (code)" % langue)
	return erreurs


def ecrire():
	for langue in langues():
		dossier = os.path.join(SORTIE, langue)
		os.makedirs(dossier, exist_ok=True)
		with open(os.path.join(dossier, NOM_DU_FICHIER), "w", encoding="utf-8", newline="\n") as f:
			f.write(versHTML(langue, lire(langue)))
	return langues()


if __name__ == "__main__":
	sys.path.insert(0, ICI)
	# Une erreur citée en cyrillique ou en hindi ne doit pas arrêter le contrôle dans une console cp1252.
	sys.stdout.reconfigure(errors="backslashreplace")
	if "--verifier" in sys.argv:
		erreurs = verifier()
		print("\n".join(erreurs) or "Guides complets : %d langues." % len(langues()))
		sys.exit(1 if erreurs else 0)
	print("Écrit : %d langues dans addon/doc." % len(ecrire()))

# -*- coding: utf-8 -*-
"""Met côte à côte les blocages de la nouvelle application Discord et ce que faisait l'extension à ce moment-là.

Usage : python comparer_blocages.py [--depuis HH:MM] [--seuil MS] [--marge S]

Discord note lui-même chaque blocage (« foreground hang », pendant l'utilisation) dans
%LOCALAPPDATA%\\Discord\\phoenix\\logs\\discord-desktop.log*, en heure UTC, à la fin du blocage, avec sa durée.
NVDA (%TEMP%\\nvda.log et nvda-old.log) a les lignes de l'extension : « lecture lente » (une lecture de la fenêtre
d'au moins 0,5 s, datée de sa fin), défilements, et les gels de NVDA (watchdog).
Pour chaque blocage de Discord d'au moins --seuil ms (1000 par défaut), l'outil dit ce que l'extension faisait
entre son début et sa fin (à --marge s près, 1 par défaut). Si les blocages tombent pendant des lectures de
l'extension, elle les déclenche probablement ; s'ils arrivent sans aucune lecture, ils viennent de Discord.
Seulement aujourd'hui : les journaux de NVDA n'ont pas de date, celle de la dernière ligne est la date du fichier. NVDA ne
garde que sa session en cours et la précédente : lancer l'outil avant de redémarrer NVDA deux fois.
"""

import datetime
import glob
import json
import os
import re
import sys

DOSSIER_DISCORD = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Discord", "phoenix", "logs")
JOURNAUX_NVDA = [os.path.join(os.environ.get("TEMP", ""), nom) for nom in ("nvda-old.log", "nvda.log")]
# Ligne d'en-tête d'une entrée du journal de NVDA : « INFO - source (11:07:08.664) - MainThread (15080): ».
ENTETE_NVDA = re.compile(r"^(\w+) - (\S+) \((\d\d):(\d\d):(\d\d)\.(\d+)\)")
DEMARRAGE_NVDA = "Starting NVDA version"
LECTURE_LENTE = re.compile(r"discordAppAccess : lecture lente, (\S+), (\d+) ms")


def _argument(nom, defaut):
	if nom in sys.argv:
		rang = sys.argv.index(nom) + 1
		if rang >= len(sys.argv):
			sys.exit("%s attend une valeur" % nom)
		return sys.argv[rang]
	return defaut


def blocagesDeDiscord(jour, seuil):
	"""[(début, fin, durée en s)] en heure locale, blocages pendant l'utilisation d'au moins seuil ms."""
	blocages = []
	for chemin in sorted(glob.glob(os.path.join(DOSSIER_DISCORD, "discord-desktop.log*"))):
		with open(chemin, encoding="utf-8", errors="replace") as f:
			for ligne in f:
				if '"foreground hang"' not in ligne and '"target":"crash"' not in ligne:
					continue
				try:
					entree = json.loads(ligne)
				except ValueError:
					continue
				fin = datetime.datetime.fromisoformat(entree["timestamp"].replace("Z", "+00:00")).astimezone().replace(tzinfo=None)
				if fin.date() != jour:
					continue
				champs = entree.get("fields") or {}
				if entree.get("target") == "crash" and entree.get("message") != "fatal exception":
					continue  # préparation du rapport de plantage, pas un plantage
				if entree.get("target") == "crash":
					blocages.append((fin, fin, 0.0, "PLANTAGE de Discord : %s" % champs.get("crash", "")))
					continue
				duree = float(champs.get("active_ms") or 0)
				if duree < seuil or not champs.get("during_active_use"):
					continue
				blocages.append((fin - datetime.timedelta(milliseconds=duree), fin, duree / 1000, None))
	return sorted(set(blocages))


def evenementsDeNVDA(jour):
	"""[(début, fin, texte)] du jour : lectures lentes, défilements, gels et démarrages de NVDA."""
	return sorted(e for chemin in JOURNAUX_NVDA if os.path.exists(chemin) for e in evenementsDuJournal(chemin)
		if e[1].date() == jour)


def evenementsDuJournal(chemin):
	"""Une heure plus petite que la précédente passe au lendemain ; la dernière ligne est du jour où le fichier a été écrit
	(audit 1.4.2 : nvda-old.log de la veille était daté d'aujourd'hui)."""
	jour, minuits, evenements = datetime.date.fromtimestamp(os.path.getmtime(chemin)), 0, []
	heure, precedente, source = None, None, None
	with open(chemin, encoding="utf-8", errors="replace") as f:
		for ligne in f:
			entete = ENTETE_NVDA.match(ligne)
			if entete:
				h, m, s = (int(x) for x in entete.group(3, 4, 5))
				# Fraction gardée en texte : « 064 » est 64 ms, pas 640 (audit 1.3.4).
				fraction = entete.group(6)
				heure = datetime.datetime.combine(jour, datetime.time(h, m, s, int(fraction[:6].ljust(6, "0"))))
				heure += datetime.timedelta(days=minuits)
				if precedente is not None and heure < precedente - datetime.timedelta(hours=1):
					heure += datetime.timedelta(days=1)
					minuits += 1
				precedente, source = heure, entete.group(2)
				continue
			if heure is None:
				continue
			ligne = ligne.strip()
			lente = LECTURE_LENTE.search(ligne)
			if lente:
				duree = int(lente.group(2)) / 1000
				evenements.append((heure - datetime.timedelta(seconds=duree), heure,
					"lecture %s de l'extension, %.1f s" % (lente.group(1), duree)))
			elif "défilement vers le" in ligne or "début du salon" in ligne:
				evenements.append((heure, heure, ligne.replace("discordAppAccess : ", "extension : ")))
			elif source == "watchdog.waitForFreezeRecovery" and ligne.startswith("Recovered from freeze"):
				duree = float(re.search(r"after ([\d.]+)", ligne).group(1))
				evenements.append((heure - datetime.timedelta(seconds=duree), heure, "NVDA gelé %.1f s" % duree))
			elif ligne.startswith(DEMARRAGE_NVDA):
				evenements.append((heure, heure, "démarrage de NVDA"))
	recul = datetime.timedelta(days=minuits)
	return [(debut - recul, fin - recul, texte) for debut, fin, texte in evenements]


def comparer(blocages, evenements, marge):
	"""Une lecture commencée AVANT le blocage (à la marge près) a pu le déclencher ; commencée pendant, elle
	attendait seulement Discord, déjà bloqué (l'extension en est la victime, pas la cause)."""
	lignes, avant, pendantSeul, sans = [], 0, 0, 0
	for debut, fin, duree, plantage in blocages:
		pendant = [e for e in evenements if e[0] <= fin + marge and e[1] >= debut - marge]
		if plantage:
			lignes.append("%s  %s" % (fin.strftime("%H:%M:%S"), plantage))
		else:
			lectures = [e for e in pendant if e[2].startswith("lecture")]
			if any(e[0] <= debut + marge for e in lectures):
				avant += 1
				verdict = "une lecture de l'extension avait commencé juste avant : cause possible"
			elif lectures:
				pendantSeul += 1
				verdict = "lecture de l'extension commencée pendant le blocage : elle attendait Discord"
			else:
				sans += 1
				verdict = "aucune lecture lente de l'extension"
			lignes.append("%s à %s, Discord bloqué %.1f s : %s" % (
				debut.strftime("%H:%M:%S"), fin.strftime("%H:%M:%S"), duree, verdict))
		for e in pendant:
			lignes.append("    %s à %s  %s" % (e[0].strftime("%H:%M:%S"), e[1].strftime("%H:%M:%S"), e[2]))
	lignes.append("")
	lignes.append("Bilan : %d blocages de Discord ; %d juste après le début d'une lecture de l'extension, "
		"%d avec une lecture commencée pendant, %d sans lecture." % (avant + pendantSeul + sans, avant, pendantSeul, sans))
	lentes = [e for e in evenements if e[2].startswith("lecture")]
	lignes.append("Lectures lentes de l'extension (0,5 s ou plus) : %d." % len(lentes))
	return "\n".join(lignes)


def main():
	jour = datetime.date.today()
	seuil = float(_argument("--seuil", 1000))
	marge = datetime.timedelta(seconds=float(_argument("--marge", 1)))
	depuis = _argument("--depuis", None)
	blocages = blocagesDeDiscord(jour, seuil)
	evenements = evenementsDeNVDA(jour)
	if depuis:
		h, m = (int(x) for x in depuis.split(":"))
		limite = datetime.datetime.combine(jour, datetime.time(h, m))
		blocages = [b for b in blocages if b[1] >= limite]
		evenements = [e for e in evenements if e[1] >= limite]
	print(comparer(blocages, evenements, marge))


if __name__ == "__main__":
	main()

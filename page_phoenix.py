# -*- coding: utf-8 -*-
"""Montre la page que le mode navigation de l'extension lira dans Discord Phoenix, sans NVDA.

Usage : python page_phoenix.py [ARBRE.json] [--champs]
Sans fichier, lit l'arbre de la fenêtre ouverte (arbre_phoenix.py). --champs : rôles et états en plus.
Chaque ligne commence par son rôle entre crochets quand elle en a un, comme NVDA l'annoncera.
"""

import enum
import json
import os
import sys
import types

ICI = os.path.dirname(os.path.abspath(__file__))

Role = enum.Enum("Role", "BUTTON TOGGLEBUTTON SPLITBUTTON LINK EDITABLETEXT COMBOBOX CHECKBOX RADIOBUTTON "
	"TREEVIEWITEM MENUITEM CHECKMENUITEM RADIOMENUITEM SLIDER TAB GRAPHIC SEPARATOR PROGRESSBAR SPINBUTTON "
	"LIST TREEVIEW LISTITEM GROUPING POPUPMENU MENUBAR TOOLBAR TABCONTROL DIALOG STATICTEXT HEADING UNKNOWN "
	"PANE WINDOW DOCUMENT TOOLTIP SCROLLBAR STATUSBAR CALENDAR THUMB DATAGRID DATAITEM HEADER HEADERITEM "
	"TABLE TITLEBAR ARTICLE SWITCH LANDMARK REGION")
State = enum.Enum("State", "FOCUSABLE READONLY UNAVAILABLE PROTECTED CHECKED PRESSED HALFCHECKED EXPANDED "
	"COLLAPSED SELECTED ON HASPOPUP")
IsCurrent = enum.Enum("IsCurrent", "NO YES PAGE")
sys.modules.setdefault("controlTypes", types.SimpleNamespace(Role=Role, State=State, IsCurrent=IsCurrent))
sys.path.insert(0, os.path.join(ICI, "addon", "appModules"))
import _discordPhoenixPage as pagePhoenix  # noqa: E402
import _discordPhoenixReperes as reperes  # noqa: E402
import _discordPhoenixStructure as structure  # noqa: E402

# Numéros des types de contrôle UIA (50000...) -> rôle, comme UIAHandler.UIAControlTypesToNVDARoles.
TYPES = {
	50000: Role.BUTTON, 50001: Role.CALENDAR, 50002: Role.CHECKBOX, 50003: Role.COMBOBOX, 50004: Role.EDITABLETEXT,
	50005: Role.LINK, 50006: Role.GRAPHIC, 50007: Role.LISTITEM, 50008: Role.LIST, 50009: Role.POPUPMENU,
	50010: Role.MENUBAR, 50011: Role.MENUITEM, 50012: Role.PROGRESSBAR, 50013: Role.RADIOBUTTON,
	50014: Role.SCROLLBAR, 50015: Role.SLIDER, 50016: Role.SPINBUTTON, 50017: Role.STATUSBAR, 50018: Role.TABCONTROL,
	50019: Role.TAB, 50020: Role.STATICTEXT, 50021: Role.TOOLBAR, 50022: Role.TOOLTIP, 50023: Role.TREEVIEW,
	50024: Role.TREEVIEWITEM, 50025: Role.UNKNOWN, 50026: Role.GROUPING, 50027: Role.THUMB, 50028: Role.DATAGRID,
	50029: Role.DATAITEM, 50030: Role.DOCUMENT, 50031: Role.SPLITBUTTON, 50032: Role.WINDOW, 50033: Role.PANE,
	50034: Role.HEADER, 50035: Role.HEADERITEM, 50036: Role.TABLE, 50037: Role.TITLEBAR, 50038: Role.SEPARATOR,
}


def noeud(d):
	role = TYPES.get(d.get("type"), Role.UNKNOWN)
	if role == Role.COMBOBOX and d.get("texteModifiable"):
		role = Role.EDITABLETEXT
	role, etats = structure.roleEtEtatsDeBascule(
		role, d.get("bascule"), d.get("deplie"), bool((d.get("nom") or "").strip())
	)
	if d.get("actif") is False:
		etats.add(State.UNAVAILABLE)
	if d.get("choisi"):
		etats.add(structure.etatChoisi(role))
	rid = tuple(d.get("rid") or ()) or None
	return pagePhoenix.Noeud(role, d.get("nom"), d.get("classe"), bool(d.get("focalisable")), etats,
		d.get("valeur") or None, [noeud(e) for e in d.get("enfants") or []], rid=rid, niveau=d.get("niveau"),
		roleWeb=d.get("ariaRole") if role == Role.GROUPING else None,
		courant=role == Role.LINK and structure.estCourant(d.get("aria")))


def lireJson(chemin=None):
	"""Le relevé tel quel (dictionnaires) : celui du fichier, ou celui de la fenêtre ouverte."""
	if chemin is None:
		import arbre_phoenix
		return arbre_phoenix.lire()
	with open(chemin, encoding="utf-8-sig") as f:
		return json.load(f)


def lireArbre(chemin=None):
	return noeud(lireJson(chemin))


def montrer(page, champs=False):
	return reperes.decrirePage(page, champs)


if __name__ == "__main__":
	arguments = [a for a in sys.argv[1:] if not a.startswith("--")]
	page = pagePhoenix.construirePage(lireArbre(arguments[0] if arguments else None))
	sys.stdout.reconfigure(encoding="utf-8")
	print(montrer(page, "--champs" in sys.argv))
	print("\n%d lignes, %d caractères, %d éléments" % (len(page.debutsDeLigne), len(page.texte), len(page.fiches)))

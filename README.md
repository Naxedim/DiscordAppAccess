# Discord App Access

An NVDA add-on that makes the Discord desktop app easier to use with a screen reader.
It works in every Discord language: it relies on the structure of the app, never on its texts.
Its own messages are translated into the 30 languages of Discord.

*Français plus bas.*

## Features

- Context menus (Applications key on a person, a channel or a message) are read in full,
  including the parts Discord leaves out of the option name.
- On the user volume slider, left and right arrows change the volume, up and down arrows move to the
  next menu option. When Discord drops the focus on the page while a menu is still open, the focus goes back
  to the menu.
- The camera, screen share and activity buttons say what they do (Discord gives them no name).
- The server list switches to focus mode automatically: one server per line.
- Update check: once a day, the add-on looks for a newer release on GitHub and asks before installing it.
  The dialog offers Install now, Tomorrow (also Escape) or Remind me in 7 days, in the 30 languages of Discord.
  This check is off when the add-on was installed from the NVDA Add-on Store, which handles updates itself.
- Works alongside the Discord Message Hotkeys add-on: NVDA loads only one Discord module, so this add-on
  puts its own first and builds on the other one, and both keep working.

## Keys (in Discord)

| Key | Action |
| --- | --- |
| NVDA+alt+m | Return to the last menu option |
| NVDA+alt+r | Write a report about the current element and menu (to report a bug) |

A manual update check can be assigned a key in NVDA's Input gestures, category Discord.

Reports are written to `%APPDATA%\nvda\discordAppAccess-reports`. They may contain names of people
and servers: read them before sharing.

## Installation

Download the `.nvda-addon` file from the [latest release](https://github.com/Naxedim/DiscordAppAccess/releases/latest)
and open it. If you used the earlier add-on named `discordAccess`, remove it first.

## Development

- Sources: `extension/`. Tests: `python test_discord.py`.
- Translations: `traductions.py` writes `extension/locale` (`python traductions.py --verifier` checks them).
- Build: the `.po` files are compiled into `.mo` files in the `.nvda-addon` package.

License: GNU GPL v2 (see `LICENSE`).

---

# Discord App Access (français)

Extension NVDA qui rend l'application Discord plus facile à utiliser avec un lecteur d'écran, dans toutes les
langues de Discord.

- Menus contextuels (touche Applications sur une personne, un salon, un message) lus en entier.
- Volume d'un utilisateur : gauche et droite règlent, haut et bas passent à l'option suivante du menu.
- Boutons caméra, partage d'écran et activité nommés.
- Liste des serveurs en mode formulaire automatique : une ligne par serveur.
- Recherche de mise à jour sur GitHub une fois par jour, avec une question avant toute installation :
  Installer maintenant, Demain (aussi Échap) ou Me le rappeler dans 7 jours
  (pas quand l'extension vient de l'Add-on Store, qui gère lui-même les mises à jour).
- NVDA+alt+m : revenir à la dernière option du menu. NVDA+alt+r : écrire un rapport.
- Fonctionne avec l'extension Discord Message Hotkeys.

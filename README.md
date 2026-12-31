# Discord App Access

An NVDA add-on that makes both Discord desktop apps easier to use with a screen reader:

- the **new app**, written in Rust (Discord calls it Phoenix; it can be chosen in Settings > Phoenix),
- the **older app** (built on Chromium), still used by most people.

It works in every Discord language: it relies on the structure of the apps, never on their texts.
Its own messages are translated into the 30 languages of Discord.

*Français plus bas.*

## Two ways to use the new Discord app: NVDA+alt+n

In the new app, **NVDA+alt+n** switches at any time between:

- **the add-on's way** (default): browse mode, with everything described below;
- **Discord's own way**: the add-on makes no page; you move with Discord's own keys (Tab, arrows, F6) and all
  of Discord's shortcuts reach it (Q, R, E on a message...).

NVDA says which one is on, and the choice is kept after a restart. The same choice is in NVDA's settings,
category Discord App Access: "Use browse mode in the new Discord app". The older app is already a web page: it
always keeps browse mode, and NVDA+space is enough to use Discord's own keys there.

## New app (Phoenix)

The new app no longer gives NVDA a web page: without this add-on, there is no browse mode at all.
The add-on builds one, modelled on Discord in a web browser (same headings, regions, lists and roles).

- Browse mode, as on a web page and in the older app: the arrows read the window, quick navigation keys work
  (H for each message, D for regions, B, K, E, F, I...), NVDA+F7 lists the elements, Enter activates,
  Shift with the arrows selects text, NVDA+F5 reads everything again.
- The page follows Discord without delay: when you switch channels (Discord changes the window title, the add-on
  reads the page again within a second) and when new messages arrive.
- Each message is a list item with an article; its header (author and time) is a level 3 heading, read as text,
  as in the browser. Lines such as "someone used /me" above an app message are not read.
- The inbox, settings, Soundboard and screen share are dialogs with the headings of the web page.
- Microphone and sound are switches (X key), as in the older app; Ctrl+Shift+M and Ctrl+Shift+D say what changed.
- Applications key (and Shift+F10): the menu of the element you are on (the new app opens the menu of the
  element under the mouse). In menus, the arrows no longer get stuck on checkboxes; left arrow in a submenu goes
  back to the option that opened it.
- Spelling: the new app does not tell NVDA which words are misspelled, so the add-on uses the Windows spell
  checker (the one Edge and Word use), in your NVDA language, or your Windows language if NVDA's has no
  dictionary, or in the language you choose in the settings. In the message field: NVDA's spelling error sound when you type a misspelled word, NVDA+alt+f
  lists the errors, and the Applications key on a misspelled word opens a menu with the corrections, Ignore,
  Add to dictionary and Discord's own menu.
- The camera, screen share and activity buttons say what they do.
- Older messages: reaching the first messages of a channel loads older ones, and going back down brings the
  recent messages back. Once you have scrolled up, a "Go to recent messages" button follows the last loaded
  message (the new app has none), and Ctrl+End in the message list does the same: Discord scrolls down to the
  most recent messages and the cursor goes to the last one. Elsewhere, Ctrl+End stays NVDA's key.
- Ping: in a voice channel, it is read in the bottom panel, after the "Voice Details" button, and NVDA+alt+p says it
  directly. Press NVDA+alt+p twice for the average and last latency and the packet loss (the add-on opens the voice
  details window, reads it and closes it).
- Following a conversation from the message field: NVDA says who is typing, as in the older app (NVDA+alt+e on demand);
  it can read new messages as they arrive (off by default, NVDA+alt+a; your own messages are not read back to you);
  the settings choose how they are announced (author and text, author only, a sound), how many at once, where long ones
  are cut, and when the time of a message is said;
  NVDA+alt+i reads the last message, then the previous ones, and NVDA+alt+o goes back towards the last one.

## Older app

- Context menus (Applications key on a person, a channel or a message) are read in full,
  including the parts Discord leaves out of the option name.
- On the user volume slider, left and right arrows change the volume, up and down arrows move to the
  next menu option. When Discord drops the focus on the page while a menu is still open, the focus goes back
  to the menu.
- The camera, screen share and activity buttons say what they do (Discord gives them no name).
- The server list switches to focus mode automatically: one server per line.

## Both apps

- Update check: each time NVDA starts and every 3 hours, the add-on looks for a newer release on GitHub and asks
  before installing it. The dialog offers Install now, Tomorrow (also Escape), Remind me in 3 days or in 7 days, in the
  30 languages of Discord. Two buttons in the settings look for a stable update or a pre-release at once.
  This check is off when the add-on was installed from the NVDA Add-on Store, which handles updates itself.
  In NVDA's settings, "Also offer pre-release versions" (off by default) offers the test versions published on
  GitHub too; the question then says it is a pre-release. Pre-releases are less tested and may have more bugs
  than stable versions.
- Works alongside the Discord Message Hotkeys add-on: NVDA loads only one Discord module, so this add-on
  puts its own first and builds on the other one, and both keep working.

## What the add-on does on your behalf

The new app gives NVDA no way to do some things (no scroll pattern, no usable value pattern, no event for a
window it opens). In these cases only, the add-on acts as a user would, inside Discord's window:

- **Mouse wheel**: to load older messages when you reach the top of a channel, to bring the recent ones back,
  to load the rest of a friends, direct messages or members list, and to scroll an item of a list into view
  before its menu opens. The wheel message is posted to Discord's window: the mouse pointer does not move.
- **Right click**: the Applications key and Shift+F10 open the menu of the element you are on by a right click
  at its place (the new app opens the menu of the element under the mouse).
- **Keys**: replacing a misspelled word types the correction (the value pattern of the message field changes
  nothing, and selecting text through UI Automation is ignored). These keys are messages posted to Discord's
  window, not real key presses: they arrive in order, keys you are holding do not mix with them, and NVDA does
  not see them. Enter is sent to open a server or a direct message, a button with a menu, or a window; Escape is
  sent after the focus is put back in a dialog so that Discord closes it.

Wherever the new app offers a UI Automation pattern (Invoke, Select, ExpandCollapse), the add-on uses it
instead and sends nothing. In the older app, the add-on only passes your own keys on to Discord.

Network: the only connections go to the GitHub releases of this add-on: the update check, each time NVDA starts and then
every 3 hours, and the download of an update you accepted (none when it was installed from the Add-on Store). Nothing is collected or sent anywhere; reports stay on your computer.

Discord Message Hotkeys: NVDA loads only one module per application, from the first folder of its list of app
module folders, and that order depends on add-on names. This add-on always puts its own folder first; when
Discord Message Hotkeys is installed, this add-on's Discord module is built on that one, whose keys keep working
unchanged. No other application and no other add-on is affected.

## Keys (in Discord)

| Key | Action |
| --- | --- |
| NVDA+alt+n | New app: switch between the add-on's way (browse mode) and Discord's own way |
| NVDA+alt+r | Write an anonymous report about the current element (to report a bug), in both apps |
| NVDA+alt+m | Older app: return to the last menu option |
| Ctrl+Shift+M, Ctrl+Shift+D | New app: Discord's own keys (microphone, sound); NVDA says what changed |
| Applications, Shift+F10 | New app: menu of the element you are on; on a misspelled word, the corrections |
| NVDA+alt+f | List the spelling errors of the message field |
| NVDA+alt+p | New app, in a voice channel: say the ping of the connection; pressed twice, also the average and the packet loss |
| NVDA+alt+i, NVDA+alt+o | New app: read the last message, then the previous ones; go back towards the last one (the focus and the cursor do not move) |
| NVDA+alt+a | New app: turn the automatic reading of new messages on or off |
| NVDA+alt+e | New app: say who is typing |
| Ctrl+End | New app, in the message list: go to the last message, also after scrolling up |
| Ctrl+6 | New app, keyboards where this key gives « - » (French AZERTY): opens the 6th item of the server list, which the new app does not do itself |

The add-on's own keys (NVDA+alt+...) can be changed in NVDA's Input gestures, category Discord: open it
while Discord has the focus. A manual update check can be assigned a key there too (unless the add-on
comes from the Add-on Store, which updates it itself).

### What a report contains

Reports (NVDA+alt+r) are written to `%APPDATA%\nvda\discordAppAccess-reports` and are anonymous. Before the file is
saved, everything that comes from Discord (names of people, servers and channels, messages, links, identifiers) is
masked: each word becomes a number (`m1`, `m2`...), each figure becomes `0`, each emoji or symbol `*`, and the middle
of a long text is left out. Neither the words nor their length can be recovered from it. What stays is what helps to
fix a problem: the type and state of each element, and the same number for the same word. The focus trace
(`trace.txt`, same folder) is masked in the same way.

NVDA's own log is not part of the add-on and is not masked: at its debug and input/output levels, NVDA writes
everything it says, names and messages included. Read it before you share it.

## Installation

Download the `.nvda-addon` file from the [latest release](https://github.com/Naxedim/DiscordAppAccess/releases/latest)
and open it.

Questions, ideas and feedback are welcome in the [discussions](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Documentation

The user guide, in the 30 languages of Discord, opens from the Help button of NVDA's add-on manager. Its
sources are `docs/LANGUAGE.md`; `python documentation.py` writes `addon/doc/LANGUAGE/readme.html`, and
`python documentation.py --verifier` checks every language against the English guide (same structure, keys,
links).

## Development

Sources: `addon/appModules/`. Each file has one role; its first lines say what it does.

- `discord.py`: the Discord module of NVDA; it hands each element to the part of its app.
- `_discordCommun.py`: what both apps share (trace, report folder, messages posted to a window).
- `_discordAncien.py`: the older app.
- New app (window class `Zed::Window`):
  - `_discordPhoenix.py`: the app module part (events, keys, choice of object classes);
  - `_discordPhoenixObjets.py`: NVDA objects fixed for the new app (unnamed buttons, dialogs, switches, menus);
  - `_discordPhoenixAncres.py`: anchors on channels and servers (experimental, off by default),
  - `_discordPhoenixEcriture.py` and `_discordPhoenixCorrecteur.py`: message field, Windows spell checker,
    where to right click;
  - `_discordPhoenixVoixEtServeurs.py`: ping (NVDA+alt+p) and opening a server (Ctrl+6);
  - `_discordPhoenixRapport.py`: the NVDA+alt+r report.
- New app, browse mode (`_discordPhoenixDocument.py` assembles the pieces):
  - `_discordPhoenixLecture.py`: reads the window through UI Automation (whole tree, light probe);
  - `_discordPhoenixStructure.py`: what a page is made of (Noeud, Fiche, Page);
  - `_discordPhoenixPage.py`: writing rules, from the tree to the page (pure Python, tested without NVDA);
  - `_discordPhoenixReperes.py`: what is looked up in the page (message list, servers, quick navigation);
  - `_discordPhoenixZones.py`: the tree split into zones, so that only what changed is read again;
  - `_discordPhoenixSurveillance.py`: when to read again (timer, keys, channel or name changes);
  - `_discordPhoenixDefilement.py`: lists that load while scrolling (older messages, members);
  - `_discordPhoenixActions.py`: Enter, Escape and focus where the new app does not behave like a web page;
  - `_discordPhoenixConversation.py`: new messages, last messages and who is typing, said without moving;
  - `_discordPhoenixTexte.py`: the text NVDA reads (offsets, quick navigation items).
- `_discordReglages.py`: the settings of the new app (browse mode, new messages, who is typing).

To add a feature, put it in the file of its role, or in a new file named after its role; keys (`@script`,
`__gestures`) stay in the class NVDA reads them from (`_discordPhoenix.py`, `_discordPhoenixDocument.py`).

- Tests: `python test_discord.py` (older app, module order, report) and `python test_phoenix.py` (new app).
- Look at the page of the open new app without NVDA: `python page_phoenix.py` (`arbre_phoenix.py` reads the window).
- The tests and these tools use two files of a toolbox kept in another folder (`boite a outils/nvda`): the package
  builder and the UI Automation reader.
- Translations: `traductions.py` writes `addon/locale` (`python traductions.py --verifier` checks them).
- Build: the `.po` files are compiled into `.mo` files in the `.nvda-addon` package.

License: GNU GPL v2 (see `LICENSE`).

---

# Discord App Access (français)

Extension NVDA qui rend les deux applications Discord pour ordinateur plus faciles à utiliser avec un lecteur
d'écran, dans toutes les langues de Discord : la **nouvelle**, écrite en Rust (Phoenix, à choisir dans
Paramètres > Phoenix), et l'**ancienne**.

**Deux façons d'utiliser le nouveau Discord : NVDA+alt+n.** Dans la nouvelle application, ce raccourci
passe à tout moment de l'une à l'autre :
- **la façon de l'extension** (par défaut) : le mode navigation, avec tout ce qui est décrit plus bas ;
- **la façon propre à Discord** : l'extension ne fait aucune page ; on se déplace avec les touches de Discord
  (Tab, flèches, F6) et tous les raccourcis de Discord lui arrivent (Q, R, E sur un message...).

NVDA dit laquelle est active, et le choix est gardé après un redémarrage. Le même choix se trouve dans les
paramètres de NVDA, catégorie Discord App Access : « Utiliser le mode navigation dans la nouvelle application
Discord ». L'ancienne application est déjà une page web : elle garde toujours le mode navigation, et NVDA+espace y
suffit pour se servir des touches de Discord.

Nouvelle application (Phoenix) :
- Mode navigation comme sur une page web et dans l'ancienne application : flèches, touches de navigation rapide
  (H pour chaque message, D pour les régions, B, K, E, F, I...), NVDA+F7, Entrée, Maj + flèches pour
  sélectionner du texte, NVDA+F5 pour tout relire.
- La page suit Discord sans attendre : au changement de salon et à l'arrivée de nouveaux messages.
- Messages, titres et régions comme dans Discord ouvert dans un navigateur ; la boîte de réception, les
  paramètres, la Soundboard et le partage d'écran sont des boîtes de dialogue.
- Micro et son sont des interrupteurs (touche X) ; Ctrl+Maj+M et Ctrl+Maj+D disent ce qui a changé.
- Touche Applications (et Maj+F10) : le menu de l'élément où l'on se trouve ; les flèches ne restent plus
  bloquées sur les cases des menus.
- Orthographe : la nouvelle application ne dit pas à NVDA quels mots sont faux ; l'extension se sert du
  correcteur de Windows (celui d'Edge et de Word), dans la langue de NVDA, ou celle de Windows si NVDA est dans
  une langue sans dictionnaire, ou dans la langue choisie dans les paramètres. Dans la zone d'écriture : le son des fautes de NVDA quand vous tapez un mot faux,
  NVDA+alt+f énumère les fautes, et la touche Applications sur un mot faux ouvre un menu avec les corrections,
  Ignorer, Ajouter au dictionnaire et le menu de Discord.
- Boutons caméra, partage d'écran et activité nommés.
- Anciens messages : arriver aux premiers messages d'un salon charge les plus anciens, redescendre ramène les
  récents. Une fois remonté, un bouton « Aller aux messages récents » suit le dernier message chargé (la
  nouvelle application n'en a pas), et Ctrl+Fin dans la liste des messages fait de même : Discord descend
  jusqu'aux messages récents et le curseur va sur le dernier. Ailleurs, Ctrl+Fin reste la touche de NVDA.
- Ping : en vocal, il se lit dans le panneau du bas, après le bouton « Détails de la voix », et NVDA+alt+p le dit
  directement. Deux appuis sur NVDA+alt+p donnent la latence moyenne, la dernière latence et la perte de paquets
  (l'extension ouvre la fenêtre des détails de la voix, la lit et la referme).
- Suivre une conversation depuis la zone de message : NVDA dit qui est en train d'écrire, comme dans l'ancienne
  application (NVDA+alt+e à la demande) ; il peut lire les nouveaux messages dès qu'ils arrivent (désactivé par défaut,
  NVDA+alt+a ; vos propres messages ne vous sont pas relus ; les paramètres règlent l'annonce, le nombre, la longueur et
  l'heure des messages) ; NVDA+alt+i lit le dernier message, puis les précédents, et
  NVDA+alt+o revient vers le dernier.

Ancienne application :
- Menus contextuels (touche Applications sur une personne, un salon, un message) lus en entier.
- Volume d'un utilisateur : gauche et droite règlent, haut et bas passent à l'option suivante du menu.
- Boutons caméra, partage d'écran et activité nommés.
- Liste des serveurs en mode formulaire automatique : une ligne par serveur.
- NVDA+alt+m : revenir à la dernière option du menu.

Les deux applications :
- NVDA+alt+r : écrire un rapport sur l'élément en cours.
- Recherche de mise à jour sur GitHub à chaque démarrage de NVDA et toutes les 3 heures, avec une question avant toute
  installation : Installer maintenant, Demain (aussi Échap), Me le rappeler dans 3 jours ou dans 7 jours
  (pas quand l'extension vient de l'Add-on Store, qui gère lui-même les mises à jour). Dans les paramètres de
  NVDA, « Proposer aussi les préversions » (désactivée par défaut) propose aussi les versions d'essai publiées
  sur GitHub ; la question dit alors qu'il s'agit d'une préversion. Les préversions sont moins testées et
  peuvent avoir plus de bugs que les versions stables.
- Fonctionne avec l'extension Discord Message Hotkeys.

Ce que l'extension fait à votre place (nouvelle application seulement) : celle-ci ne donne à NVDA aucun autre
moyen pour certaines actions. Dans ces cas-là seulement, l'extension agit comme un utilisateur, dans la fenêtre
de Discord :
- **Molette de la souris** : charger les anciens messages en haut d'un salon, revenir aux récents, charger la
  suite des listes d'amis, de messages privés et de membres, rendre visible un élément d'une liste avant
  d'ouvrir son menu. La molette est un message envoyé à la fenêtre de Discord : le pointeur ne bouge pas.
- **Clic droit** : la touche Applications et Maj+F10 ouvrent le menu de l'élément où l'on se trouve par un
  clic droit à sa place (la nouvelle application ouvre le menu de l'élément sous la souris).
- **Touches** : remplacer un mot faux tape la correction, par des messages envoyés à la fenêtre de Discord et
  non de vraies touches : ils arrivent dans l'ordre, les touches que vous tenez ne s'y mêlent pas et NVDA ne
  les entend pas ; Entrée est envoyée pour ouvrir un serveur ou un
  message privé, un bouton à menu ou une fenêtre ; Échap est envoyée après avoir remis le focus dans une boîte
  de dialogue, pour que Discord la ferme.

Partout où la nouvelle application offre un moyen d'UI Automation (Invoke, Select, ExpandCollapse),
l'extension s'en sert et n'envoie rien. Dans l'ancienne application, l'extension ne fait que transmettre vos
propres touches à Discord.

Réseau : les seules connexions vont aux publications GitHub de cette extension : la recherche de mise à jour, à chaque
démarrage de NVDA puis toutes les 3 heures, et le téléchargement d'une mise à jour que vous acceptez (aucune quand elle
vient de l'Add-on Store). Rien n'est collecté ni envoyé ; les rapports restent sur
votre ordinateur.

Discord Message Hotkeys : NVDA ne charge qu'un module par application, celui du premier dossier de sa liste.
Cet ordre dépend du nom des extensions : celle-ci met toujours son dossier en tête ; quand Discord Message
Hotkeys est installée, le module Discord de Discord App Access est construit sur le sien, et ses touches
marchent sans changement. Aucune autre application ni aucune autre extension n'est touchée.

Questions, idées et avis sont les bienvenus dans les [discussions](https://github.com/Naxedim/DiscordAppAccess/discussions).

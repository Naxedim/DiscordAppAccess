# Discord App Access

Discord App Access is an NVDA add-on that makes both Discord desktop apps easier to use with a screen reader:

- the **new app**, written in Rust (Discord calls it Phoenix; it can be chosen in Settings > Phoenix);
- the **older app**, built on Chromium.

It works in every Discord language: it relies on the structure of the apps, never on their texts. Its own messages and this guide are available in the 30 languages of Discord.

## Installation

1. Download the `.nvda-addon` file from the [latest release](https://github.com/Naxedim/DiscordAppAccess/releases/latest), or install the add-on from the NVDA Add-on Store.
2. Open the file and confirm: NVDA installs the add-on and asks to restart.
3. If you used the earlier add-on named "Discord Phoenix Access" or "discordAccess", remove it: Discord App Access does everything they did.

The add-on needs NVDA 2025.1 or later.

## New app (Phoenix)

The new app gives NVDA no web page: without this add-on, there is no browse mode at all. The add-on builds one, modelled on Discord in a web browser, with the same headings, regions, lists and roles.

### Reading the window

- Browse mode works as on a web page: the arrows read the window, quick navigation keys work (H for each message, D for regions, B for buttons, K for links, E for edit fields, F for form fields, I for list items), NVDA+F7 lists the elements, Enter activates, Shift with the arrows selects text.
- NVDA+F5 reads the whole window again.
- The page follows Discord: when you switch channels and when new messages arrive, without you doing anything.
- Each message is a list item; its header (author and time) is a level 3 heading. A message that follows another one from the same person starts with its time.
- The inbox, the settings, the Soundboard and screen sharing are dialogs, with the headings of the web page.
- Enter on a server or a direct message opens it; Enter on a channel category folds or unfolds it.
- Escape closes the dialog you are in, even when Discord left its focus elsewhere. In the message field, Escape goes back to browse mode.

### Messages

- When you reach the first messages of a channel, older ones are loaded.
- Once you have scrolled up, a "Go to recent messages" button follows the last loaded message, and Ctrl+End in the message list does the same: Discord goes back down to the most recent messages and the cursor goes to the last one. Elsewhere, Ctrl+End stays NVDA's key.
- Friends, direct messages and members lists load the rest of their items when you reach their end.

### Writing and spelling

The new app does not tell NVDA which words are misspelled. The add-on uses the Windows spell checker (the one Edge and Word use), in your NVDA language, or your Windows language if NVDA's has no dictionary.

- In the message field, NVDA plays its spelling error sound when you type a misspelled word, and reads errors as it does in a browser.
- NVDA+alt+f lists the spelling errors of the field.
- The Applications key on a misspelled word opens a menu: the corrections, Ignore, Add to dictionary and Discord's own menu.

### Menus and switches

- The Applications key and Shift+F10 open the menu of the element you are on (the new app opens the menu of the element under the mouse).
- In menus, the arrows no longer get stuck on checkboxes; the left arrow in a submenu goes back to the option that opened it.
- Microphone and sound are switches (X key). Ctrl+Shift+M and Ctrl+Shift+D, Discord's own keys, say what changed.
- The camera, screen share and activity buttons say what they do.

### Voice

- In a voice channel, NVDA+alt+p says the average latency, the last latency and the packet loss. The add-on opens the voice details window, reads it and closes it.

### Servers

- Ctrl+6 opens the 6th item of the server list on keyboards where this key gives "-" (French AZERTY): the new app does not do it itself.

## Older app

- Context menus (Applications key on a person, a channel or a message) are read in full, including the parts Discord leaves out of the option name; an option that opens a submenu says so.
- On the user volume slider, left and right arrows change the volume, up and down arrows move to the other options of the menu.
- When Discord drops the focus on the page while a menu is still open, the focus goes back to the last option. NVDA+alt+m does it by hand.
- The server list switches to focus mode by itself: one server per line.
- The camera, screen share and activity buttons say what they do.

## Keys

All these keys work only in Discord. They can be changed in NVDA's Input gestures, category Discord.

| Key | Action |
| --- | --- |
| NVDA+F5 | New app: read the whole window again |
| NVDA+F7 | New app: list of elements (headings, links, buttons...) |
| Escape | New app: close the dialog you are in; in the message field, back to browse mode |
| Ctrl+End | New app, in the message list after scrolling up: back to the most recent messages |
| Applications, Shift+F10 | New app: menu of the element you are on; on a misspelled word, the corrections |
| NVDA+alt+f | List the spelling errors of the message field |
| NVDA+alt+p | New app, in a voice channel: say the ping of the connection |
| Ctrl+Shift+M, Ctrl+Shift+D | New app: Discord's own keys for microphone and sound; NVDA says what changed |
| Ctrl+6 | New app, keyboards where this key gives "-": open the 6th item of the server list |
| NVDA+alt+m | Older app: back to the last menu option |
| NVDA+alt+r | Write a report about the current element, in both apps |

## Updates

Once a day, the add-on looks for a newer version on GitHub and asks before installing it: Install now, Tomorrow (also Escape) or Remind me in 7 days. This check is off when the add-on was installed from the NVDA Add-on Store, which handles updates itself. A key for a manual check can be assigned in NVDA's Input gestures, category Discord.

## What the add-on does on your behalf

The new app gives NVDA no way to do some things. In these cases only, the add-on acts as a user would, inside Discord's window:

- **Mouse wheel**: to load older messages, to bring the recent ones back, to load the rest of a list, and to bring an item of a list into view before its menu opens. The wheel is a message sent to Discord's window: the mouse pointer does not move.
- **Right click**: the Applications key and Shift+F10 open the menu of the element you are on by a right click at its place.
- **Keys**: replacing a misspelled word types the correction, through messages sent to Discord's window, not real key presses. Enter is sent to open a server, a direct message, a button with a menu or a window; Escape is sent after the focus is put back in a dialog, so that Discord closes it.

Wherever the new app offers a UI Automation way to act, the add-on uses it and sends nothing. In the older app, the add-on only passes your own keys on to Discord.

## Privacy and network

The only connection is the daily update check to the GitHub releases of this add-on (none when it was installed from the Add-on Store). Nothing is collected or sent anywhere.

## Reporting a problem

1. Go to the element where the problem happens and press NVDA+alt+r: the add-on writes a report and says "Discord report saved".
2. Reports are in the folder `%APPDATA%\nvda\discordAppAccess-reports`. They may contain names of people, servers and channels: read them before sharing.
3. Open an issue on [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) with the report and what you did.

## Other add-ons

Discord App Access works alongside the Discord Message Hotkeys add-on: NVDA loads only one module for Discord, so this add-on puts its own first and builds on the other one, whose keys keep working. No other application and no other add-on is affected.

## License

GNU General Public License version 2. Author: Naxedim.

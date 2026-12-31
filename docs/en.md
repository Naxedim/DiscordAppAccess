# Discord App Access

Makes both Discord desktop apps usable with NVDA: the new app (Phoenix) and the older one. Works in every Discord language. Requires NVDA 2025.1 or later.

## Two ways to use Discord

In the new app, press NVDA+alt+n to switch between the two, at any time; NVDA says which one is on. The choice is kept after NVDA restarts.

- The add-on's way (on by default): browse mode, as on a web page, with all the improvements below.
- Discord's own way: no page from the add-on. You move with Discord's own keys (Tab, arrows, F6), and all of Discord's shortcuts reach it, such as Q, R or E on a message.

The same choice is in NVDA's settings, Discord App Access category: "Use browse mode in the new Discord app". The older app is already a web page: it always keeps browse mode, and NVDA+space is enough to use Discord's own keys there.

## Keys

These keys work only in Discord. Those that start with NVDA+alt can be changed: while in Discord, open the NVDA menu, Preferences, Input gestures, category Discord.

- NVDA+F5: read the whole window again (new app).
- NVDA+F7: list of headings, links, buttons and other elements (new app).
- Escape: close the dialog you are in; in the message field, back to browse mode.
- Ctrl+End: in the message list, go to the last message.
- Applications or Shift+F10: menu of the element you are on; on a misspelled word, the corrections.
- NVDA+alt+f: list the spelling errors of the message field.
- NVDA+alt+p: in a voice channel, say the ping; pressed twice, also the average and the packet loss (new app).
- NVDA+alt+i: read the last message, then the previous ones; NVDA+alt+o goes back towards the last one. You stay where you are, even in the middle of a sentence (new app).
- NVDA+alt+a: read new messages automatically, or stop doing so (new app).
- NVDA+alt+e: say who is typing (new app).
- NVDA+alt+v: put an anchor on the channel or server you are on, or remove it; NVDA+alt+d: list of the anchors; NVDA+alt+q and NVDA+alt+w: previous and next anchor (new app, experimental, turned off by default).
- Ctrl+Shift+M and Ctrl+Shift+D: Discord's keys for microphone and sound; NVDA says what changed.
- Ctrl+6: open the 6th server, on keyboards where this key gives "-" (French AZERTY).
- NVDA+alt+m: back to the last menu option (older app).
- NVDA+alt+r: save an anonymous report about the current element.
- NVDA+alt+n: switch between the add-on's way and Discord's own way, browse mode on or off (new app).

## Settings

In NVDA's settings, the Discord App Access category has twelve options and two buttons:

- Use browse mode in the new Discord app (on by default). When it is off, the add-on makes no page: you use Discord's own keyboard access (Tab, arrows, F6), and all of Discord's keys reach it, such as Q, R or E on a message. NVDA+alt+n does the same. The older app does not change.
- Focus when a channel opens (In the message field by default): in both apps. In a channel where you cannot write, the first choice reads the last message.
- Read new messages of the open channel automatically (off by default): NVDA says the author and the text of each message that arrives, while you stay in the message field. In a very active channel, it speaks often. NVDA+alt+a does the same.
- Announce new messages as (Author and text by default): the author and the text, the author only, or a short sound only.
- Maximum number of new messages read at once (5 by default, from 1 to 20): when more arrive together, NVDA says how many, then reads only the last ones.
- Length of new messages (Whole message by default): NVDA stops long messages after 100, 200, 500 or 1000 characters and says that the message was cut. NVDA+alt+i always reads the whole message.
- Message time (When reading messages again by default): never said, said with NVDA+alt+i and NVDA+alt+o, or always said, also when a message arrives.
- Report who is typing in the open conversation (on by default), as in the older app.
- Spell checker language (Automatic by default, the language of NVDA): one of the languages Windows has a dictionary for.
- Use anchors on channels and servers (experimental, off by default): new app only. An anchor marks a channel or a server so that you find it again quickly. In the list (NVDA+alt+d), Enter opens the anchor, even on another server, and Delete removes it. The list is a tree: each server, with its channels under it. NVDA+alt+q and NVDA+alt+w only move the focus, between the anchors of the open server. A voice channel is never joined: the focus goes to it, and you press Enter. Anchors are saved on your computer only.
- Check for updates on GitHub automatically (not shown when the add-on comes from the Add-on Store).
- Also offer pre-release versions (off by default; not shown when the add-on comes from the Add-on Store). Pre-releases are test versions published on GitHub before the official one. They are less tested and may have more bugs than stable versions.
- Check for a stable update, and Check for a pre-release: two buttons that look on GitHub at once (not shown when the add-on comes from the Add-on Store).

## New app

- Discord's own keyboard access works: F6 moves between its areas, Tab between elements. The add-on adds browse mode on top, as with the older app.
- In Discord's windows (pinned messages, inbox), the message under the NVDA cursor is hovered, so buttons that only appear under the mouse, such as "Jump", can be reached. Discord must be in the foreground.
- Browse mode works as on a web page: arrows, quick navigation keys (H for messages, D for regions, B for buttons, K for links, E for edit fields, I for list items), Enter to activate.
- The page follows Discord by itself: new messages, channel changes.
- When you change channel, the focus goes to the message field; where you cannot write, the cursor goes to the last message.
- Older messages load when you reach the top of a channel; long lists (friends, members) load as you reach their end.
- Enter on a server or a direct message opens it; on a channel category, folds or unfolds it.
- Misspelled words play NVDA's error sound as you type.
- Microphone and sound are switches: press X to reach them.
- Comma and Shift+comma jump to the end or start of a list or message.
- If Discord freezes, NVDA says so instead of freezing with it.

## Older app

- Context menus are read in full; on the user volume slider, left and right change the volume, up and down move through the menu.
- The server list switches to focus mode by itself.
- When you change channel, the focus goes to the message field, not to the member list, and browse mode stays on: press Enter to write.

## Updates

Each time NVDA starts, then every 3 hours, the add-on checks GitHub for a new version and asks before installing it: now, tomorrow, in 3 days or in 7 days. Closing the question puts it off for one day. With "Also offer pre-release versions" checked, it offers test versions too, and says so in its question. Pre-releases are less tested and may have more bugs than stable versions. There is no check when it was installed from the Add-on Store: the Store updates it.

## Reporting a problem

Press NVDA+alt+r on the element where the problem happens. The report is saved in `%APPDATA%\nvda\discordAppAccess-reports`. It is anonymous: names of people, servers and channels, messages and numbers are replaced by neutral codes (m1, m2, 0) before the file is saved. Send it with a description on [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Questions, ideas and feedback are welcome in the [discussions](https://github.com/Naxedim/DiscordAppAccess/discussions).

## License

GNU General Public License version 2. Author: Naxedim.

## Release notes

The most recent version comes first.

### 1.5.1

#### New

- New app: you choose how new messages are announced (author and text, author only, or a sound), how many are read at once, and how long they can be.
- New app: you choose when the time of messages is said.
- New app: you choose the language of the spell checker.
- Both apps: you choose where the focus goes when a channel opens (message field, last message, or where Discord puts it).
- New app, experimental: anchors on channels and servers, to find them again quickly. Turn them on in the settings.

#### Fixed

- New app: a misspelled word is replaced sooner after you choose the correction.

### 1.5.0

#### New

- New app: NVDA can read new messages of the open channel as they arrive. Off by default; NVDA+alt+a turns it on or off.
- New app: NVDA+alt+i and NVDA+alt+o read the last messages again without leaving the message field.
- New app: NVDA says who is typing, as in the older app; NVDA+alt+e says it on demand.
- Older app: NVDA+alt+n and NVDA+alt+p say that they are for the new app.

#### Fixed

- New app: after NVDA+alt+n, browse mode works at once.
- New app: when you change channel, the focus goes to the message field without being taken from you if you are already doing something else.
- New app: when Discord is frozen, NVDA no longer waits with it and says that Discord is not responding.
- New app: the text you just sent is no longer read again.
- New app: K, B and F put the cursor on the element itself, no longer just before it.
- New app: NVDA+F7 sorts headings by level, and acts on the chosen element even if the page has changed.
- New app: Say all no longer scrolls the messages while it reads them.
- New app: the return to recent messages stops as soon as you do something else.
- New app: pressed twice, NVDA+alt+p only reads the voice details.
- New app: NVDA+alt+r always writes a report, even when the page cannot be read.
- Both apps: updates are really looked for every 3 hours, and again after 5 minutes when there is no network.
- Both apps: when an update is offered, the focus is on Tomorrow, so that an Enter typed at that moment does not install it; the question is said again when you come back to its window.
- Both apps: an update already installed is no longer offered again before NVDA restarts.

### 1.4.2

#### New

- New app: faster reading; a new message or a reaction only refreshes the part of the window where it happens.
- New app: the search fields (server search, Ctrl+K, emoji) are edit fields; the E key goes to them.
- New app: NVDA+alt+p says the ping at once; pressed twice, also the average and the packet loss.
- New app: the D key reaches every region of Discord, and the open channel is announced as the current page.
- New app: a menu option that opens other options is announced as a submenu.
- Older app: when you change channel, the focus goes to the message field instead of the member list.
- Older app: when you change channel, browse mode stays on in the message field; press Enter to write.
- Older app: NVDA+alt+n and the browse mode setting no longer apply to it; it always keeps browse mode.
- Both apps: where you cannot write, the cursor goes to the last message and NVDA reads it.
- Both apps: two buttons in the settings, to check for a stable update or a pre-release.
- Both apps: updates are looked for each time NVDA starts and every 3 hours; the question can be put off for 1, 3 or 7 days, and closing it puts it off for one day.
- Both apps: reports keep nothing of the texts, not even the length of the words.
- This guide has release notes.

#### Fixed

- New app: when you change channel, the focus goes to the message field more reliably.
- New app: Ctrl+End in the message list always goes to the last message, and much faster.
- New app: no word of a message is lost or cut any more.
- New app: messages in the inbox are read with their time, and the name is no longer read twice.
- New app: when the element under the cursor disappears, the cursor stays near its place.
- New app: the Applications key opens the menu of the right element even when it is off screen, then goes back to the same place.
- New app: activities, server tags and link cards are read in full.

### 1.4.0

#### New

- Both apps: NVDA+alt+n switches between the add-on's browse mode and Discord's own keyboard access.
- Both apps: Discord App Access category in NVDA's settings.
- Both apps: this guide, in the 30 languages of Discord.
- Both apps: reports are anonymous.
- New app: when you change server or channel, the focus goes to the message field.
- New app: after scrolling up, a button after the message list goes back to the recent messages; Ctrl+End does the same.
- New app: comma and Shift+comma jump to the end or start of a list or message.
- New app: Ctrl+6 opens the 6th server on keyboards where this key gives "-".
- New app: Enter folds or unfolds a channel category and opens buttons that have a menu.
- New app: Escape closes the inbox, the settings and other dialogs; in the message field, it goes back to browse mode.
- New app: buttons that only appear under the mouse, such as "Jump", can be reached.
- New app: NVDA+alt+p says the ping in a voice channel.
- New app: if Discord freezes, NVDA says so instead of freezing with it.

#### Fixed

- New app: typing in the message field no longer lags.
- New app: messages with several lines are read in full, line by line.
- New app: a message that follows another one from the same person says its time.
- New app: the text of an edited message is no longer read as a heading.
- New app: older messages and long lists (friends, members) load completely as you read them.
- New app: unread direct messages at the top of the server list are one per line, and each one can be opened.
- New app: Enter can no longer send a draft by mistake.
- New app: after sending a message, its last word is no longer joined to the first word of the next one.
- New app: the call duration no longer interrupts speech.
- New app: in the settings, the chosen radio button is announced as checked and values are read once.

### 1.3.1

#### New

- Both apps: NVDA+alt+f lists the spelling errors of the message field.
- New app: misspelled words play a sound as you type, and the Applications key offers corrections.
- New app: older messages load when you reach the top of a channel.

#### Fixed

- New app: in the message field, the Applications key opens the menu of the word at the cursor.
- New app: the text of the message field is read only once.

### 1.3.0

#### New

- Support for the new Discord app (Phoenix): browse mode as on a web page, with quick navigation keys, headings and regions, on a page that follows Discord by itself.
- New app: Enter on a server or a direct message opens it.
- New app: microphone and sound are switches; Ctrl+Shift+M and Ctrl+Shift+D say what changed.
- New app: the Applications key opens the menu of the element you are on.

### 1.2.1

#### Fixed

- The update question no longer freezes NVDA, and it is read before its buttons.

### 1.2.0

#### Fixed

- The add-on works together with the Discord Message Hotkeys add-on.

### 1.1.0

#### New

- The add-on checks for updates once a day; you can install at once, or be asked again tomorrow or in 7 days.

### 1.0.0

First public version, for the older app.

#### New

- Context menus are read in full; on the user volume slider, up and down move through the menu.
- The server list switches to focus mode by itself.
- The camera, screen share and activity buttons say what they do.
- The add-on speaks the 30 languages of Discord and checks for updates on GitHub.

# Discord App Access

Makes both Discord desktop apps usable with NVDA: the new app (Phoenix) and the older one. Works in every Discord language. Requires NVDA 2025.1 or later.

## Two ways to use Discord

Press NVDA+alt+n in Discord to switch between the two, at any time; NVDA says which one is on. The choice is kept after NVDA restarts.

- The add-on's way (on by default): browse mode, as on a web page, with all the improvements below.
- Discord's own way: no page from the add-on. You move with Discord's own keys (Tab, arrows, F6), and all of Discord's shortcuts reach it, such as Q, R or E on a message.

The same choice is in NVDA's settings, Discord App Access category: "Use browse mode in Discord".

## Keys

These keys work only in Discord. They can be changed in NVDA's Input gestures, category Discord.

- NVDA+F5: read the whole window again (new app).
- NVDA+F7: list of headings, links, buttons and other elements (new app).
- Escape: close the dialog you are in; in the message field, back to browse mode.
- Ctrl+End: in the message list, go to the last message.
- Applications or Shift+F10: menu of the element you are on; on a misspelled word, the corrections.
- NVDA+alt+f: list the spelling errors of the message field.
- NVDA+alt+p: in a voice channel, say the ping; pressed twice, also the average and the packet loss.
- Ctrl+Shift+M and Ctrl+Shift+D: Discord's keys for microphone and sound; NVDA says what changed.
- Ctrl+6: open the 6th server, on keyboards where this key gives "-" (French AZERTY).
- NVDA+alt+m: back to the last menu option (older app).
- NVDA+alt+r: save an anonymous report about the current element.
- NVDA+alt+n: switch between the add-on's way and Discord's own way (browse mode on or off).

## Settings

In NVDA's settings, the Discord App Access category has three options:

- Use browse mode in Discord (on by default). When it is off, the add-on makes no page: you use Discord's own keyboard access (Tab, arrows, F6), and all of Discord's keys reach it, such as Q, R or E on a message. NVDA+alt+n does the same.
- Check for updates on GitHub once a day (not shown when the add-on comes from the Add-on Store).
- Also offer pre-release versions (off by default; not shown when the add-on comes from the Add-on Store). Pre-releases are test versions published on GitHub before the official one. They are less tested and may have more bugs than stable versions.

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
- When you change channel, the focus goes to the message field, not to the member list.

## Updates

Once a day, the add-on checks GitHub for a new version and asks before installing it. With "Also offer pre-release versions" checked, it offers test versions too, and says so in its question. Pre-releases are less tested and may have more bugs than stable versions. There is no check when it was installed from the Add-on Store: the Store updates it.

## Reporting a problem

Press NVDA+alt+r on the element where the problem happens. The report is saved in `%APPDATA%\nvda\discordAppAccess-reports`. It is anonymous: names of people, servers and channels, messages and numbers are replaced by neutral codes (m1, m2, 0) before the file is saved. Send it with a description on [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Questions, ideas and feedback are welcome in the [discussions](https://github.com/Naxedim/DiscordAppAccess/discussions).

## License

GNU General Public License version 2. Author: Naxedim.

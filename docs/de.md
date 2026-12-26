# Discord App Access

Macht beide Desktop-Apps von Discord mit NVDA nutzbar: die neue App (Phoenix) und die ältere. Funktioniert in jeder Sprache von Discord. Erfordert NVDA 2025.1 oder neuer.

## Zwei Arten, Discord zu benutzen

Drücken Sie in Discord NVDA+alt+n, um jederzeit zwischen den beiden zu wechseln; NVDA sagt, welche gerade aktiv ist. Die Wahl bleibt nach einem Neustart von NVDA erhalten.

- Die Art des Add-ons (standardmäßig eingeschaltet): Navigationsmodus wie auf einer Webseite, mit allen unten beschriebenen Verbesserungen.
- Discords eigene Art: Das Add-on erstellt keine Seite. Sie bewegen sich mit Discords eigenen Tasten (Tab, Pfeiltasten, F6), und alle Tasten von Discord kommen bei Discord an, zum Beispiel Q, R oder E bei einer Nachricht.

Dieselbe Auswahl finden Sie in den NVDA-Einstellungen, Kategorie Discord App Access: „Navigationsmodus in Discord verwenden“.

## Tasten

Diese Tasten funktionieren nur in Discord. Sie können in NVDAs Eingabegesten geändert werden, Kategorie Discord.

- NVDA+F5: das ganze Fenster erneut vorlesen (neue App).
- NVDA+F7: Liste der Überschriften, Links, Schaltflächen und anderer Elemente (neue App).
- Esc: den Dialog schließen, in dem Sie sich befinden; im Nachrichtenfeld zurück in den Navigationsmodus.
- Strg+Ende: in der Nachrichtenliste zur letzten Nachricht gehen.
- Anwendungstaste oder Umschalt+F10: Menü des Elements, auf dem Sie sich befinden; bei einem falsch geschriebenen Wort die Korrekturen.
- NVDA+alt+f: die Rechtschreibfehler des Nachrichtenfelds auflisten.
- NVDA+alt+p: in einem Sprachkanal den Ping ansagen; zweimal gedrückt auch den Durchschnitt und den Paketverlust.
- Strg+Umschalt+M und Strg+Umschalt+D: Discords Tasten für Mikrofon und Ton; NVDA sagt, was sich geändert hat.
- Strg+6: den 6. Server öffnen, auf Tastaturen, bei denen diese Taste "-" ergibt (französisches AZERTY).
- NVDA+alt+m: zurück zur letzten Menüoption (ältere App).
- NVDA+alt+r: einen anonymen Bericht über das aktuelle Element speichern.
- NVDA+alt+n: zwischen der Art des Add-ons und Discords eigener Art wechseln (Navigationsmodus ein- oder ausgeschaltet).

## Einstellungen

In den NVDA-Einstellungen hat die Kategorie Discord App Access drei Optionen:

- Navigationsmodus in Discord verwenden (standardmäßig eingeschaltet). Wenn er ausgeschaltet ist, erstellt das Add-on keine Seite: Sie verwenden Discords eigene Tastaturbedienung (Tab, Pfeiltasten, F6), und alle Tasten von Discord kommen bei Discord an, zum Beispiel Q, R oder E bei einer Nachricht. NVDA+alt+n bewirkt dasselbe.
- Einmal täglich auf GitHub nach Updates suchen (wird nicht angezeigt, wenn das Add-on aus dem Add-on-Store stammt).
- Auch Vorabversionen anbieten (standardmäßig ausgeschaltet; wird nicht angezeigt, wenn das Add-on aus dem Add-on-Store stammt). Vorabversionen sind Testversionen, die vor der offiziellen Version auf GitHub veröffentlicht werden. Sie sind weniger getestet und können mehr Fehler enthalten als stabile Versionen.

## Neue App

- Der eigene Tastaturzugriff von Discord funktioniert: F6 wechselt zwischen den Bereichen, Tab zwischen den Elementen. Das Add-on ergänzt den Navigationsmodus, wie bei der älteren App.
- In den Fenstern von Discord (angeheftete Nachrichten, Posteingang) wird die Nachricht unter dem NVDA-Cursor mit der Maus überfahren, sodass Schaltflächen erreichbar sind, die nur unter der Maus erscheinen, etwa „Springen“. Discord muss im Vordergrund sein.
- Der Navigationsmodus funktioniert wie auf einer Webseite: Pfeiltasten, Tasten zur schnellen Navigation (H für Nachrichten, D für Bereiche, B für Schaltflächen, K für Links, E für Eingabefelder, I für Listeneinträge), Eingabetaste zum Aktivieren.
- Die Seite folgt Discord von selbst: neue Nachrichten, Kanalwechsel.
- Beim Kanalwechsel geht der Fokus in das Nachrichtenfeld; wo man nicht schreiben kann, geht der Cursor zur letzten Nachricht.
- Ältere Nachrichten werden geladen, wenn Sie den Anfang eines Kanals erreichen; lange Listen (Freunde, Mitglieder) werden geladen, wenn Sie ihr Ende erreichen.
- Die Eingabetaste auf einem Server oder einer Direktnachricht öffnet sie; auf einer Kanalkategorie klappt sie ein oder aus.
- Falsch geschriebene Wörter spielen beim Tippen NVDAs Fehlerton ab.
- Mikrofon und Ton sind Schalter: Drücken Sie X, um sie zu erreichen.
- Komma und Umschalt+Komma springen zum Ende oder zum Anfang einer Liste oder Nachricht.
- Wenn Discord hängt, sagt NVDA es, statt selbst mit zu hängen.

## Ältere App

- Kontextmenüs werden vollständig vorgelesen; auf dem Lautstärkeregler des Benutzers ändern Links und Rechts die Lautstärke, Hoch und Runter bewegen sich durch das Menü.
- Die Serverliste wechselt von selbst in den Fokusmodus.
- Beim Kanalwechsel geht der Fokus in das Nachrichtenfeld, nicht in die Mitgliederliste.

## Updates

Einmal am Tag prüft das Add-on auf GitHub, ob es eine neue Version gibt, und fragt vor der Installation nach. Ist „Auch Vorabversionen anbieten“ aktiviert, bietet es auch Testversionen an und sagt das in seiner Frage. Vorabversionen sind weniger getestet und können mehr Fehler enthalten als stabile Versionen. Es gibt keine Prüfung, wenn es über den Add-on-Store installiert wurde: Der Store aktualisiert es.

## Ein Problem melden

Drücken Sie NVDA+alt+r auf dem Element, bei dem das Problem auftritt. Der Bericht wird in `%APPDATA%\nvda\discordAppAccess-reports` gespeichert. Er ist anonym: Namen von Personen, Servern und Kanälen, Nachrichten und Zahlen werden vor dem Speichern durch neutrale Codes (m1, m2, 0) ersetzt. Senden Sie ihn mit einer Beschreibung auf [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Fragen, Ideen und Rückmeldungen sind in den [Diskussionen](https://github.com/Naxedim/DiscordAppAccess/discussions) willkommen.

## Lizenz

GNU General Public License version 2. Autor: Naxedim.

# Discord App Access

Macht beide Desktop-Apps von Discord mit NVDA nutzbar: die neue App (Phoenix) und die ältere. Funktioniert in jeder Sprache von Discord. Erfordert NVDA 2025.1 oder neuer.

## Zwei Arten, Discord zu benutzen

Drücken Sie in der neuen App NVDA+alt+n, um jederzeit zwischen den beiden zu wechseln; NVDA sagt, welche gerade aktiv ist. Die Wahl bleibt nach einem Neustart von NVDA erhalten.

- Die Art des Add-ons (standardmäßig eingeschaltet): Lesemodus wie auf einer Webseite, mit allen unten beschriebenen Verbesserungen.
- Discords eigene Art: Das Add-on erstellt keine Seite. Sie bewegen sich mit Discords eigenen Tasten (Tab, Pfeiltasten, F6), und alle Tasten von Discord kommen bei Discord an, zum Beispiel Q, R oder E bei einer Nachricht.

Dieselbe Auswahl finden Sie in den NVDA-Einstellungen, Kategorie Discord App Access: „Lesemodus in der neuen Discord-App verwenden“. Die ältere App ist bereits eine Webseite: Sie behält immer den Lesemodus, und dort genügt NVDA+Leertaste, um Discords eigene Tasten zu benutzen.

## Tasten

Diese Tasten funktionieren nur in Discord. Die Tasten, die mit NVDA+alt beginnen, lassen sich ändern: Öffnen Sie, während Sie in Discord sind, das NVDA-Menü, Optionen, Tastenbefehle, Kategorie Discord.

- NVDA+F5: das ganze Fenster erneut vorlesen (neue App).
- NVDA+F7: Liste der Überschriften, Links, Schaltflächen und anderer Elemente (neue App).
- Esc: den Dialog schließen, in dem Sie sich befinden; im Nachrichtenfeld zurück in den Lesemodus.
- Strg+Ende: in der Nachrichtenliste zur letzten Nachricht gehen.
- Anwendungstaste oder Umschalt+F10: Menü des Elements, auf dem Sie sich befinden; bei einem falsch geschriebenen Wort die Korrekturen.
- NVDA+alt+f: die Rechtschreibfehler des Nachrichtenfelds auflisten.
- NVDA+alt+p: in einem Sprachkanal den Ping ansagen; zweimal gedrückt auch den Durchschnitt und den Paketverlust (neue App).
- NVDA+alt+i: die letzte Nachricht vorlesen, dann die vorherigen; NVDA+alt+o geht wieder in Richtung der letzten. Man bleibt, wo man ist, auch mitten im Satz (neue App).
- NVDA+alt+a: neue Nachrichten automatisch vorlesen oder damit aufhören (neue App).
- NVDA+alt+e: ansagen, wer gerade schreibt (neue App).
- NVDA+alt+v: ein Lesezeichen für den Kanal oder Server setzen, auf dem Sie sind, oder es entfernen; NVDA+alt+d: Liste der Lesezeichen; NVDA+alt+q und NVDA+alt+w: vorheriges und nächstes Lesezeichen (neue App, experimentell, standardmäßig ausgeschaltet).
- Strg+Umschalt+M und Strg+Umschalt+D: Discords Tasten für Mikrofon und Ton; NVDA sagt, was sich geändert hat.
- Strg+6: den 6. Server öffnen, auf Tastaturen, bei denen diese Taste "-" ergibt (französisches AZERTY).
- NVDA+alt+m: zurück zur letzten Menüoption (ältere App).
- NVDA+alt+r: einen anonymen Bericht über das aktuelle Element speichern.
- NVDA+alt+n: zwischen der Art des Add-ons und Discords eigener Art wechseln, Lesemodus ein- oder ausgeschaltet (neue App).

## Einstellungen

In den NVDA-Einstellungen hat die Kategorie Discord App Access zwölf Optionen und zwei Schaltflächen:

- Lesemodus in der neuen Discord-App verwenden (standardmäßig eingeschaltet). Wenn er ausgeschaltet ist, erstellt das Add-on keine Seite: Sie verwenden Discords eigene Tastaturbedienung (Tab, Pfeiltasten, F6), und alle Tasten von Discord kommen bei Discord an, zum Beispiel Q, R oder E bei einer Nachricht. NVDA+alt+n bewirkt dasselbe. Die ältere App ändert sich nicht.
- Fokus beim Öffnen eines Kanals (standardmäßig „Im Nachrichtenfeld“): in beiden Apps. In einem Kanal, in dem man nicht schreiben kann, liest die erste Auswahl die letzte Nachricht vor.
- Neue Nachrichten des geöffneten Kanals automatisch vorlesen (standardmäßig aus): NVDA sagt Autor und Text jeder eintreffenden Nachricht an, während man im Nachrichtenfeld bleibt. In einem sehr aktiven Kanal spricht es oft. NVDA+alt+a macht dasselbe.
- Neue Nachrichten ansagen als (standardmäßig „Autor und Text“): Autor und Text, nur den Autor oder nur einen kurzen Ton.
- Höchstzahl der auf einmal vorgelesenen neuen Nachrichten (standardmäßig 5, von 1 bis 20): Treffen mehr gleichzeitig ein, sagt NVDA, wie viele es sind, und liest dann nur die letzten vor.
- Länge neuer Nachrichten (standardmäßig „Ganze Nachricht“): NVDA bricht lange Nachrichten nach 100, 200, 500 oder 1000 Zeichen ab und sagt, dass die Nachricht gekürzt wurde. NVDA+alt+i liest immer die ganze Nachricht vor.
- Uhrzeit der Nachrichten (standardmäßig „Beim erneuten Lesen von Nachrichten“): nie gesagt, mit NVDA+alt+i und NVDA+alt+o gesagt oder immer gesagt, auch wenn eine Nachricht eintrifft.
- Ansagen, wer in der geöffneten Unterhaltung tippt (standardmäßig an), wie in der älteren App.
- Sprache der Rechtschreibprüfung (standardmäßig „Automatisch“, die Sprache von NVDA): eine der Sprachen, für die Windows ein Wörterbuch hat.
- Lesezeichen für Kanäle und Server verwenden (experimentell, standardmäßig ausgeschaltet): nur in der neuen App. Ein Lesezeichen markiert einen Kanal oder einen Server, damit Sie ihn schnell wiederfinden. In der Liste (NVDA+alt+d) öffnet die Eingabetaste das Lesezeichen, auch auf einem anderen Server, und Entf entfernt es. Die Liste ist eine Baumansicht: jeder Server, darunter seine Kanäle. NVDA+alt+q und NVDA+alt+w verschieben nur den Fokus zwischen den Lesezeichen des geöffneten Servers. Einem Sprachkanal wird nie automatisch beigetreten: Der Fokus geht darauf, und Sie drücken die Eingabetaste. Lesezeichen werden nur auf Ihrem Computer gespeichert.
- Automatisch auf GitHub nach Updates suchen (wird nicht angezeigt, wenn das Add-on aus dem Add-on-Store stammt).
- Auch Vorabversionen anbieten (standardmäßig ausgeschaltet; wird nicht angezeigt, wenn das Add-on aus dem Add-on-Store stammt). Vorabversionen sind Testversionen, die vor der offiziellen Version auf GitHub veröffentlicht werden. Sie sind weniger getestet und können mehr Fehler enthalten als stabile Versionen.
- Nach stabiler Version suchen und Nach Vorabversion suchen: zwei Schaltflächen, die sofort auf GitHub suchen (werden nicht angezeigt, wenn das Add-on aus dem Add-on-Store stammt).

## Neue App

- Der eigene Tastaturzugriff von Discord funktioniert: F6 wechselt zwischen den Bereichen, Tab zwischen den Elementen. Das Add-on ergänzt den Lesemodus, wie bei der älteren App.
- In den Fenstern von Discord (angeheftete Nachrichten, Posteingang) wird die Nachricht unter dem NVDA-Cursor mit der Maus überfahren, sodass Schaltflächen erreichbar sind, die nur unter der Maus erscheinen, etwa „Springen“. Discord muss im Vordergrund sein.
- Der Lesemodus funktioniert wie auf einer Webseite: Pfeiltasten, Tasten zur schnellen Navigation (H für Nachrichten, D für Bereiche, B für Schaltflächen, K für Links, E für Eingabefelder, I für Listeneinträge), Eingabetaste zum Aktivieren.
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
- Beim Kanalwechsel geht der Fokus in das Nachrichtenfeld, nicht in die Mitgliederliste, und der Lesemodus bleibt eingeschaltet: Drücken Sie die Eingabetaste, um zu schreiben.

## Updates

Bei jedem Start von NVDA und danach alle 3 Stunden prüft das Add-on auf GitHub, ob es eine neue Version gibt, und fragt vor der Installation nach: jetzt, morgen, in 3 Tagen oder in 7 Tagen. Wird die Frage geschlossen, verschiebt sie sich um einen Tag. Ist „Auch Vorabversionen anbieten“ aktiviert, bietet es auch Testversionen an und sagt das in seiner Frage. Vorabversionen sind weniger getestet und können mehr Fehler enthalten als stabile Versionen. Es gibt keine Prüfung, wenn es über den Add-on-Store installiert wurde: Der Store aktualisiert es.

## Ein Problem melden

Drücken Sie NVDA+alt+r auf dem Element, bei dem das Problem auftritt. Der Bericht wird in `%APPDATA%\nvda\discordAppAccess-reports` gespeichert. Er ist anonym: Namen von Personen, Servern und Kanälen, Nachrichten und Zahlen werden vor dem Speichern durch neutrale Codes (m1, m2, 0) ersetzt. Senden Sie ihn mit einer Beschreibung auf [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Fragen, Ideen und Rückmeldungen sind in den [Diskussionen](https://github.com/Naxedim/DiscordAppAccess/discussions) willkommen.

## Lizenz

GNU General Public License version 2. Autor: Naxedim.

## Versionshinweise

Die neueste Version steht zuerst.

### 1.5.1

#### Neu

- Neue App: Sie wählen, wie neue Nachrichten angesagt werden (Autor und Text, nur Autor oder ein Ton), wie viele auf einmal vorgelesen werden und wie lang sie sein dürfen.
- Neue App: Sie wählen, wann die Uhrzeit der Nachrichten gesagt wird.
- Neue App: Sie wählen die Sprache der Rechtschreibprüfung.
- Beide Apps: Sie wählen, wohin der Fokus beim Öffnen eines Kanals geht (Nachrichtenfeld, letzte Nachricht oder wo Discord ihn hinsetzt).
- Neue App, experimentell: Lesezeichen für Kanäle und Server, um sie schnell wiederzufinden. In den Einstellungen einschalten.

#### Behoben

- Neue App: Ein falsch geschriebenes Wort wird schneller ersetzt, nachdem Sie die Korrektur gewählt haben.

### 1.5.0

#### Neu

- Neue App: NVDA kann neue Nachrichten des geöffneten Kanals beim Eintreffen vorlesen. Standardmäßig aus; NVDA+alt+a schaltet es ein oder aus.
- Neue App: NVDA+alt+i und NVDA+alt+o lesen die letzten Nachrichten noch einmal vor, ohne das Nachrichtenfeld zu verlassen.
- Neue App: NVDA sagt, wer gerade schreibt, wie in der älteren App; NVDA+alt+e sagt es auf Abruf.
- Ältere App: NVDA+alt+n und NVDA+alt+p sagen, dass sie für die neue App sind.

#### Behoben

- Neue App: Nach NVDA+alt+n funktioniert der Lesemodus sofort.
- Neue App: Beim Kanalwechsel geht der Fokus in das Nachrichtenfeld, ohne Ihnen weggenommen zu werden, wenn Sie schon etwas anderes tun.
- Neue App: Wenn Discord hängt, wartet NVDA nicht mehr mit ihm, sondern sagt, dass Discord nicht reagiert.
- Neue App: Der gerade gesendete Text wird nicht mehr erneut gelesen.
- Neue App: K, B und F setzen den Cursor auf das Element selbst, nicht mehr kurz davor.
- Neue App: NVDA+F7 sortiert die Überschriften nach Ebene und wirkt auf das gewählte Element, auch wenn sich die Seite geändert hat.
- Neue App: „Alles vorlesen“ scrollt die Nachrichten beim Lesen nicht mehr.
- Neue App: Die Rückkehr zu den neuesten Nachrichten bricht ab, sobald Sie etwas anderes tun.
- Neue App: Zweimal gedrückt liest NVDA+alt+p nur die Details zur Sprachverbindung.
- Neue App: NVDA+alt+r schreibt immer einen Bericht, auch wenn die Seite nicht gelesen werden kann.
- Beide Apps: Updates werden wirklich alle 3 Stunden gesucht, und ohne Netzwerk erneut nach 5 Minuten.
- Beide Apps: Wenn ein Update angeboten wird, liegt der Fokus auf Morgen, damit ein in diesem Moment getipptes Enter es nicht installiert; die Frage wird erneut angesagt, wenn Sie in ihr Fenster zurückkehren.
- Beide Apps: Ein bereits installiertes Update wird vor dem Neustart von NVDA nicht mehr erneut angeboten.

### 1.4.2

#### Neu

- Neue App: schnelleres Lesen; eine neue Nachricht oder eine Reaktion aktualisiert nur den Teil des Fensters, in dem sie passiert.
- Neue App: Die Suchfelder (Serversuche, Strg+K, Emojis) sind Eingabefelder; die Taste E springt zu ihnen.
- Neue App: NVDA+alt+p sagt den Ping sofort an; zweimal gedrückt auch den Durchschnitt und den Paketverlust.
- Neue App: Die Taste D erreicht jeden Bereich von Discord, und der geöffnete Kanal wird als aktuelle Seite angesagt.
- Neue App: Eine Menüoption, die weitere Optionen öffnet, wird als Untermenü angesagt.
- Ältere App: Beim Kanalwechsel geht der Fokus in das Nachrichtenfeld statt in die Mitgliederliste.
- Ältere App: Beim Kanalwechsel bleibt der Lesemodus im Nachrichtenfeld eingeschaltet; drücken Sie die Eingabetaste, um zu schreiben.
- Ältere App: NVDA+alt+n und die Einstellung für den Lesemodus gelten für sie nicht mehr; sie behält immer den Lesemodus.
- Beide Apps: Wo man nicht schreiben kann, geht der Cursor zur letzten Nachricht, und NVDA liest sie vor.
- Beide Apps: zwei Schaltflächen in den Einstellungen, um nach einem stabilen Update oder einer Vorabversion zu suchen.
- Beide Apps: Updates werden bei jedem Start von NVDA und alle 3 Stunden gesucht; die Frage lässt sich um 1, 3 oder 7 Tage verschieben, und wird sie geschlossen, verschiebt sie sich um einen Tag.
- Beide Apps: Berichte behalten nichts von den Texten, nicht einmal die Länge der Wörter.
- Diese Anleitung enthält Versionshinweise.

#### Behoben

- Neue App: Beim Kanalwechsel geht der Fokus zuverlässiger in das Nachrichtenfeld.
- Neue App: Strg+Ende in der Nachrichtenliste geht immer zur letzten Nachricht, und viel schneller.
- Neue App: Kein Wort einer Nachricht geht mehr verloren oder wird abgeschnitten.
- Neue App: Nachrichten im Posteingang werden mit ihrer Uhrzeit vorgelesen, und der Name wird nicht mehr doppelt gelesen.
- Neue App: Wenn das Element unter dem Cursor verschwindet, bleibt der Cursor in der Nähe seiner Stelle.
- Neue App: Die Anwendungstaste öffnet das Menü des richtigen Elements, auch wenn es außerhalb des Bildschirms liegt, und kehrt dann an dieselbe Stelle zurück.
- Neue App: Aktivitäten, Server-Tags und Linkkarten werden vollständig vorgelesen.

### 1.4.0

#### Neu

- Beide Apps: NVDA+alt+n wechselt zwischen dem Lesemodus des Add-ons und Discords eigener Tastaturbedienung.
- Beide Apps: die Kategorie Discord App Access in den NVDA-Einstellungen.
- Beide Apps: diese Anleitung in den 30 Sprachen von Discord.
- Beide Apps: Berichte sind anonym.
- Neue App: Beim Wechsel des Servers oder Kanals geht der Fokus in das Nachrichtenfeld.
- Neue App: Nach dem Hochscrollen führt eine Schaltfläche nach der Nachrichtenliste zurück zu den neuesten Nachrichten; Strg+Ende bewirkt dasselbe.
- Neue App: Komma und Umschalt+Komma springen zum Ende oder zum Anfang einer Liste oder Nachricht.
- Neue App: Strg+6 öffnet den 6. Server auf Tastaturen, bei denen diese Taste "-" ergibt.
- Neue App: Die Eingabetaste klappt eine Kanalkategorie ein oder aus und öffnet Schaltflächen, die ein Menü haben.
- Neue App: Esc schließt den Posteingang, die Einstellungen und andere Dialoge; im Nachrichtenfeld geht es zurück in den Lesemodus.
- Neue App: Schaltflächen, die nur unter der Maus erscheinen, etwa „Springen“, sind erreichbar.
- Neue App: NVDA+alt+p sagt den Ping in einem Sprachkanal an.
- Neue App: Wenn Discord hängt, sagt NVDA es, statt selbst mit zu hängen.

#### Behoben

- Neue App: Das Tippen im Nachrichtenfeld verzögert sich nicht mehr.
- Neue App: Mehrzeilige Nachrichten werden vollständig gelesen, Zeile für Zeile.
- Neue App: Eine Nachricht, die auf eine andere derselben Person folgt, sagt ihre Uhrzeit an.
- Neue App: Der Text einer bearbeiteten Nachricht wird nicht mehr als Überschrift gelesen.
- Neue App: Ältere Nachrichten und lange Listen (Freunde, Mitglieder) werden beim Lesen vollständig geladen.
- Neue App: Ungelesene Direktnachrichten oben in der Serverliste stehen jeweils in einer eigenen Zeile, und jede kann geöffnet werden.
- Neue App: Die Eingabetaste kann nicht mehr versehentlich einen Entwurf senden.
- Neue App: Nach dem Senden einer Nachricht wird ihr letztes Wort nicht mehr mit dem ersten Wort der nächsten verbunden.
- Neue App: Die Anrufdauer unterbricht die Sprachausgabe nicht mehr.
- Neue App: In den Einstellungen wird der gewählte Auswahlschalter als aktiviert angesagt, und Werte werden nur einmal gelesen.

### 1.3.1

#### Neu

- Beide Apps: NVDA+alt+f listet die Rechtschreibfehler des Nachrichtenfelds auf.
- Neue App: Falsch geschriebene Wörter spielen beim Tippen einen Ton ab, und die Anwendungstaste bietet Korrekturen an.
- Neue App: Ältere Nachrichten werden geladen, wenn Sie den Anfang eines Kanals erreichen.

#### Behoben

- Neue App: Im Nachrichtenfeld öffnet die Anwendungstaste das Menü des Wortes am Cursor.
- Neue App: Der Text des Nachrichtenfelds wird nur einmal gelesen.

### 1.3.0

#### Neu

- Unterstützung der neuen Discord-App (Phoenix): Lesemodus wie auf einer Webseite, mit Tasten zur schnellen Navigation, Überschriften und Bereichen, auf einer Seite, die Discord von selbst folgt.
- Neue App: Die Eingabetaste auf einem Server oder einer Direktnachricht öffnet sie.
- Neue App: Mikrofon und Ton sind Schalter; Strg+Umschalt+M und Strg+Umschalt+D sagen, was sich geändert hat.
- Neue App: Die Anwendungstaste öffnet das Menü des Elements, auf dem Sie sich befinden.

### 1.2.1

#### Behoben

- Die Update-Abfrage lässt NVDA nicht mehr einfrieren, und sie wird vor ihren Schaltflächen vorgelesen.

### 1.2.0

#### Behoben

- Das Add-on arbeitet mit dem Add-on Discord Message Hotkeys zusammen.

### 1.1.0

#### Neu

- Das Add-on sucht einmal täglich nach Updates; Sie können sofort installieren oder sich morgen oder in 7 Tagen erneut fragen lassen.

### 1.0.0

Erste öffentliche Version, für die ältere App.

#### Neu

- Kontextmenüs werden vollständig vorgelesen; auf dem Lautstärkeregler des Benutzers bewegen sich Hoch und Runter durch das Menü.
- Die Serverliste wechselt von selbst in den Fokusmodus.
- Die Schaltflächen für Kamera, Bildschirmfreigabe und Aktivitäten sagen, was sie tun.
- Das Add-on spricht die 30 Sprachen von Discord und sucht auf GitHub nach Updates.

# Discord App Access

Discord App Access ist eine NVDA-Erweiterung, die beide Discord-Desktop-Apps mit einem Screenreader leichter bedienbar macht:

- die **neue App**, geschrieben in Rust (Discord nennt sie Phoenix; sie lässt sich unter Einstellungen > Phoenix auswählen);
- die **ältere App**, die auf Chromium basiert.

Sie funktioniert in jeder Discord-Sprache: Sie stützt sich auf die Struktur der Apps, nie auf deren Texte. Ihre eigenen Meldungen und diese Anleitung gibt es in den 30 Sprachen von Discord.

## Installation

1. Laden Sie die `.nvda-addon`-Datei von der [neuesten Version](https://github.com/Naxedim/DiscordAppAccess/releases/latest) herunter oder installieren Sie die Erweiterung über den NVDA Add-on-Store.
2. Öffnen Sie die Datei und bestätigen Sie: NVDA installiert die Erweiterung und fordert zum Neustart auf.
3. Falls Sie die frühere Erweiterung "Discord Phoenix Access" oder "discordAccess" verwendet haben, entfernen Sie sie: Discord App Access leistet alles, was diese konnten.

Die Erweiterung benötigt NVDA 2025.1 oder neuer.

## Neue App (Phoenix)

Die neue App stellt NVDA keine Webseite bereit: Ohne diese Erweiterung gibt es überhaupt keinen Lesemodus. Die Erweiterung baut einen, dem Discord im Webbrowser nachempfunden, mit denselben Überschriften, Bereichen, Listen und Rollen.

### Das Fenster lesen

- Der Lesemodus funktioniert wie auf einer Webseite: Die Pfeiltasten lesen das Fenster, die Schnellnavigationstasten funktionieren (H für jede Nachricht, D für Bereiche, B für Schaltflächen, K für Links, E für Eingabefelder, F für Formularfelder, I für Listeneinträge), NVDA+F7 listet die Elemente auf, Eingabe aktiviert, Umschalt mit den Pfeiltasten markiert Text.
- NVDA+F5 liest das gesamte Fenster erneut.
- Die Seite folgt Discord: wenn Sie den Kanal wechseln und wenn neue Nachrichten eintreffen, ohne dass Sie etwas tun müssen.
- Jede Nachricht ist ein Listeneintrag; ihr Kopf (Autor und Uhrzeit) ist eine Überschrift der Ebene 3. Eine Nachricht, die auf eine andere derselben Person folgt, beginnt mit ihrer Uhrzeit.
- Der Posteingang, die Einstellungen, das Soundboard und die Bildschirmfreigabe sind Dialoge, mit den Überschriften der Webseite.
- Eingabe auf einem Server oder einer Direktnachricht öffnet sie; Eingabe auf einer Kanalkategorie klappt sie ein oder aus.
- Esc schließt den Dialog, in dem Sie sich befinden, auch wenn Discord den Fokus woanders gelassen hat. Im Nachrichtenfeld wechselt Esc zurück in den Lesemodus.

### Nachrichten

- Wenn Sie die ersten Nachrichten eines Kanals erreichen, werden ältere nachgeladen.
- Sobald Sie nach oben gescrollt haben, folgt auf die letzte geladene Nachricht eine Schaltfläche "Zu den neuesten Nachrichten", und Strg+Ende in der Nachrichtenliste bewirkt dasselbe: Discord springt zu den neuesten Nachrichten zurück und der Cursor geht zur letzten. Anderswo bleibt Strg+Ende die Taste von NVDA.
- Die Listen der Freunde, der Direktnachrichten und der Mitglieder laden die übrigen Einträge nach, wenn Sie ihr Ende erreichen.

### Schreiben und Rechtschreibung

Die neue App teilt NVDA nicht mit, welche Wörter falsch geschrieben sind. Die Erweiterung verwendet die Windows-Rechtschreibprüfung (die auch Edge und Word nutzen), in Ihrer NVDA-Sprache oder, falls NVDA's Sprache kein Wörterbuch hat, in Ihrer Windows-Sprache.

- Im Nachrichtenfeld spielt NVDA seinen Rechtschreibfehler-Ton ab, wenn Sie ein falsch geschriebenes Wort tippen, und liest Fehler so vor wie in einem Browser.
- NVDA+alt+f listet die Rechtschreibfehler des Feldes auf.
- Die Anwendungstaste auf einem falsch geschriebenen Wort öffnet ein Menü: die Korrekturvorschläge, Ignorieren, Zum Wörterbuch hinzufügen und das eigene Menü von Discord.

### Menüs und Schalter

- Die Anwendungstaste und Umschalt+F10 öffnen das Menü des Elements, auf dem Sie stehen (die neue App öffnet das Menü des Elements unter der Maus).
- In Menüs bleiben die Pfeiltasten nicht mehr an Kontrollkästchen hängen; die Pfeiltaste nach links in einem Untermenü führt zurück zur Option, die es geöffnet hat.
- Mikrofon und Ton sind Schalter (Taste X). Strg+Umschalt+M und Strg+Umschalt+D, die eigenen Tasten von Discord, sagen an, was sich geändert hat.
- Die Schaltflächen für Kamera, Bildschirmfreigabe und Aktivität sagen, was sie tun.

### Sprache

- In einem Sprachkanal nennt NVDA+alt+p die durchschnittliche Latenz, die letzte Latenz und den Paketverlust. Die Erweiterung öffnet das Fenster mit den Sprachdetails, liest es und schließt es wieder.

### Server

- Strg+6 öffnet den 6. Eintrag der Serverliste auf Tastaturen, auf denen diese Taste "-" ergibt (französisches AZERTY): Die neue App tut das nicht selbst.

## Ältere App

- Kontextmenüs (Anwendungstaste auf einer Person, einem Kanal oder einer Nachricht) werden vollständig gelesen, auch die Teile, die Discord im Namen der Option weglässt; eine Option, die ein Untermenü öffnet, sagt das an.
- Auf dem Regler für die Benutzerlautstärke ändern die Pfeiltasten nach links und rechts die Lautstärke, die Pfeiltasten nach oben und unten wechseln zu den anderen Optionen des Menüs.
- Wenn Discord den Fokus auf die Seite fallen lässt, während ein Menü noch geöffnet ist, geht der Fokus zur letzten Option zurück. NVDA+alt+m erledigt das von Hand.
- Die Serverliste wechselt von selbst in den Fokusmodus: ein Server pro Zeile.
- Die Schaltflächen für Kamera, Bildschirmfreigabe und Aktivität sagen, was sie tun.

## Tasten

Alle diese Tasten funktionieren nur in Discord. Sie lassen sich in NVDAs Dialog "Tastenbefehle" in der Kategorie Discord ändern.

| Taste | Aktion |
| --- | --- |
| NVDA+F5 | Neue App: das gesamte Fenster erneut lesen |
| NVDA+F7 | Neue App: Liste der Elemente (Überschriften, Links, Schaltflächen ...) |
| Esc | Neue App: den Dialog schließen, in dem Sie sich befinden; im Nachrichtenfeld zurück in den Lesemodus |
| Strg+Ende | Neue App, in der Nachrichtenliste nach dem Hochscrollen: zurück zu den neuesten Nachrichten |
| Anwendungstaste, Umschalt+F10 | Neue App: Menü des Elements, auf dem Sie stehen; auf einem falsch geschriebenen Wort die Korrekturen |
| NVDA+alt+f | Die Rechtschreibfehler des Nachrichtenfeldes auflisten |
| NVDA+alt+p | Neue App, in einem Sprachkanal: den Ping der Verbindung ansagen |
| Strg+Umschalt+M, Strg+Umschalt+D | Neue App: die eigenen Tasten von Discord für Mikrofon und Ton; NVDA sagt an, was sich geändert hat |
| Strg+6 | Neue App, Tastaturen, auf denen diese Taste "-" ergibt: den 6. Eintrag der Serverliste öffnen |
| NVDA+alt+m | Ältere App: zurück zur letzten Menüoption |
| NVDA+alt+r | Einen Bericht über das aktuelle Element schreiben, in beiden Apps |

## Updates

Einmal am Tag sucht die Erweiterung auf GitHub nach einer neueren Version und fragt nach, bevor sie installiert: Jetzt installieren, Morgen (auch Esc) oder In 7 Tagen erinnern. Diese Prüfung ist ausgeschaltet, wenn die Erweiterung über den NVDA Add-on-Store installiert wurde, der Updates selbst verwaltet. Eine Taste für die manuelle Prüfung lässt sich im NVDA-Dialog "Tastenbefehle" in der Kategorie Discord zuweisen.

## Was die Erweiterung in Ihrem Auftrag tut

Die neue App bietet NVDA bei manchen Dingen keine Möglichkeit. Nur in diesen Fällen handelt die Erweiterung wie ein Benutzer, innerhalb des Discord-Fensters:

- **Mausrad**: um ältere Nachrichten zu laden, um die neuesten wieder anzuzeigen, um den Rest einer Liste zu laden und um einen Listeneintrag in den sichtbaren Bereich zu bringen, bevor sein Menü sich öffnet. Das Mausrad ist eine Nachricht an das Discord-Fenster: Der Mauszeiger bewegt sich nicht.
- **Rechtsklick**: Die Anwendungstaste und Umschalt+F10 öffnen das Menü des Elements, auf dem Sie stehen, durch einen Rechtsklick an dessen Stelle.
- **Tasten**: Beim Ersetzen eines falsch geschriebenen Wortes wird die Korrektur getippt, über Nachrichten an das Discord-Fenster, nicht über echte Tastendrücke. Eingabe wird gesendet, um einen Server, eine Direktnachricht, eine Schaltfläche mit Menü oder ein Fenster zu öffnen; Esc wird gesendet, nachdem der Fokus in einen Dialog zurückgesetzt wurde, damit Discord ihn schließt.

Wo die neue App eine UI Automation-Möglichkeit zum Handeln bietet, nutzt die Erweiterung sie und sendet nichts. In der älteren App gibt die Erweiterung nur Ihre eigenen Tasten an Discord weiter.

## Datenschutz und Netzwerk

Die einzige Verbindung ist die tägliche Update-Prüfung bei den GitHub-Veröffentlichungen dieser Erweiterung (keine, wenn sie über den Add-on-Store installiert wurde). Nichts wird erfasst oder irgendwohin gesendet.

## Ein Problem melden

1. Gehen Sie zu dem Element, an dem das Problem auftritt, und drücken Sie NVDA+alt+r: Die Erweiterung schreibt einen Bericht und sagt "Discord-Bericht gespeichert".
2. Die Berichte liegen im Ordner `%APPDATA%\nvda\discordAppAccess-reports`. Sie können Namen von Personen, Servern und Kanälen enthalten: Lesen Sie sie, bevor Sie sie weitergeben.
3. Eröffnen Sie auf [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) ein Issue mit dem Bericht und dem, was Sie getan haben.

## Andere Erweiterungen

Discord App Access arbeitet mit der Erweiterung Discord Message Hotkeys zusammen: NVDA lädt nur ein Modul für Discord, daher stellt diese Erweiterung ihr eigenes an die erste Stelle und baut auf dem anderen auf, dessen Tasten weiter funktionieren. Keine andere Anwendung und keine andere Erweiterung ist betroffen.

## Lizenz

GNU General Public License Version 2. Autor: Naxedim.

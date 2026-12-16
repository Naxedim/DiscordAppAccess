# Discord App Access

Discord App Access er et NVDA-tilføjelsesprogram, der gør begge Discords computerprogrammer lettere at bruge med en skærmlæser:

- det **nye program**, skrevet i Rust (Discord kalder det Phoenix; det kan vælges under Indstillinger > Phoenix);
- det **ældre program**, bygget på Chromium.

Det virker på alle Discords sprog: det bygger på programmernes opbygning, aldrig på deres tekster. Dets egne meddelelser og denne vejledning findes på Discords 30 sprog.

## Installation

1. Download filen `.nvda-addon` fra den [seneste udgivelse](https://github.com/Naxedim/DiscordAppAccess/releases/latest), eller installer tilføjelsesprogrammet fra NVDA's Add-on Store.
2. Åbn filen og bekræft: NVDA installerer tilføjelsesprogrammet og beder om at blive genstartet.
3. Hvis du har brugt det tidligere tilføjelsesprogram med navnet "Discord Phoenix Access" eller "discordAccess", skal du fjerne det: Discord App Access gør alt, hvad de gjorde.

Tilføjelsesprogrammet kræver NVDA 2025.1 eller nyere.

## Nyt program (Phoenix)

Det nye program giver ikke NVDA en webside: uden dette tilføjelsesprogram findes der slet ingen gennemsynstilstand. Tilføjelsesprogrammet bygger en, modelleret efter Discord i en webbrowser, med de samme overskrifter, områder, lister og roller.

### Læsning af vinduet

- Gennemsynstilstand virker som på en webside: piletasterne læser vinduet, hurtignavigationstasterne virker (H for hver besked, D for områder, B for knapper, K for links, E for redigeringsfelter, F for formularfelter, I for listeelementer), NVDA+F7 viser elementerne i en liste, Enter aktiverer, Skift med piletasterne markerer tekst.
- NVDA+F5 læser hele vinduet igen.
- Siden følger Discord: når du skifter kanal, og når nye beskeder kommer, uden at du gør noget.
- Hver besked er et listeelement; dens overskrift (afsender og tidspunkt) er en overskrift på niveau 3. En besked, der følger efter en anden fra samme person, begynder med sit tidspunkt.
- Indbakken, indstillingerne, Soundboard og skærmdeling er dialogbokse med websidens overskrifter.
- Enter på en server eller en direkte besked åbner den; Enter på en kanalkategori folder den sammen eller ud.
- Esc lukker den dialogboks, du er i, også når Discord har lagt fokus et andet sted. I beskedfeltet går Esc tilbage til gennemsynstilstand.

### Beskeder

- Når du når de første beskeder i en kanal, indlæses ældre beskeder.
- Når du har rullet op, følger en knap "Gå til de seneste beskeder" efter den sidst indlæste besked, og Ctrl+End i beskedlisten gør det samme: Discord går tilbage til de seneste beskeder, og markøren går til den sidste. Andre steder forbliver Ctrl+End NVDA's tast.
- Lister over venner, direkte beskeder og medlemmer indlæser resten af deres elementer, når du når enden.

### Skrivning og stavning

Det nye program fortæller ikke NVDA, hvilke ord der er stavet forkert. Tilføjelsesprogrammet bruger Windows' stavekontrol (den samme som Edge og Word), på dit NVDA-sprog eller på dit Windows-sprog, hvis NVDA's sprog ikke har nogen ordbog.

- I beskedfeltet afspiller NVDA sin lyd for stavefejl, når du skriver et forkert stavet ord, og læser fejl op, som den gør i en browser.
- NVDA+alt+f viser feltets stavefejl i en liste.
- Programtasten på et forkert stavet ord åbner en menu: rettelserne, Ignorer, Føj til ordbog og Discords egen menu.

### Menuer og kontakter

- Programtasten og Skift+F10 åbner menuen for det element, du står på (det nye program åbner menuen for elementet under musen).
- I menuer sidder piletasterne ikke længere fast på afkrydsningsfelter; venstrepil i en undermenu går tilbage til den indstilling, der åbnede den.
- Mikrofon og lyd er kontakter (tasten X). Ctrl+Skift+M og Ctrl+Skift+D, Discords egne taster, fortæller, hvad der er ændret.
- Knapperne til kamera, skærmdeling og aktivitet fortæller, hvad de gør.

### Tale

- I en talekanal siger NVDA+alt+p den gennemsnitlige latenstid, den seneste latenstid og pakketabet. Tilføjelsesprogrammet åbner vinduet med taledetaljer, læser det og lukker det.

### Servere

- Ctrl+6 åbner det 6. element i serverlisten på tastaturer, hvor denne tast giver "-" (fransk AZERTY): det nye program gør det ikke selv.

## Ældre program

- Genvejsmenuer (programtasten på en person, en kanal eller en besked) læses i deres helhed, også de dele, som Discord udelader fra indstillingens navn; en indstilling, der åbner en undermenu, siger det.
- På skyderen for brugerens lydstyrke ændrer venstre- og højrepil lydstyrken, mens op- og nedpil flytter til menuens andre indstillinger.
- Når Discord taber fokus på siden, mens en menu stadig er åben, går fokus tilbage til den sidste indstilling. NVDA+alt+m gør det manuelt.
- Serverlisten skifter af sig selv til fokustilstand: én server pr. linje.
- Knapperne til kamera, skærmdeling og aktivitet fortæller, hvad de gør.

## Taster

Alle disse taster virker kun i Discord. De kan ændres i NVDA's dialogboks Tastekommandoer, kategorien Discord.

| Tast | Handling |
| --- | --- |
| NVDA+F5 | Nyt program: læs hele vinduet igen |
| NVDA+F7 | Nyt program: liste over elementer (overskrifter, links, knapper...) |
| Esc | Nyt program: luk den dialogboks, du er i; i beskedfeltet tilbage til gennemsynstilstand |
| Ctrl+End | Nyt program, i beskedlisten efter rulning op: tilbage til de seneste beskeder |
| Programtasten, Skift+F10 | Nyt program: menu for det element, du står på; på et forkert stavet ord rettelserne |
| NVDA+alt+f | Vis beskedfeltets stavefejl i en liste |
| NVDA+alt+p | Nyt program, i en talekanal: sig forbindelsens ping |
| Ctrl+Skift+M, Ctrl+Skift+D | Nyt program: Discords egne taster til mikrofon og lyd; NVDA siger, hvad der er ændret |
| Ctrl+6 | Nyt program, tastaturer hvor denne tast giver "-": åbn det 6. element i serverlisten |
| NVDA+alt+m | Ældre program: tilbage til den sidste menuindstilling |
| NVDA+alt+r | Skriv en rapport om det aktuelle element, i begge programmer |

## Opdateringer

Én gang om dagen leder tilføjelsesprogrammet efter en nyere version på GitHub og spørger, før den installeres: Installer nu, I morgen (også Esc) eller Påmind mig om 7 dage. Denne kontrol er slået fra, når tilføjelsesprogrammet er installeret fra NVDA's Add-on Store, som selv håndterer opdateringer. En tast til manuel kontrol kan tildeles i NVDA's dialogboks Tastekommandoer, kategorien Discord.

## Hvad tilføjelsesprogrammet gør på dine vegne

Det nye program giver ikke NVDA mulighed for at gøre nogle ting. Kun i disse tilfælde handler tilføjelsesprogrammet som en bruger, inde i Discords vindue:

- **Musehjul**: for at indlæse ældre beskeder, for at få de seneste tilbage, for at indlæse resten af en liste og for at få et listeelement frem, før dets menu åbnes. Hjulet er en meddelelse sendt til Discords vindue: musemarkøren flytter sig ikke.
- **Højreklik**: programtasten og Skift+F10 åbner menuen for det element, du står på, ved et højreklik på dets plads.
- **Taster**: Når et forkert stavet ord erstattes, skrives rettelsen via meddelelser sendt til Discords vindue, ikke via rigtige tastetryk. Enter sendes for at åbne en server, en direkte besked, en knap med en menu eller et vindue; Esc sendes, efter at fokus er sat tilbage i en dialogboks, så Discord lukker den.

Hvor det nye program tilbyder en UI Automation-måde at handle på, bruger tilføjelsesprogrammet den og sender ingenting. I det ældre program videregiver tilføjelsesprogrammet kun dine egne taster til Discord.

## Privatliv og netværk

Den eneste forbindelse er den daglige opdateringskontrol hos dette tilføjelsesprograms GitHub-udgivelser (ingen, når det er installeret fra Add-on Store). Intet indsamles eller sendes nogen steder hen.

## Rapportering af et problem

1. Gå til det element, hvor problemet opstår, og tryk på NVDA+alt+r: tilføjelsesprogrammet skriver en rapport og siger "Discord-rapport gemt".
2. Rapporterne ligger i mappen `%APPDATA%\nvda\discordAppAccess-reports`. De kan indeholde navne på personer, servere og kanaler: læs dem, før du deler dem.
3. Opret en issue på [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) med rapporten og det, du gjorde.

## Andre tilføjelsesprogrammer

Discord App Access arbejder sammen med tilføjelsesprogrammet Discord Message Hotkeys: NVDA indlæser kun ét modul til Discord, så dette tilføjelsesprogram sætter sit eget først og bygger videre på det andet, hvis taster fortsat virker. Intet andet program og intet andet tilføjelsesprogram påvirkes.

## Licens

GNU General Public License version 2. Forfatter: Naxedim.

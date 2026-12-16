# Discord App Access

Gør begge Discords skrivebordsprogrammer brugbare med NVDA: det nye program (Phoenix) og det ældre. Virker på alle Discords sprog. Kræver NVDA 2025.1 eller nyere.

## Taster

Disse taster virker kun i Discord. De kan ændres i NVDA's Inputbevægelser, kategorien Discord.

- NVDA+F5: læs hele vinduet igen (nyt program).
- NVDA+F7: liste over overskrifter, links, knapper og andre elementer (nyt program).
- Escape: luk den dialog, du er i; i beskedfeltet tilbage til gennemsynstilstand.
- Ctrl+End: i beskedlisten, efter at have rullet op, tilbage til de seneste beskeder.
- Applikationer eller Skift+F10: menu for det element, du er på; på et forkert stavet ord vises rettelserne.
- NVDA+alt+f: vis stavefejlene i beskedfeltet.
- NVDA+alt+p: i en talekanal, sig pinget.
- Ctrl+Skift+M og Ctrl+Skift+D: Discords taster til mikrofon og lyd; NVDA siger, hvad der er ændret.
- Ctrl+6: åbn den 6. server, på tastaturer hvor denne tast giver "-" (fransk AZERTY).
- NVDA+alt+m: tilbage til den sidste menuindstilling (ældre program).
- NVDA+alt+r: gem en rapport om det aktuelle element.
- NVDA+alt+n: slå gennemsynstilstand til eller fra i Discord.

## Indstillinger

I NVDA's indstillinger har kategorien Discord App Access to valgmuligheder:

- Brug gennemsynstilstand i Discord (slået til som standard). Når den er slået fra, laver tilføjelsen ingen side: du bruger Discords egen tastaturadgang (Tab, piletaster, F6), og alle Discords taster når frem til Discord, for eksempel Q, R eller E på en besked. NVDA+alt+n gør det samme.
- Søg efter opdateringer på GitHub én gang om dagen (vises ikke, når tilføjelsen kommer fra Add-on Store).

## Nyt program

- Discords egen tastaturadgang virker: F6 skifter mellem områderne, Tab mellem elementerne. Tilføjelsen lægger gennemsynstilstand oveni, som i det ældre program.
- I Discords vinduer (fastgjorte beskeder, indbakke) holdes musen over beskeden under NVDA-markøren, så knapper, der kun vises under musen, som „Gå til“, kan nås. Discord skal være i forgrunden.
- Gennemsynstilstand virker som på en webside: piletaster, hurtignavigationstaster (H for beskeder, D for områder, B for knapper, K for links, E for redigeringsfelter, I for listeelementer), Enter for at aktivere.
- Siden følger Discord af sig selv: nye beskeder, kanalskift.
- Ældre beskeder indlæses, når du når toppen af en kanal; lange lister (venner, medlemmer) indlæses, når du når deres slutning.
- Enter på en server eller en direkte besked åbner den; på en kanalkategori folder den sammen eller ud.
- Forkert stavede ord afspiller NVDA's fejllyd, mens du skriver.
- Mikrofon og lyd er kontakter: tryk på X for at komme til dem.
- Komma og Shift+komma springer til slutningen eller starten af en liste eller en besked.
- Hvis Discord fryser, siger NVDA det i stedet for at fryse med.

## Ældre program

- Kontekstmenuer læses i deres helhed; på brugerens lydstyrkeskyder ændrer venstre og højre lydstyrken, op og ned flytter rundt i menuen.
- Serverlisten skifter af sig selv til fokustilstand.

## Opdateringer

Én gang om dagen søger tilføjelsen på GitHub efter en ny version og spørger, før den installeres. Der søges ikke, når den er installeret fra Add-on Store.

## Rapportering af et problem

Tryk på NVDA+alt+r på det element, hvor problemet opstår. Rapporten gemmes i `%APPDATA%\nvda\discordAppAccess-reports`; navne og tekster i den er maskeret, så den indeholder intet personligt. Send den med en beskrivelse på [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Spørgsmål, idéer og kommentarer er velkomne i [diskussionerne](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licens

GNU General Public License version 2. Forfatter: Naxedim.

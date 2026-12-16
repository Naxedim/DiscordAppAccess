# Discord App Access

Discord App Access er et NVDA-tillegg som gjør begge Discord-skrivebordsappene enklere å bruke med skjermleser:

- **den nye appen**, skrevet i Rust (Discord kaller den Phoenix; den kan velges i Innstillinger > Phoenix);
- **den eldre appen**, bygget på Chromium.

Tillegget fungerer på alle Discord-språk: det bygger på appenes struktur, aldri på tekstene deres. Tilleggets egne meldinger og denne veiledningen finnes på Discords 30 språk.

## Installasjon

1. Last ned `.nvda-addon`-filen fra [siste utgivelse](https://github.com/Naxedim/DiscordAppAccess/releases/latest), eller installer tillegget fra NVDAs tilleggsbutikk.
2. Åpne filen og bekreft: NVDA installerer tillegget og ber om omstart.
3. Hvis du brukte det tidligere tillegget «Discord Phoenix Access» eller «discordAccess», fjern det: Discord App Access gjør alt de gjorde.

Tillegget krever NVDA 2025.1 eller nyere.

## Ny app (Phoenix)

Den nye appen gir ikke NVDA noen nettside: uten dette tillegget finnes det ingen bla-modus i det hele tatt. Tillegget bygger en, etter modell av Discord i en nettleser, med de samme overskriftene, regionene, listene og rollene.

### Lese vinduet

- Bla-modus fungerer som på en nettside: piltastene leser vinduet, hurtignavigasjonstastene fungerer (H for hver melding, D for regioner, B for knapper, K for lenker, E for redigeringsfelt, F for skjemafelt, I for listeelementer), NVDA+F7 viser elementene i en liste, Enter aktiverer, Shift med piltastene markerer tekst.
- NVDA+F5 leser hele vinduet på nytt.
- Siden følger Discord: når du bytter kanal og når nye meldinger kommer, uten at du gjør noe.
- Hver melding er et listeelement; toppteksten (avsender og tid) er en overskrift på nivå 3. En melding som kommer etter en annen fra samme person, begynner med klokkeslettet.
- Innboksen, innstillingene, Soundboard og skjermdeling er dialogvinduer, med nettsidens overskrifter.
- Enter på en server eller en direktemelding åpner den; Enter på en kanalkategori skjuler eller viser den.
- Escape lukker dialogvinduet du er i, også når Discord har latt fokuset ligge et annet sted. I meldingsfeltet går Escape tilbake til bla-modus.

### Meldinger

- Når du kommer til de første meldingene i en kanal, lastes eldre meldinger.
- Når du har rullet oppover, kommer det en knapp «Gå til de nyeste meldingene» etter den siste innlastede meldingen, og Ctrl+End i meldingslisten gjør det samme: Discord går tilbake til de nyeste meldingene, og markøren flyttes til den siste. Andre steder forblir Ctrl+End NVDAs tast.
- Lister over venner, direktemeldinger og medlemmer laster resten av elementene når du kommer til slutten.

### Skriving og stavekontroll

Den nye appen forteller ikke NVDA hvilke ord som er feilstavet. Tillegget bruker Windows' stavekontroll (den samme som Edge og Word bruker), på NVDA-språket ditt, eller Windows-språket ditt hvis NVDAs språk ikke har noen ordbok.

- I meldingsfeltet spiller NVDA av lyden for stavefeil når du skriver et feilstavet ord, og leser opp feil slik det gjør i en nettleser.
- NVDA+alt+f viser stavefeilene i feltet i en liste.
- Applikasjonstasten på et feilstavet ord åpner en meny: rettelsene, Ignorer, Legg til i ordboken og Discords egen meny.

### Menyer og brytere

- Applikasjonstasten og Shift+F10 åpner menyen til elementet du står på (den nye appen åpner menyen til elementet under musen).
- I menyer setter ikke piltastene seg lenger fast på avmerkingsbokser; venstrepil i en undermeny går tilbake til alternativet som åpnet den.
- Mikrofon og lyd er brytere (X-tasten). Ctrl+Shift+M og Ctrl+Shift+D, Discords egne taster, sier hva som endret seg.
- Knappene for kamera, skjermdeling og aktivitet sier hva de gjør.

### Tale

- I en talekanal sier NVDA+alt+p gjennomsnittlig ventetid, siste ventetid og pakketap. Tillegget åpner vinduet med taledetaljer, leser det og lukker det.

### Servere

- Ctrl+6 åpner det 6. elementet i serverlisten på tastaturer der denne tasten gir «-» (fransk AZERTY): den nye appen gjør det ikke selv.

## Eldre app

- Kontekstmenyer (Applikasjonstasten på en person, en kanal eller en melding) leses i sin helhet, også delene Discord utelater fra alternativets navn; et alternativ som åpner en undermeny, sier fra om det.
- På glidebryteren for brukervolum endrer venstre- og høyrepil volumet, og opp- og nedpil flytter til de andre alternativene i menyen.
- Når Discord mister fokuset på siden mens en meny fortsatt er åpen, går fokuset tilbake til det siste alternativet. NVDA+alt+m gjør det manuelt.
- Serverlisten bytter til fokusmodus av seg selv: én server per linje.
- Knappene for kamera, skjermdeling og aktivitet sier hva de gjør.

## Taster

Alle disse tastene fungerer bare i Discord. De kan endres i NVDAs Inndatahandlinger, kategorien Discord.

| Tast | Handling |
| --- | --- |
| NVDA+F5 | Ny app: les hele vinduet på nytt |
| NVDA+F7 | Ny app: liste over elementer (overskrifter, lenker, knapper ...) |
| Escape | Ny app: lukk dialogvinduet du er i; i meldingsfeltet, tilbake til bla-modus |
| Ctrl+End | Ny app, i meldingslisten etter å ha rullet oppover: tilbake til de nyeste meldingene |
| Applikasjonstasten, Shift+F10 | Ny app: menyen til elementet du står på; på et feilstavet ord, rettelsene |
| NVDA+alt+f | Vis stavefeilene i meldingsfeltet i en liste |
| NVDA+alt+p | Ny app, i en talekanal: si ventetiden på tilkoblingen |
| Ctrl+Shift+M, Ctrl+Shift+D | Ny app: Discords egne taster for mikrofon og lyd; NVDA sier hva som endret seg |
| Ctrl+6 | Ny app, tastaturer der denne tasten gir «-»: åpne det 6. elementet i serverlisten |
| NVDA+alt+m | Eldre app: tilbake til det siste menyalternativet |
| NVDA+alt+r | Skriv en rapport om det gjeldende elementet, i begge appene |

## Oppdateringer

Én gang om dagen ser tillegget etter en nyere versjon på GitHub og spør før den installeres: Installer nå, I morgen (også Escape) eller Minn meg på om 7 dager. Denne kontrollen er av når tillegget ble installert fra NVDAs tilleggsbutikk, som håndterer oppdateringer selv. En tast for manuell kontroll kan tildeles i NVDAs Inndatahandlinger, kategorien Discord.

## Hva tillegget gjør på dine vegne

Den nye appen gir ikke NVDA noen måte å gjøre enkelte ting på. Bare i disse tilfellene handler tillegget som en bruker ville gjort, inne i Discords vindu:

- **Musehjul**: for å laste eldre meldinger, for å hente tilbake de nyeste, for å laste resten av en liste og for å få et listeelement til syne før menyen åpnes. Hjulet er en melding sendt til Discords vindu: musepekeren flytter seg ikke.
- **Høyreklikk**: Applikasjonstasten og Shift+F10 åpner menyen til elementet du står på ved å høyreklikke på stedet.
- **Taster**: å erstatte et feilstavet ord skriver inn rettelsen, gjennom meldinger sendt til Discords vindu, ikke ekte tastetrykk. Enter sendes for å åpne en server, en direktemelding, en knapp med meny eller et vindu; Escape sendes etter at fokuset er satt tilbake i et dialogvindu, slik at Discord lukker det.

Der den nye appen tilbyr en måte å handle på via UI Automation, bruker tillegget den og sender ingenting. I den eldre appen sender tillegget bare dine egne taster videre til Discord.

## Personvern og nettverk

Den eneste tilkoblingen er den daglige oppdateringskontrollen mot GitHub-utgivelsene til dette tillegget (ingen når det ble installert fra tilleggsbutikken). Ingenting samles inn eller sendes noe sted.

## Melde fra om et problem

1. Gå til elementet der problemet oppstår og trykk NVDA+alt+r: tillegget skriver en rapport og sier «Discord-rapport lagret».
2. Rapportene ligger i mappen `%APPDATA%\nvda\discordAppAccess-reports`. De kan inneholde navn på personer, servere og kanaler: les dem før du deler dem.
3. Opprett en sak på [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) med rapporten og det du gjorde.

## Andre tillegg

Discord App Access fungerer sammen med tillegget Discord Message Hotkeys: NVDA laster bare én modul for Discord, så dette tillegget setter sin egen først og bygger på den andre, hvis taster fortsetter å fungere. Ingen andre programmer og ingen andre tillegg påvirkes.

## Lisens

GNU General Public License versjon 2. Forfatter: Naxedim.

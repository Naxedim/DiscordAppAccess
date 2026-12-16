# Discord App Access

Gjør begge Discords skrivebordsprogrammer brukbare med NVDA: det nye programmet (Phoenix) og det eldre. Fungerer på alle Discord-språk. Krever NVDA 2025.1 eller nyere.

## Taster

Disse tastene fungerer bare i Discord. De kan endres i NVDAs Inndatagester, kategorien Discord.

- NVDA+F5: les hele vinduet på nytt (nytt program).
- NVDA+F7: liste over overskrifter, lenker, knapper og andre elementer (nytt program).
- Escape: lukk dialogen du er i; i meldingsfeltet, tilbake til bla-modus.
- Ctrl+End: i meldingslisten, etter å ha rullet opp, tilbake til de nyeste meldingene.
- Applications eller Shift+F10: menyen til elementet du står på; på et feilstavet ord, rettelsene.
- NVDA+alt+f: list opp stavefeilene i meldingsfeltet.
- NVDA+alt+p: i en talekanal, si pingen.
- Ctrl+Shift+M og Ctrl+Shift+D: Discords taster for mikrofon og lyd; NVDA sier hva som er endret.
- Ctrl+6: åpne den sjette serveren, på tastaturer der denne tasten gir «-» (fransk AZERTY).
- NVDA+alt+m: tilbake til det siste menyvalget (eldre program).
- NVDA+alt+r: lagre en rapport om gjeldende element.
- NVDA+alt+n: slå bla-modus på eller av i Discord.

## Innstillinger

I NVDA-innstillingene har kategorien Discord App Access to alternativer:

- Bruk bla-modus i Discord (på som standard). Når den er av, lager ikke tillegget noen side: du bruker Discords egen tastaturtilgang (Tab, piltaster, F6), og alle Discords taster når fram til Discord, for eksempel Q, R eller E på en melding. NVDA+alt+n gjør det samme.
- Se etter oppdateringer på GitHub én gang om dagen (vises ikke når tillegget kommer fra Add-on Store).

## Nytt program

- Discords egen tastaturtilgang fungerer: F6 flytter mellom områdene, Tab mellom elementene. Tillegget legger bla-modus oppå, som i det eldre programmet.
- I Discords vinduer (festede meldinger, innboks) holdes musen over meldingen under NVDA-markøren, slik at knapper som bare vises under musen, som «Hopp», kan nås. Discord må være i forgrunnen.
- Bla-modus fungerer som på en nettside: piltaster, hurtignavigasjonstaster (H for meldinger, D for regioner, B for knapper, K for lenker, E for redigeringsfelt, I for listeelementer), Enter for å aktivere.
- Siden følger Discord av seg selv: nye meldinger, kanalbytter.
- Eldre meldinger lastes når du kommer til toppen av en kanal; lange lister (venner, medlemmer) lastes når du kommer til slutten av dem.
- Enter på en server eller en direktemelding åpner den; på en kanalkategori, slår den sammen eller folder den ut.
- Feilstavede ord spiller NVDAs feillyd mens du skriver.
- Mikrofon og lyd er brytere: trykk X for å komme til dem.
- Komma og Shift+komma hopper til slutten eller starten av en liste eller en melding.
- Hvis Discord fryser, sier NVDA fra om det i stedet for å fryse sammen med det.

## Eldre program

- Kontekstmenyer leses i sin helhet; på glidebryteren for brukervolum endrer venstre og høyre volumet, opp og ned flytter gjennom menyen.
- Serverlisten bytter til fokusmodus av seg selv.

## Oppdateringer

En gang om dagen sjekker tillegget GitHub etter en ny versjon og spør før den installeres. Det er ingen sjekk når det er installert fra Tilleggsbutikken.

## Rapportere et problem

Trykk NVDA+alt+r på elementet der problemet oppstår. Rapporten lagres i `%APPDATA%\nvda\discordAppAccess-reports`; navn og tekster i den er maskert, så den inneholder ikke noe personlig. Send den med en beskrivelse på [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Spørsmål, ideer og tilbakemeldinger er velkomne i [diskusjonene](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Lisens

GNU General Public License version 2. Forfatter: Naxedim.

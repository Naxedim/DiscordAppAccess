# Discord App Access

Gjør begge Discords skrivebordsprogrammer brukbare med NVDA: det nye programmet (Phoenix) og det eldre. Fungerer på alle Discord-språk. Krever NVDA 2025.1 eller nyere.

## To måter å bruke Discord på

Trykk NVDA+alt+n i Discord for å bytte mellom de to, når som helst; NVDA sier hvilken som er på. Valget beholdes etter at NVDA er startet på nytt.

- Tilleggets måte (på som standard): bla-modus, som på en nettside, med alle forbedringene beskrevet nedenfor.
- Discords egen måte: tillegget lager ingen side. Du bruker Discords egne taster (Tab, piltaster, F6), og alle Discords taster når fram til Discord, for eksempel Q, R eller E på en melding.

Samme valg finnes i NVDA-innstillingene, kategorien Discord App Access: «Bruk bla-modus i Discord».

## Taster

Disse tastene fungerer bare i Discord. De kan endres i NVDAs Inndatagester, kategorien Discord.

- NVDA+F5: les hele vinduet på nytt (nytt program).
- NVDA+F7: liste over overskrifter, lenker, knapper og andre elementer (nytt program).
- Escape: lukk dialogen du er i; i meldingsfeltet, tilbake til bla-modus.
- Ctrl+End: i meldingslisten, gå til den siste meldingen.
- Applications eller Shift+F10: menyen til elementet du står på; på et feilstavet ord, rettelsene.
- NVDA+alt+f: list opp stavefeilene i meldingsfeltet.
- NVDA+alt+p: i en talekanal, si pingen; ved to trykk også gjennomsnittet og pakketapet.
- Ctrl+Shift+M og Ctrl+Shift+D: Discords taster for mikrofon og lyd; NVDA sier hva som er endret.
- Ctrl+6: åpne den sjette serveren, på tastaturer der denne tasten gir «-» (fransk AZERTY).
- NVDA+alt+m: tilbake til det siste menyvalget (eldre program).
- NVDA+alt+r: lagre en anonym rapport om gjeldende element.
- NVDA+alt+n: bytt mellom tilleggets måte og Discords egen måte (bla-modus på eller av).

## Innstillinger

I NVDA-innstillingene har kategorien Discord App Access tre alternativer:

- Bruk bla-modus i Discord (på som standard). Når den er av, lager ikke tillegget noen side: du bruker Discords egen tastaturtilgang (Tab, piltaster, F6), og alle Discords taster når fram til Discord, for eksempel Q, R eller E på en melding. NVDA+alt+n gjør det samme.
- Se etter oppdateringer på GitHub én gang om dagen (vises ikke når tillegget kommer fra Add-on Store).
- Tilby også forhåndsversjoner (av som standard; vises ikke når tillegget kommer fra Add-on Store). Forhåndsversjoner er testversjoner som utgis på GitHub før den offisielle versjonen. De er mindre testet og kan ha flere feil enn stabile versjoner.

## Nytt program

- Discords egen tastaturtilgang fungerer: F6 flytter mellom områdene, Tab mellom elementene. Tillegget legger bla-modus oppå, som i det eldre programmet.
- I Discords vinduer (festede meldinger, innboks) holdes musen over meldingen under NVDA-markøren, slik at knapper som bare vises under musen, som «Hopp», kan nås. Discord må være i forgrunnen.
- Bla-modus fungerer som på en nettside: piltaster, hurtignavigasjonstaster (H for meldinger, D for regioner, B for knapper, K for lenker, E for redigeringsfelt, I for listeelementer), Enter for å aktivere.
- Siden følger Discord av seg selv: nye meldinger, kanalbytter.
- Når du bytter kanal, går fokus til meldingsfeltet; der du ikke kan skrive, går markøren til den siste meldingen.
- Eldre meldinger lastes når du kommer til toppen av en kanal; lange lister (venner, medlemmer) lastes når du kommer til slutten av dem.
- Enter på en server eller en direktemelding åpner den; på en kanalkategori, slår den sammen eller folder den ut.
- Feilstavede ord spiller NVDAs feillyd mens du skriver.
- Mikrofon og lyd er brytere: trykk X for å komme til dem.
- Komma og Shift+komma hopper til slutten eller starten av en liste eller en melding.
- Hvis Discord fryser, sier NVDA fra om det i stedet for å fryse sammen med det.

## Eldre program

- Kontekstmenyer leses i sin helhet; på glidebryteren for brukervolum endrer venstre og høyre volumet, opp og ned flytter gjennom menyen.
- Serverlisten bytter til fokusmodus av seg selv.
- Når du bytter kanal, går fokus til meldingsfeltet, ikke til medlemslisten.

## Oppdateringer

En gang om dagen sjekker tillegget GitHub etter en ny versjon og spør før den installeres. Når «Tilby også forhåndsversjoner» er avmerket, tilbyr den også testversjoner og sier det i spørsmålet sitt. Forhåndsversjoner er mindre testet og kan ha flere feil enn stabile versjoner. Det er ingen sjekk når det er installert fra Tilleggsbutikken: butikken oppdaterer det.

## Rapportere et problem

Trykk NVDA+alt+r på elementet der problemet oppstår. Rapporten lagres i `%APPDATA%\nvda\discordAppAccess-reports`. Den er anonym: navn på personer, servere og kanaler, meldinger og tall erstattes med nøytrale koder (m1, m2, 0) før filen lagres. Send den med en beskrivelse på [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Spørsmål, ideer og tilbakemeldinger er velkomne i [diskusjonene](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Lisens

GNU General Public License version 2. Forfatter: Naxedim.

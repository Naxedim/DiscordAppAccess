# Discord App Access

Gjør begge Discords skrivebordsprogrammer brukbare med NVDA: det nye programmet (Phoenix) og det eldre. Fungerer på alle Discord-språk. Krever NVDA 2025.1 eller nyere.

## To måter å bruke Discord på

I det nye programmet trykker du NVDA+alt+n for å bytte mellom de to, når som helst; NVDA sier hvilken som er på. Valget beholdes etter at NVDA er startet på nytt.

- Tilleggets måte (på som standard): nettmodus, som på en nettside, med alle forbedringene beskrevet nedenfor.
- Discords egen måte: tillegget lager ingen side. Du bruker Discords egne taster (Tab, piltaster, F6), og alle Discords taster når fram til Discord, for eksempel Q, R eller E på en melding.

Samme valg finnes i NVDA-innstillingene, kategorien Discord App Access: «Bruk nettmodus i den nye Discord-appen». Det eldre programmet er allerede en nettside: det har alltid nettmodus, og der er NVDA+mellomrom nok for å bruke Discords egne taster.

## Taster

Disse tastene fungerer bare i Discord. De som begynner med NVDA+alt, kan endres: mens du er i Discord, åpne NVDA-menyen, Preferanser, Inndatagester, kategorien Discord.

- NVDA+F5: les hele vinduet på nytt (nytt program).
- NVDA+F7: liste over overskrifter, lenker, knapper og andre elementer (nytt program).
- Escape: lukk dialogen du er i; i meldingsfeltet, tilbake til nettmodus.
- Ctrl+End: i meldingslisten, gå til den siste meldingen.
- Applications eller Shift+F10: menyen til elementet du står på; på et feilstavet ord, rettelsene.
- NVDA+alt+f: list opp stavefeilene i meldingsfeltet.
- NVDA+alt+p: i en talekanal, si pingen; ved to trykk også gjennomsnittet og pakketapet (nytt program).
- NVDA+alt+i: les opp den siste meldingen, deretter de forrige; NVDA+alt+o går tilbake mot den siste. Du blir der du er, også midt i en setning (nytt program).
- NVDA+alt+a: les opp nye meldinger automatisk, eller slutt med det (nytt program).
- NVDA+alt+e: si hvem som skriver (nytt program).
- NVDA+alt+v: sett et anker på kanalen eller serveren du er på, eller fjern det; NVDA+alt+d: liste over ankerne; NVDA+alt+q og NVDA+alt+w: forrige og neste anker (nytt program, eksperimentelt, av som standard).
- Ctrl+Shift+M og Ctrl+Shift+D: Discords taster for mikrofon og lyd; NVDA sier hva som er endret.
- Ctrl+6: åpne den sjette serveren, på tastaturer der denne tasten gir «-» (fransk AZERTY).
- NVDA+alt+m: tilbake til det siste menyvalget (eldre program).
- NVDA+alt+r: lagre en anonym rapport om gjeldende element.
- NVDA+alt+n: bytt mellom tilleggets måte og Discords egen måte, nettmodus på eller av (nytt program).

## Innstillinger

I NVDA-innstillingene har kategorien Discord App Access tolv alternativer og to knapper:

- Bruk nettmodus i den nye Discord-appen (på som standard). Når den er av, lager ikke tillegget noen side: du bruker Discords egen tastaturtilgang (Tab, piltaster, F6), og alle Discords taster når fram til Discord, for eksempel Q, R eller E på en melding. NVDA+alt+n gjør det samme. Det eldre programmet endres ikke.
- Fokus når en kanal åpnes («I meldingsfeltet» som standard): i begge programmene. I en kanal der du ikke kan skrive, leser det første valget opp den siste meldingen.
- Les opp nye meldinger i den åpne kanalen automatisk (av som standard): NVDA sier forfatteren og teksten i hver melding som kommer, mens du blir i meldingsfeltet. I en svært aktiv kanal snakker den ofte. NVDA+alt+a gjør det samme.
- Annonser nye meldinger som (Forfatter og tekst som standard): forfatteren og teksten, bare forfatteren, eller bare en kort lyd.
- Største antall nye meldinger som leses opp på en gang (5 som standard, fra 1 til 20): når det kommer flere samtidig, sier NVDA hvor mange og leser deretter bare de siste.
- Lengde på nye meldinger (Hele meldingen som standard): NVDA stopper lange meldinger etter 100, 200, 500 eller 1000 tegn og sier at meldingen er kuttet. NVDA+alt+i leser alltid hele meldingen.
- Meldingens klokkeslett (Når meldinger leses opp på nytt som standard): sies aldri, sies med NVDA+alt+i og NVDA+alt+o, eller sies alltid, også når en melding kommer.
- Si hvem som skriver i den åpne samtalen (på som standard), som i det eldre programmet.
- Språk for stavekontrollen (Automatisk som standard, språket til NVDA): ett av språkene Windows har en ordbok for.
- Bruk ankere på kanaler og servere (eksperimentelt, av som standard): bare i det nye programmet. Et anker merker en kanal eller en server, slik at du raskt finner den igjen. I listen (NVDA+alt+d) åpner Enter ankeret, også på en annen server, og Delete fjerner det. Listen er et tre: hver server med kanalene sine under. NVDA+alt+q og NVDA+alt+w flytter bare fokus, mellom ankerne på den åpne serveren. Du blir aldri koblet til en talekanal: fokus går dit, og du trykker selv Enter. Ankerne lagres bare på datamaskinen din.
- Se etter oppdateringer på GitHub automatisk (vises ikke når tillegget kommer fra Add-on Store).
- Tilby også forhåndsversjoner (av som standard; vises ikke når tillegget kommer fra Add-on Store). Forhåndsversjoner er testversjoner som utgis på GitHub før den offisielle versjonen. De er mindre testet og kan ha flere feil enn stabile versjoner.
- Se etter en stabil versjon og Se etter en forhåndsversjon: to knapper som sjekker GitHub med en gang (vises ikke når tillegget kommer fra Add-on Store).

## Nytt program

- Discords egen tastaturtilgang fungerer: F6 flytter mellom områdene, Tab mellom elementene. Tillegget legger nettmodus oppå, som i det eldre programmet.
- I Discords vinduer (festede meldinger, innboks) holdes musen over meldingen under NVDA-markøren, slik at knapper som bare vises under musen, som «Hopp», kan nås. Discord må være i forgrunnen.
- Nettmodus fungerer som på en nettside: piltaster, hurtignavigasjonstaster (H for meldinger, D for regioner, B for knapper, K for lenker, E for redigeringsfelt, I for listeelementer), Enter for å aktivere.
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
- Når du bytter kanal, går fokus til meldingsfeltet, ikke til medlemslisten, og nettmodus forblir på: trykk Enter for å skrive.

## Oppdateringer

Hver gang NVDA starter, og deretter hver tredje time, sjekker tillegget GitHub etter en ny versjon og spør før den installeres: nå, i morgen, om 3 dager eller om 7 dager. Lukkes spørsmålet, utsettes det i én dag. Når «Tilby også forhåndsversjoner» er avmerket, tilbyr den også testversjoner og sier det i spørsmålet sitt. Forhåndsversjoner er mindre testet og kan ha flere feil enn stabile versjoner. Det er ingen sjekk når det er installert fra Tilleggsbutikken: butikken oppdaterer det.

## Rapportere et problem

Trykk NVDA+alt+r på elementet der problemet oppstår. Rapporten lagres i `%APPDATA%\nvda\discordAppAccess-reports`. Den er anonym: navn på personer, servere og kanaler, meldinger og tall erstattes med nøytrale koder (m1, m2, 0) før filen lagres. Send den med en beskrivelse på [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Spørsmål, ideer og tilbakemeldinger er velkomne i [diskusjonene](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Lisens

GNU General Public License version 2. Forfatter: Naxedim.

## Versjonsmerknader

Den nyeste versjonen står først.

### 1.5.1

#### Nytt

- Nytt program: du velger hvordan nye meldinger annonseres (forfatter og tekst, bare forfatter eller en lyd), hvor mange som leses opp på en gang, og hvor lange de kan være.
- Nytt program: du velger når klokkeslettet til meldingene sies.
- Nytt program: du velger språket for stavekontrollen.
- Begge programmene: du velger hvor fokus går når en kanal åpnes (meldingsfeltet, den siste meldingen eller der Discord setter det).
- Nytt program, eksperimentelt: ankere på kanaler og servere, for å finne dem raskt igjen. Slå dem på i innstillingene.

#### Rettet

- Nytt program: et feilstavet ord erstattes raskere etter at du har valgt rettelsen.

### 1.5.0

#### Nytt

- Nytt program: NVDA kan lese opp nye meldinger i den åpne kanalen når de kommer. Av som standard; NVDA+alt+a slår det på eller av.
- Nytt program: NVDA+alt+i og NVDA+alt+o leser opp de siste meldingene på nytt uten å forlate meldingsfeltet.
- Nytt program: NVDA sier hvem som skriver, som i det eldre programmet; NVDA+alt+e sier det på forespørsel.
- Eldre program: NVDA+alt+n og NVDA+alt+p sier at de gjelder det nye programmet.

#### Rettet

- Nytt program: etter NVDA+alt+n virker nettmodus med en gang.
- Nytt program: når du bytter kanal, går fokus til meldingsfeltet uten å bli tatt fra deg hvis du allerede holder på med noe annet.
- Nytt program: når Discord har frosset, venter NVDA ikke lenger sammen med det og sier at Discord ikke svarer.
- Nytt program: teksten du nettopp sendte, leses ikke lenger en gang til.
- Nytt program: K, B og F setter markøren på selve elementet, ikke lenger rett foran det.
- Nytt program: NVDA+F7 sorterer overskrifter etter nivå og virker på det valgte elementet selv om siden har endret seg.
- Nytt program: Les alt ruller ikke lenger i meldingene mens de leses.
- Nytt program: tilbakegangen til de nyeste meldingene stopper så snart du gjør noe annet.
- Nytt program: ved to trykk leser NVDA+alt+p bare detaljene om taleforbindelsen.
- Nytt program: NVDA+alt+r skriver alltid en rapport, også når siden ikke kan leses.
- Begge programmene: det ses nå faktisk etter oppdateringer hver tredje time, og på nytt etter 5 minutter når det ikke er noe nettverk.
- Begge programmene: når en oppdatering tilbys, står fokus på I morgen, slik at et trykk på Enter i det øyeblikket ikke installerer den; spørsmålet sies på nytt når du går tilbake til vinduet.
- Begge programmene: en oppdatering som allerede er installert, tilbys ikke igjen før NVDA startes på nytt.

### 1.4.2

#### Nytt

- Nytt program: raskere lesing; en ny melding eller en reaksjon oppdaterer bare den delen av vinduet der den skjer.
- Nytt program: søkefeltene (serversøk, Ctrl+K, emoji) er redigeringsfelt; E-tasten går til dem.
- Nytt program: NVDA+alt+p sier pingen med en gang; ved to trykk også gjennomsnittet og pakketapet.
- Nytt program: D-tasten når alle områdene i Discord, og den åpne kanalen annonseres som gjeldende side.
- Nytt program: et menyvalg som åpner andre valg, annonseres som en undermeny.
- Eldre program: når du bytter kanal, går fokus til meldingsfeltet i stedet for medlemslisten.
- Eldre program: når du bytter kanal, forblir nettmodus på i meldingsfeltet; trykk Enter for å skrive.
- Eldre program: NVDA+alt+n og innstillingen for nettmodus gjelder ikke lenger for det; det har alltid nettmodus.
- Begge programmene: der du ikke kan skrive, går markøren til den siste meldingen, og NVDA leser den.
- Begge programmene: to knapper i innstillingene for å se etter en stabil versjon eller en forhåndsversjon.
- Begge programmene: det ses etter oppdateringer hver gang NVDA starter, og hver tredje time; spørsmålet kan utsettes i 1, 3 eller 7 dager, og lukkes det, utsettes det i én dag.
- Begge programmene: rapportene beholder ingenting av tekstene, ikke engang lengden på ordene.
- Denne veiledningen har versjonsmerknader.

#### Rettet

- Nytt program: når du bytter kanal, går fokus mer pålitelig til meldingsfeltet.
- Nytt program: Ctrl+End i meldingslisten går alltid til den siste meldingen, og mye raskere.
- Nytt program: ingen ord i en melding forsvinner eller kuttes lenger.
- Nytt program: meldinger i innboksen leses med klokkeslett, og navnet leses ikke lenger to ganger.
- Nytt program: når elementet under markøren forsvinner, blir markøren værende nær det samme stedet.
- Nytt program: Applications-tasten åpner menyen til riktig element selv når det er utenfor skjermen, og går så tilbake til samme sted.
- Nytt program: aktiviteter, serveretiketter og lenkekort leses i sin helhet.

### 1.4.0

#### Nytt

- Begge programmene: NVDA+alt+n bytter mellom tilleggets nettmodus og Discords egen tastaturtilgang.
- Begge programmene: kategorien Discord App Access i NVDA-innstillingene.
- Begge programmene: denne veiledningen, på Discords 30 språk.
- Begge programmene: rapportene er anonyme.
- Nytt program: når du bytter server eller kanal, går fokus til meldingsfeltet.
- Nytt program: etter at du har rullet opp, går en knapp etter meldingslisten tilbake til de nyeste meldingene; Ctrl+End gjør det samme.
- Nytt program: komma og Shift+komma hopper til slutten eller starten av en liste eller en melding.
- Nytt program: Ctrl+6 åpner den sjette serveren på tastaturer der denne tasten gir «-».
- Nytt program: Enter slår sammen eller folder ut en kanalkategori og åpner knapper som har en meny.
- Nytt program: Escape lukker innboksen, innstillingene og andre dialoger; i meldingsfeltet går den tilbake til nettmodus.
- Nytt program: knapper som bare vises under musen, som «Hopp», kan nås.
- Nytt program: NVDA+alt+p sier pingen i en talekanal.
- Nytt program: hvis Discord fryser, sier NVDA fra om det i stedet for å fryse sammen med det.

#### Rettet

- Nytt program: skriving i meldingsfeltet henger ikke lenger.
- Nytt program: meldinger med flere linjer leses i sin helhet, linje for linje.
- Nytt program: en melding som følger en annen fra samme person, sier klokkeslettet sitt.
- Nytt program: teksten i en redigert melding leses ikke lenger som en overskrift.
- Nytt program: eldre meldinger og lange lister (venner, medlemmer) lastes helt inn mens du leser dem.
- Nytt program: uleste direktemeldinger øverst i serverlisten står én per linje, og hver av dem kan åpnes.
- Nytt program: Enter kan ikke lenger sende et utkast ved en feil.
- Nytt program: etter at en melding er sendt, settes ikke det siste ordet lenger sammen med det første ordet i den neste.
- Nytt program: samtalens varighet avbryter ikke lenger talen.
- Nytt program: i innstillingene annonseres den valgte radioknappen som merket, og verdier leses én gang.

### 1.3.1

#### Nytt

- Begge programmene: NVDA+alt+f lister opp stavefeilene i meldingsfeltet.
- Nytt program: feilstavede ord spiller en lyd mens du skriver, og Applications-tasten foreslår rettelser.
- Nytt program: eldre meldinger lastes når du kommer til toppen av en kanal.

#### Rettet

- Nytt program: i meldingsfeltet åpner Applications-tasten menyen til ordet ved markøren.
- Nytt program: teksten i meldingsfeltet leses bare én gang.

### 1.3.0

#### Nytt

- Støtte for det nye Discord-programmet (Phoenix): nettmodus som på en nettside, med hurtignavigasjonstaster, overskrifter og regioner, på en side som følger Discord av seg selv.
- Nytt program: Enter på en server eller en direktemelding åpner den.
- Nytt program: mikrofon og lyd er brytere; Ctrl+Shift+M og Ctrl+Shift+D sier hva som er endret.
- Nytt program: Applications-tasten åpner menyen til elementet du står på.

### 1.2.1

#### Rettet

- Spørsmålet om oppdatering fryser ikke lenger NVDA, og det leses før knappene sine.

### 1.2.0

#### Rettet

- Tillegget fungerer sammen med tillegget Discord Message Hotkeys.

### 1.1.0

#### Nytt

- Tillegget ser etter oppdateringer én gang om dagen; du kan installere med en gang, eller bli spurt igjen i morgen eller om 7 dager.

### 1.0.0

Første offentlige versjon, for det eldre programmet.

#### Nytt

- Kontekstmenyer leses i sin helhet; på glidebryteren for brukervolum flytter opp og ned gjennom menyen.
- Serverlisten bytter til fokusmodus av seg selv.
- Knappene for kamera, skjermdeling og aktivitet sier hva de gjør.
- Tillegget snakker Discords 30 språk og ser etter oppdateringer på GitHub.

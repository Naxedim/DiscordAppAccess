# Discord App Access

Gør begge Discords skrivebordsprogrammer brugbare med NVDA: det nye program (Phoenix) og det ældre. Virker på alle Discords sprog. Kræver NVDA 2025.1 eller nyere.

## To måder at bruge Discord på

I det nye program kan du trykke på NVDA+alt+n for at skifte mellem de to, når som helst; NVDA siger, hvilken der er slået til. Valget bevares, når NVDA genstarter.

- Tilføjelsens måde (slået til som standard): gennemsynstilstand som på en webside, med alle forbedringerne nedenfor.
- Discords egen måde: tilføjelsen laver ingen side. Du bruger Discords egne taster (Tab, piletaster, F6), og alle Discords taster når frem til Discord, for eksempel Q, R eller E på en besked.

Samme valg findes i NVDA's indstillinger, kategorien Discord App Access: „Brug gennemsynstilstand i den nye Discord-app“. Det ældre program er allerede en webside: det beholder altid gennemsynstilstand, og der er NVDA+mellemrum nok til at bruge Discords egne taster.

## Taster

Disse taster virker kun i Discord. Dem, der begynder med NVDA+alt, kan ændres: mens du er i Discord, skal du åbne NVDA-menuen, Opsætning, Håndter kommandoer, kategorien Discord.

- NVDA+F5: læs hele vinduet igen (nyt program).
- NVDA+F7: liste over overskrifter, links, knapper og andre elementer (nyt program).
- Escape: luk den dialog, du er i; i beskedfeltet tilbage til gennemsynstilstand.
- Ctrl+End: i beskedlisten, gå til den seneste besked.
- Applikationer eller Skift+F10: menu for det element, du er på; på et forkert stavet ord vises rettelserne.
- NVDA+alt+f: vis stavefejlene i beskedfeltet.
- NVDA+alt+p: i en talekanal, sig pinget; ved to tryk også gennemsnittet og pakketabet (nyt program).
- NVDA+alt+i: læs den seneste besked op, derefter de forrige; NVDA+alt+o går tilbage mod den seneste. Du bliver, hvor du er, også midt i en sætning (nyt program).
- NVDA+alt+a: læs nye beskeder op automatisk, eller hold op med det (nyt program).
- NVDA+alt+e: sig, hvem der skriver (nyt program).
- NVDA+alt+v: sæt et bogmærke på den kanal eller server, du er på, eller fjern det; NVDA+alt+d: liste over bogmærkerne; NVDA+alt+q og NVDA+alt+w: forrige og næste bogmærke (nyt program, eksperimentel, slået fra som standard).
- Ctrl+Skift+M og Ctrl+Skift+D: Discords taster til mikrofon og lyd; NVDA siger, hvad der er ændret.
- Ctrl+6: åbn den 6. server, på tastaturer hvor denne tast giver "-" (fransk AZERTY).
- NVDA+alt+m: tilbage til den sidste menuindstilling (ældre program).
- NVDA+alt+r: gem en anonym rapport om det aktuelle element.
- NVDA+alt+n: skift mellem tilføjelsens måde og Discords egen måde, gennemsynstilstand slået til eller fra (nyt program).

## Indstillinger

I NVDA's indstillinger har kategorien Discord App Access tolv valgmuligheder og to knapper:

- Brug gennemsynstilstand i den nye Discord-app (slået til som standard). Når den er slået fra, laver tilføjelsen ingen side: du bruger Discords egen tastaturadgang (Tab, piletaster, F6), og alle Discords taster når frem til Discord, for eksempel Q, R eller E på en besked. NVDA+alt+n gør det samme. Det ældre program ændres ikke.
- Fokus når en kanal åbnes ("I beskedfeltet" som standard): i begge programmer. I en kanal, hvor du ikke kan skrive, læser det første valg den seneste besked op.
- Læs nye beskeder i den åbne kanal op automatisk (slået fra som standard): NVDA siger forfatteren og teksten på hver besked, der kommer, mens du bliver i beskedfeltet. I en meget aktiv kanal taler den ofte. NVDA+alt+a gør det samme.
- Oplys nye beskeder som (Forfatter og tekst som standard): forfatteren og teksten, kun forfatteren, eller kun en kort lyd.
- Højeste antal nye beskeder, der læses op på én gang (5 som standard, fra 1 til 20): når der kommer flere samtidig, siger NVDA hvor mange og læser derefter kun de sidste op.
- Længde på nye beskeder (Hele beskeden som standard): NVDA stopper lange beskeder efter 100, 200, 500 eller 1000 tegn og siger, at beskeden er afkortet. NVDA+alt+i læser altid hele beskeden op.
- Beskedens tidspunkt (Når beskeder læses op igen som standard): siges aldrig, siges med NVDA+alt+i og NVDA+alt+o, eller siges altid, også når en besked kommer.
- Sig, hvem der skriver i den åbne samtale (slået til som standard), som i det ældre program.
- Sprog for stavekontrol (Automatisk som standard, NVDA's sprog): et af de sprog, som Windows har en ordbog til.
- Brug bogmærker på kanaler og servere (eksperimentel, slået fra som standard): kun i det nye program. Et bogmærke markerer en kanal eller en server, så du hurtigt kan finde den igen. På listen (NVDA+alt+d) åbner Enter bogmærket, også på en anden server, og Delete fjerner det. Listen er et træ: hver server med sine kanaler under. NVDA+alt+q og NVDA+alt+w flytter kun fokus mellem den åbne servers bogmærker. Du kommer aldrig automatisk ind i en talekanal: fokus går til den, og du trykker på Enter. Bogmærker gemmes kun på din computer.
- Søg automatisk efter opdateringer på GitHub (vises ikke, når tilføjelsen kommer fra Add-on Store).
- Tilbyd også prøveversioner (slået fra som standard; vises ikke, når tilføjelsen kommer fra Add-on Store). Forhåndsversioner er testversioner, der udgives på GitHub før den officielle version. De er mindre testet og kan have flere fejl end stabile versioner.
- Søg efter en stabil version og Søg efter en prøveversion: to knapper, der straks søger på GitHub (vises ikke, når tilføjelsen kommer fra Add-on Store).

## Nyt program

- Discords egen tastaturadgang virker: F6 skifter mellem områderne, Tab mellem elementerne. Tilføjelsen lægger gennemsynstilstand oveni, som i det ældre program.
- I Discords vinduer (fastgjorte beskeder, indbakke) holdes musen over beskeden under NVDA-markøren, så knapper, der kun vises under musen, som „Gå til“, kan nås. Discord skal være i forgrunden.
- Gennemsynstilstand virker som på en webside: piletaster, hurtignavigationstaster (H for beskeder, D for områder, B for knapper, K for links, E for redigeringsfelter, I for listeelementer), Enter for at aktivere.
- Siden følger Discord af sig selv: nye beskeder, kanalskift.
- Når du skifter kanal, går fokus til beskedfeltet; hvor du ikke kan skrive, går markøren til den seneste besked.
- Ældre beskeder indlæses, når du når toppen af en kanal; lange lister (venner, medlemmer) indlæses, når du når deres slutning.
- Enter på en server eller en direkte besked åbner den; på en kanalkategori folder den sammen eller ud.
- Forkert stavede ord afspiller NVDA's fejllyd, mens du skriver.
- Mikrofon og lyd er kontakter: tryk på X for at komme til dem.
- Komma og Shift+komma springer til slutningen eller starten af en liste eller en besked.
- Hvis Discord fryser, siger NVDA det i stedet for at fryse med.

## Ældre program

- Kontekstmenuer læses i deres helhed; på brugerens lydstyrkeskyder ændrer venstre og højre lydstyrken, op og ned flytter rundt i menuen.
- Serverlisten skifter af sig selv til fokustilstand.
- Når du skifter kanal, går fokus til beskedfeltet, ikke til medlemslisten, og gennemsynstilstand forbliver slået til: tryk på Enter for at skrive.

## Opdateringer

Hver gang NVDA starter, og derefter hver tredje time, søger tilføjelsen på GitHub efter en ny version og spørger, før den installeres: nu, i morgen, om 3 dage eller om 7 dage. Lukkes spørgsmålet, udskydes det en dag. Når „Tilbyd også prøveversioner“ er markeret, tilbyder den også testversioner og siger det i sit spørgsmål. Forhåndsversioner er mindre testet og kan have flere fejl end stabile versioner. Der søges ikke, når den er installeret fra Add-on Store: det er Store, der opdaterer den.

## Rapportering af et problem

Tryk på NVDA+alt+r på det element, hvor problemet opstår. Rapporten gemmes i `%APPDATA%\nvda\discordAppAccess-reports`. Den er anonym: navne på personer, servere og kanaler, beskeder og tal erstattes af neutrale koder (m1, m2, 0), før filen gemmes. Send den med en beskrivelse på [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Spørgsmål, idéer og kommentarer er velkomne i [diskussionerne](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licens

GNU General Public License version 2. Forfatter: Naxedim.

## Udgivelsesnoter

Den nyeste version står først.

### 1.5.1

#### Nyt

- Nyt program: du vælger, hvordan nye beskeder oplyses (forfatter og tekst, kun forfatter eller en lyd), hvor mange der læses op på én gang, og hvor lange de må være.
- Nyt program: du vælger, hvornår beskedernes tidspunkt siges.
- Nyt program: du vælger sproget for stavekontrollen.
- Begge programmer: du vælger, hvor fokus går hen, når en kanal åbnes (beskedfeltet, den seneste besked, eller hvor Discord sætter det).
- Nyt program, eksperimentel: bogmærker på kanaler og servere, så du hurtigt finder dem igen. Slå dem til i indstillingerne.

#### Rettet

- Nyt program: et forkert stavet ord erstattes hurtigere, efter at du har valgt rettelsen.

### 1.5.0

#### Nyt

- Nyt program: NVDA kan læse nye beskeder i den åbne kanal op, når de kommer. Slået fra som standard; NVDA+alt+a slår det til eller fra.
- Nyt program: NVDA+alt+i og NVDA+alt+o læser de seneste beskeder op igen uden at forlade beskedfeltet.
- Nyt program: NVDA siger, hvem der skriver, som i det ældre program; NVDA+alt+e siger det på forespørgsel.
- Ældre program: NVDA+alt+n og NVDA+alt+p siger, at de er til det nye program.

#### Rettet

- Nyt program: efter NVDA+alt+n virker gennemsynstilstand med det samme.
- Nyt program: når du skifter kanal, går fokus til beskedfeltet uden at blive taget fra dig, hvis du allerede er i gang med noget andet.
- Nyt program: når Discord er frosset, venter NVDA ikke længere sammen med det og siger, at Discord ikke svarer.
- Nyt program: den tekst, du lige har sendt, læses ikke længere op igen.
- Nyt program: K, B og F sætter markøren på selve elementet, ikke længere lige før det.
- Nyt program: NVDA+F7 sorterer overskrifter efter niveau og virker på det valgte element, selv om siden har ændret sig.
- Nyt program: Sig alt ruller ikke længere i beskederne, mens de læses op.
- Nyt program: tilbagevenden til de seneste beskeder stopper, så snart du gør noget andet.
- Nyt program: ved to tryk læser NVDA+alt+p kun detaljerne om taleforbindelsen.
- Nyt program: NVDA+alt+r skriver altid en rapport, også når siden ikke kan læses.
- Begge programmer: der søges nu virkelig efter opdateringer hver 3. time, og igen efter 5 minutter, når der ikke er netværk.
- Begge programmer: når en opdatering tilbydes, er fokus på I morgen, så et tryk på Enter i det øjeblik ikke installerer den; spørgsmålet siges igen, når du vender tilbage til dets vindue.
- Begge programmer: en allerede installeret opdatering tilbydes ikke igen, før NVDA genstarter.

### 1.4.2

#### Nyt

- Nyt program: hurtigere oplæsning; en ny besked eller en reaktion opdaterer kun den del af vinduet, hvor den sker.
- Nyt program: søgefelterne (søgning på serveren, Ctrl+K, emoji) er redigeringsfelter; E-tasten går til dem.
- Nyt program: NVDA+alt+p siger pinget med det samme; ved to tryk også gennemsnittet og pakketabet.
- Nyt program: D-tasten når alle områder i Discord, og den åbne kanal oplyses som aktuel side.
- Nyt program: en menuindstilling, der åbner andre indstillinger, oplyses som en undermenu.
- Ældre program: når du skifter kanal, går fokus til beskedfeltet i stedet for medlemslisten.
- Ældre program: når du skifter kanal, forbliver gennemsynstilstand slået til i beskedfeltet; tryk på Enter for at skrive.
- Ældre program: NVDA+alt+n og indstillingen for gennemsynstilstand gælder ikke længere for det; det beholder altid gennemsynstilstand.
- Begge programmer: hvor du ikke kan skrive, går markøren til den seneste besked, og NVDA læser den.
- Begge programmer: to knapper i indstillingerne til at søge efter en stabil opdatering eller en prøveversion.
- Begge programmer: der søges efter opdateringer, hver gang NVDA starter, og hver tredje time; spørgsmålet kan udskydes 1, 3 eller 7 dage, og lukkes det, udskydes det en dag.
- Begge programmer: rapporterne beholder intet af teksterne, ikke engang ordenes længde.
- Denne vejledning har udgivelsesnoter.

#### Rettet

- Nyt program: når du skifter kanal, går fokus mere pålideligt til beskedfeltet.
- Nyt program: Ctrl+End i beskedlisten går altid til den seneste besked, og meget hurtigere.
- Nyt program: intet ord i en besked går længere tabt eller bliver skåret af.
- Nyt program: beskeder i indbakken læses med deres tidspunkt, og navnet læses ikke længere to gange.
- Nyt program: når elementet under markøren forsvinder, bliver markøren nær dets plads.
- Nyt program: Applikationer-tasten åbner menuen for det rigtige element, selv når det er uden for skærmen, og går derefter tilbage til samme sted.
- Nyt program: aktiviteter, servertags og linkkort læses i deres helhed.

### 1.4.0

#### Nyt

- Begge programmer: NVDA+alt+n skifter mellem tilføjelsens gennemsynstilstand og Discords egen tastaturadgang.
- Begge programmer: kategorien Discord App Access i NVDA's indstillinger.
- Begge programmer: denne vejledning på Discords 30 sprog.
- Begge programmer: rapporterne er anonyme.
- Nyt program: når du skifter server eller kanal, går fokus til beskedfeltet.
- Nyt program: når du har rullet op, fører en knap efter beskedlisten tilbage til de nyeste beskeder; Ctrl+End gør det samme.
- Nyt program: komma og Shift+komma springer til slutningen eller starten af en liste eller en besked.
- Nyt program: Ctrl+6 åbner den 6. server på tastaturer, hvor denne tast giver "-".
- Nyt program: Enter folder en kanalkategori sammen eller ud og åbner knapper, der har en menu.
- Nyt program: Escape lukker indbakken, indstillingerne og andre dialoger; i beskedfeltet går den tilbage til gennemsynstilstand.
- Nyt program: knapper, der kun vises under musen, som „Gå til“, kan nås.
- Nyt program: NVDA+alt+p siger pinget i en talekanal.
- Nyt program: hvis Discord fryser, siger NVDA det i stedet for at fryse med.

#### Rettet

- Nyt program: der er ikke længere forsinkelse, når du skriver i beskedfeltet.
- Nyt program: beskeder på flere linjer læses i deres helhed, linje for linje.
- Nyt program: en besked, der følger efter en anden fra samme person, siger sit tidspunkt.
- Nyt program: teksten i en redigeret besked læses ikke længere som en overskrift.
- Nyt program: ældre beskeder og lange lister (venner, medlemmer) indlæses fuldstændigt, mens du læser dem.
- Nyt program: ulæste direkte beskeder øverst på serverlisten står én pr. linje, og hver enkelt kan åbnes.
- Nyt program: Enter kan ikke længere sende en kladde ved en fejl.
- Nyt program: når du har sendt en besked, sættes dens sidste ord ikke længere sammen med det første ord i den næste.
- Nyt program: opkaldets varighed afbryder ikke længere talen.
- Nyt program: i indstillingerne oplyses den valgte radioknap som markeret, og værdier læses kun én gang.

### 1.3.1

#### Nyt

- Begge programmer: NVDA+alt+f viser stavefejlene i beskedfeltet.
- Nyt program: forkert stavede ord afspiller en lyd, mens du skriver, og Applikationer-tasten foreslår rettelser.
- Nyt program: ældre beskeder indlæses, når du når toppen af en kanal.

#### Rettet

- Nyt program: i beskedfeltet åbner Applikationer-tasten menuen for ordet ved markøren.
- Nyt program: teksten i beskedfeltet læses kun én gang.

### 1.3.0

#### Nyt

- Understøttelse af det nye Discord-program (Phoenix): gennemsynstilstand som på en webside, med hurtignavigationstaster, overskrifter og områder, på en side, der følger Discord af sig selv.
- Nyt program: Enter på en server eller en direkte besked åbner den.
- Nyt program: mikrofon og lyd er kontakter; Ctrl+Skift+M og Ctrl+Skift+D siger, hvad der er ændret.
- Nyt program: Applikationer-tasten åbner menuen for det element, du er på.

### 1.2.1

#### Rettet

- Spørgsmålet om opdatering får ikke længere NVDA til at fryse, og det læses før knapperne.

### 1.2.0

#### Rettet

- Tilføjelsen virker sammen med tilføjelsen Discord Message Hotkeys.

### 1.1.0

#### Nyt

- Tilføjelsen søger efter opdateringer én gang om dagen; du kan installere med det samme eller blive spurgt igen i morgen eller om 7 dage.

### 1.0.0

Første offentlige version, til det ældre program.

#### Nyt

- Kontekstmenuer læses i deres helhed; på brugerens lydstyrkeskyder flytter op og ned rundt i menuen.
- Serverlisten skifter af sig selv til fokustilstand.
- Knapperne til kamera, skærmdeling og aktiviteter siger, hvad de gør.
- Tilføjelsen taler Discords 30 sprog og søger efter opdateringer på GitHub.

# Discord App Access

Gör båda Discords skrivbordsappar användbara med NVDA: den nya appen (Phoenix) och den äldre. Fungerar på alla språk i Discord. Kräver NVDA 2025.1 eller senare.

## Två sätt att använda Discord

I den nya appen trycker du på NVDA+alt+n för att växla mellan de två, när som helst; NVDA säger vilket som är på. Valet behålls när NVDA startas om.

- Tilläggets sätt (på som standard): läsläge, som på en webbsida, med alla förbättringar som beskrivs nedan.
- Discords eget sätt: tillägget skapar ingen sida. Du rör dig med Discords egna tangenter (Tab, piltangenter, F6), och alla Discords tangenter når Discord, till exempel Q, R eller E på ett meddelande.

Samma val finns i NVDA:s inställningar, kategorin Discord App Access: ”Använd läsläge i den nya Discord-appen”. Den äldre appen är redan en webbsida: den behåller alltid läsläget, och där räcker NVDA+blanksteg för att använda Discords egna tangenter.

## Tangenter

Dessa tangenter fungerar bara i Discord. De som börjar med NVDA+alt kan ändras: öppna NVDA-menyn när du är i Discord, välj Inställningar, Inmatningsgester, kategorin Discord.

- NVDA+F5: läs hela fönstret igen (nya appen).
- NVDA+F7: lista över rubriker, länkar, knappar och andra element (nya appen).
- Escape: stäng dialogrutan du är i; i meddelandefältet, tillbaka till läsläge.
- Ctrl+End: i meddelandelistan, gå till det senaste meddelandet.
- Applications eller Skift+F10: meny för elementet du står på; på ett felstavat ord, rättelserna.
- NVDA+alt+f: lista stavfelen i meddelandefältet.
- NVDA+alt+p: i en röstkanal, säg pingen; vid två tryck även genomsnittet och paketförlusten (nya appen).
- NVDA+alt+i: läs upp det senaste meddelandet, sedan de tidigare; NVDA+alt+o går tillbaka mot det senaste. Du stannar där du är, även mitt i en mening (nya appen).
- NVDA+alt+a: läs upp nya meddelanden automatiskt, eller sluta med det (nya appen).
- NVDA+alt+e: säg vem som skriver (nya appen).
- NVDA+alt+v: sätt ett ankare på kanalen eller servern där du är, eller ta bort det; NVDA+alt+d: lista över ankarna; NVDA+alt+q och NVDA+alt+w: föregående och nästa ankare (nya appen, experimentellt, av som standard).
- Ctrl+Skift+M och Ctrl+Skift+D: Discords tangenter för mikrofon och ljud; NVDA säger vad som ändrades.
- Ctrl+6: öppna den sjätte servern, på tangentbord där den här tangenten ger "-" (franskt AZERTY).
- NVDA+alt+m: tillbaka till det sista menyalternativet (äldre appen).
- NVDA+alt+r: spara en anonym rapport om det aktuella elementet.
- NVDA+alt+n: växla mellan tilläggets sätt och Discords eget sätt, läsläge på eller av (nya appen).

## Inställningar

I NVDA:s inställningar har kategorin Discord App Access tolv alternativ och två knappar:

- Använd läsläge i den nya Discord-appen (på som standard). När det är av skapar tillägget ingen sida: du använder Discords egen tangentbordsåtkomst (Tab, piltangenter, F6), och alla Discords tangenter når Discord, till exempel Q, R eller E på ett meddelande. NVDA+alt+n gör detsamma. Den äldre appen ändras inte.
- Fokus när en kanal öppnas (”I meddelandefältet” som standard): i båda apparna. I en kanal där du inte kan skriva läser det första valet upp det senaste meddelandet.
- Läs upp nya meddelanden i den öppna kanalen automatiskt (av som standard): NVDA säger författaren och texten för varje meddelande som kommer, medan du stannar i meddelandefältet. I en mycket aktiv kanal talar det ofta. NVDA+alt+a gör samma sak.
- Meddela nya meddelanden som (”Författare och text” som standard): författaren och texten, endast författaren eller bara ett kort ljud.
- Högsta antal nya meddelanden som läses upp på en gång (5 som standard, från 1 till 20): när fler kommer samtidigt säger NVDA hur många och läser sedan bara upp de sista.
- Längd på nya meddelanden (”Hela meddelandet” som standard): NVDA avbryter långa meddelanden efter 100, 200, 500 eller 1000 tecken och säger att meddelandet har kapats. NVDA+alt+i läser alltid upp hela meddelandet.
- Meddelandets tid (”När meddelanden läses upp igen” som standard): sägs aldrig, sägs med NVDA+alt+i och NVDA+alt+o, eller sägs alltid, även när ett meddelande kommer.
- Säg vem som skriver i den öppna konversationen (på som standard), som i den äldre appen.
- Språk för stavningskontrollen (”Automatiskt” som standard, alltså NVDA:s språk): ett av de språk som Windows har en ordlista för.
- Använd ankare på kanaler och servrar (experimentellt, av som standard): endast nya appen. Ett ankare markerar en kanal eller en server så att du snabbt hittar den igen. I listan (NVDA+alt+d) öppnar Enter ankaret, även på en annan server, och Delete tar bort det. Listan är ett träd: varje server med sina kanaler under. NVDA+alt+q och NVDA+alt+w flyttar bara fokus, mellan ankarna på den öppna servern. Du ansluts aldrig till en röstkanal automatiskt: fokus går till den, och du trycker på Enter. Ankarna sparas bara på din dator.
- Sök efter uppdateringar på GitHub automatiskt (visas inte när tillägget kommer från tilläggsbutiken Add-on Store).
- Erbjud även förhandsversioner (av som standard; visas inte när tillägget kommer från tilläggsbutiken Add-on Store). Förhandsversioner är testversioner som publiceras på GitHub före den officiella versionen. De är mindre testade och kan ha fler fel än stabila versioner.
- Sök efter en stabil version och Sök efter en förhandsversion: två knappar som söker på GitHub direkt (visas inte när tillägget kommer från tilläggsbutiken Add-on Store).

## Nya appen

- Discords egen tangentbordsåtkomst fungerar: F6 flyttar mellan områdena, Tab mellan elementen. Tillägget lägger läsläge ovanpå, som i den äldre appen.
- I Discords fönster (fästa meddelanden, inkorg) hålls musen över meddelandet under NVDA-markören, så att knappar som bara visas under musen, som ”Hoppa”, kan nås. Discord måste vara i förgrunden.
- Läsläge fungerar som på en webbsida: piltangenter, snabbnavigeringstangenter (H för meddelanden, D för regioner, B för knappar, K för länkar, E för redigeringsfält, I för listobjekt), Enter för att aktivera.
- Sidan följer Discord automatiskt: nya meddelanden, kanalbyten.
- När du byter kanal går fokus till meddelandefältet; där du inte kan skriva går markören till det senaste meddelandet.
- Äldre meddelanden läses in när du når toppen av en kanal; långa listor (vänner, medlemmar) läses in när du når slutet.
- Enter på en server eller ett direktmeddelande öppnar det; på en kanalkategori fälls den ihop eller ut.
- Felstavade ord spelar upp NVDA:s felljud medan du skriver.
- Mikrofon och ljud är omkopplare: tryck på X för att komma till dem.
- Komma och Skift+komma hoppar till slutet eller början av en lista eller ett meddelande.
- Om Discord hänger sig säger NVDA det i stället för att hänga sig med.

## Äldre appen

- Snabbmenyer läses upp i sin helhet; på reglaget för användarvolym ändrar vänster och höger volymen, upp och ner flyttar genom menyn.
- Serverlistan växlar automatiskt till fokusläge.
- När du byter kanal går fokus till meddelandefältet, inte till medlemslistan, och läsläget förblir på: tryck på Enter för att skriva.

## Uppdateringar

Varje gång NVDA startar, och sedan var tredje timme, letar tillägget efter en ny version på GitHub och frågar innan den installeras: nu, i morgon, om 3 dagar eller om 7 dagar. Stängs frågan skjuts den upp en dag. Med ”Erbjud även förhandsversioner” ibockat erbjuder det även testversioner och säger det i sin fråga. Förhandsversioner är mindre testade och kan ha fler fel än stabila versioner. Ingen kontroll sker när det installerades från Add-on Store: Store uppdaterar det.

## Rapportera ett problem

Tryck NVDA+alt+r på elementet där problemet uppstår. Rapporten sparas i `%APPDATA%\nvda\discordAppAccess-reports`. Den är anonym: namn på personer, servrar och kanaler, meddelanden och siffror ersätts med neutrala koder (m1, m2, 0) innan filen sparas. Skicka den med en beskrivning på [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Frågor, idéer och synpunkter är välkomna i [diskussionerna](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licens

GNU General Public License version 2. Upphovsman: Naxedim.

## Versionsinformation

Den senaste versionen kommer först.

### 1.5.1

#### Nytt

- Nya appen: du väljer hur nya meddelanden meddelas (författare och text, endast författare eller ett ljud), hur många som läses upp på en gång och hur långa de får vara.
- Nya appen: du väljer när meddelandenas tid sägs.
- Nya appen: du väljer språk för stavningskontrollen.
- Båda apparna: du väljer vart fokus går när en kanal öppnas (meddelandefältet, det senaste meddelandet eller där Discord placerar det).
- Nya appen, experimentellt: ankare på kanaler och servrar, så att du snabbt hittar dem igen. Slå på dem i inställningarna.

#### Rättat

- Nya appen: ett felstavat ord byts ut snabbare när du har valt rättelsen.

### 1.5.0

#### Nytt

- Nya appen: NVDA kan läsa upp nya meddelanden i den öppna kanalen när de kommer. Av som standard; NVDA+alt+a slår på eller av det.
- Nya appen: NVDA+alt+i och NVDA+alt+o läser upp de senaste meddelandena igen utan att lämna meddelandefältet.
- Nya appen: NVDA säger vem som skriver, som i den äldre appen; NVDA+alt+e säger det på begäran.
- Äldre appen: NVDA+alt+n och NVDA+alt+p säger att de är till för den nya appen.

#### Rättat

- Nya appen: efter NVDA+alt+n fungerar läsläget direkt.
- Nya appen: när du byter kanal går fokus till meddelandefältet utan att tas ifrån dig om du redan gör något annat.
- Nya appen: när Discord hänger sig väntar NVDA inte längre med det utan säger att Discord inte svarar.
- Nya appen: texten du just skickade läses inte längre upp igen.
- Nya appen: K, B och F sätter markören på själva elementet, inte längre precis före det.
- Nya appen: NVDA+F7 sorterar rubrikerna efter nivå och utför åtgärden på det valda elementet även om sidan har ändrats.
- Nya appen: Läs allt rullar inte längre meddelandena medan de läses.
- Nya appen: återgången till de senaste meddelandena avbryts så fort du gör något annat.
- Nya appen: vid två tryck läser NVDA+alt+p bara upp röstdetaljerna.
- Nya appen: NVDA+alt+r skriver alltid en rapport, även när sidan inte kan läsas.
- Båda apparna: uppdateringar söks nu verkligen var tredje timme, och igen efter 5 minuter när nätverk saknas.
- Båda apparna: när en uppdatering erbjuds ligger fokus på I morgon, så att ett Enter som trycks just då inte installerar den; frågan läses upp igen när du kommer tillbaka till dess fönster.
- Båda apparna: en redan installerad uppdatering erbjuds inte längre igen innan NVDA startats om.

### 1.4.2

#### Nytt

- Nya appen: snabbare läsning; ett nytt meddelande eller en reaktion uppdaterar bara den del av fönstret där det händer.
- Nya appen: sökfälten (serversökning, Ctrl+K, emoji) är redigeringsfält; tangenten E går till dem.
- Nya appen: NVDA+alt+p säger pingen direkt; vid två tryck även genomsnittet och paketförlusten.
- Nya appen: tangenten D når alla regioner i Discord, och den öppna kanalen annonseras som aktuell sida.
- Nya appen: ett menyalternativ som öppnar andra alternativ annonseras som undermeny.
- Äldre appen: när du byter kanal går fokus till meddelandefältet i stället för till medlemslistan.
- Äldre appen: när du byter kanal förblir läsläget på i meddelandefältet; tryck på Enter för att skriva.
- Äldre appen: NVDA+alt+n och inställningen för läsläge gäller inte längre för den; den behåller alltid läsläget.
- Båda apparna: där du inte kan skriva går markören till det senaste meddelandet och NVDA läser upp det.
- Båda apparna: två knappar i inställningarna för att söka efter en stabil uppdatering eller en förhandsversion.
- Båda apparna: uppdateringar söks varje gång NVDA startar och var tredje timme; frågan kan skjutas upp 1, 3 eller 7 dagar, och stängs den skjuts den upp en dag.
- Båda apparna: rapporterna behåller ingenting av texterna, inte ens ordens längd.
- Den här guiden har versionsinformation.

#### Rättat

- Nya appen: när du byter kanal går fokus mer tillförlitligt till meddelandefältet.
- Nya appen: Ctrl+End i meddelandelistan går alltid till det senaste meddelandet, och mycket snabbare.
- Nya appen: inga ord i ett meddelande försvinner eller klipps av längre.
- Nya appen: meddelanden i inkorgen läses med sin tid, och namnet läses inte längre två gånger.
- Nya appen: när elementet under markören försvinner stannar markören nära sin plats.
- Nya appen: tangenten Applications öppnar rätt elements meny även när elementet är utanför skärmen, och går sedan tillbaka till samma plats.
- Nya appen: aktiviteter, servertaggar och länkkort läses i sin helhet.

### 1.4.0

#### Nytt

- Båda apparna: NVDA+alt+n växlar mellan tilläggets läsläge och Discords egen tangentbordsåtkomst.
- Båda apparna: kategorin Discord App Access i NVDA:s inställningar.
- Båda apparna: den här guiden, på Discords 30 språk.
- Båda apparna: rapporterna är anonyma.
- Nya appen: när du byter server eller kanal går fokus till meddelandefältet.
- Nya appen: efter att du rullat uppåt går en knapp efter meddelandelistan tillbaka till de senaste meddelandena; Ctrl+End gör detsamma.
- Nya appen: komma och Skift+komma hoppar till slutet eller början av en lista eller ett meddelande.
- Nya appen: Ctrl+6 öppnar den sjätte servern på tangentbord där den här tangenten ger "-".
- Nya appen: Enter fäller ihop eller ut en kanalkategori och öppnar knappar som har en meny.
- Nya appen: Escape stänger inkorgen, inställningarna och andra dialogrutor; i meddelandefältet går den tillbaka till läsläge.
- Nya appen: knappar som bara visas under musen, som ”Hoppa”, kan nås.
- Nya appen: NVDA+alt+p säger pingen i en röstkanal.
- Nya appen: om Discord hänger sig säger NVDA det i stället för att hänga sig med.

#### Rättat

- Nya appen: det blir ingen fördröjning längre när du skriver i meddelandefältet.
- Nya appen: meddelanden med flera rader läses i sin helhet, rad för rad.
- Nya appen: ett meddelande som följer på ett annat från samma person säger sin tid.
- Nya appen: texten i ett redigerat meddelande läses inte längre som en rubrik.
- Nya appen: äldre meddelanden och långa listor (vänner, medlemmar) läses in helt medan du läser dem.
- Nya appen: olästa direktmeddelanden överst i serverlistan står ett per rad, och vart och ett kan öppnas.
- Nya appen: Enter kan inte längre skicka ett utkast av misstag.
- Nya appen: när du har skickat ett meddelande slås dess sista ord inte längre ihop med nästa meddelandes första ord.
- Nya appen: samtalets längd avbryter inte längre talet.
- Nya appen: i inställningarna annonseras den valda alternativknappen som markerad och värdena läses en gång.

### 1.3.1

#### Nytt

- Båda apparna: NVDA+alt+f listar stavfelen i meddelandefältet.
- Nya appen: felstavade ord spelar upp ett ljud medan du skriver, och tangenten Applications föreslår rättelser.
- Nya appen: äldre meddelanden läses in när du når toppen av en kanal.

#### Rättat

- Nya appen: i meddelandefältet öppnar tangenten Applications menyn för ordet vid markören.
- Nya appen: texten i meddelandefältet läses bara en gång.

### 1.3.0

#### Nytt

- Stöd för den nya Discord-appen (Phoenix): läsläge som på en webbsida, med snabbnavigeringstangenter, rubriker och regioner, på en sida som följer Discord automatiskt.
- Nya appen: Enter på en server eller ett direktmeddelande öppnar det.
- Nya appen: mikrofon och ljud är omkopplare; Ctrl+Skift+M och Ctrl+Skift+D säger vad som ändrades.
- Nya appen: tangenten Applications öppnar menyn för elementet du står på.

### 1.2.1

#### Rättat

- Uppdateringsfrågan får inte längre NVDA att hänga sig, och den läses före sina knappar.

### 1.2.0

#### Rättat

- Tillägget fungerar tillsammans med tillägget Discord Message Hotkeys.

### 1.1.0

#### Nytt

- Tillägget letar efter uppdateringar en gång om dagen; du kan installera direkt eller bli tillfrågad igen i morgon eller om 7 dagar.

### 1.0.0

Första offentliga versionen, för den äldre appen.

#### Nytt

- Snabbmenyer läses upp i sin helhet; på reglaget för användarvolym flyttar upp och ner genom menyn.
- Serverlistan växlar automatiskt till fokusläge.
- Knapparna för kamera, skärmdelning och aktiviteter säger vad de gör.
- Tillägget talar Discords 30 språk och letar efter uppdateringar på GitHub.

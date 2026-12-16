# Discord App Access

Discord App Access är ett NVDA-tillägg som gör båda Discords skrivbordsappar lättare att använda med en skärmläsare:

- den **nya appen**, skriven i Rust (Discord kallar den Phoenix; den kan väljas i Inställningar > Phoenix);
- den **äldre appen**, byggd på Chromium.

Tillägget fungerar på alla Discords språk: det utgår från apparnas struktur, aldrig från deras texter. Tilläggets egna meddelanden och den här guiden finns på Discords 30 språk.

## Installation

1. Ladda ner filen `.nvda-addon` från [senaste utgåvan](https://github.com/Naxedim/DiscordAppAccess/releases/latest), eller installera tillägget från NVDA:s Add-on Store.
2. Öppna filen och bekräfta: NVDA installerar tillägget och ber om omstart.
3. Om du använde det tidigare tillägget "Discord Phoenix Access" eller "discordAccess", ta bort det: Discord App Access gör allt som de gjorde.

Tillägget kräver NVDA 2025.1 eller senare.

## Nya appen (Phoenix)

Den nya appen ger NVDA ingen webbsida: utan det här tillägget finns det inget bläddringsläge alls. Tillägget bygger ett, efter förebild av Discord i en webbläsare, med samma rubriker, regioner, listor och roller.

### Läsa fönstret

- Bläddringsläget fungerar som på en webbsida: piltangenterna läser fönstret, snabbnavigeringstangenterna fungerar (H för varje meddelande, D för regioner, B för knappar, K för länkar, E för redigeringsfält, F för formulärfält, I för listobjekt), NVDA+F7 listar elementen, Retur aktiverar, Skift med piltangenterna markerar text.
- NVDA+F5 läser hela fönstret igen.
- Sidan följer Discord: när du byter kanal och när nya meddelanden kommer, utan att du behöver göra något.
- Varje meddelande är ett listobjekt; dess rubrik (avsändare och tid) är en rubrik på nivå 3. Ett meddelande som följer efter ett annat från samma person börjar med sin tid.
- Inkorgen, inställningarna, Soundboard och skärmdelning är dialogrutor, med rubrikerna från webbsidan.
- Retur på en server eller ett direktmeddelande öppnar det; Retur på en kanalkategori fäller ihop eller fäller ut den.
- Escape stänger dialogrutan du befinner dig i, även när Discord har lämnat fokus någon annanstans. I meddelandefältet går Escape tillbaka till bläddringsläget.

### Meddelanden

- När du når kanalens första meddelanden laddas äldre meddelanden.
- När du har rullat uppåt följer en knapp "Gå till de senaste meddelandena" efter det sista laddade meddelandet, och Ctrl+End i meddelandelistan gör detsamma: Discord går tillbaka ner till de senaste meddelandena och markören flyttas till det sista. På andra ställen förblir Ctrl+End NVDA:s tangent.
- Listor över vänner, direktmeddelanden och medlemmar laddar resten av sina objekt när du når slutet.

### Skriva och stavning

Den nya appen talar inte om för NVDA vilka ord som är felstavade. Tillägget använder Windows stavningskontroll (den som Edge och Word använder), på ditt NVDA-språk, eller ditt Windows-språk om NVDA:s språk saknar ordlista.

- I meddelandefältet spelar NVDA upp sitt ljud för stavfel när du skriver ett felstavat ord, och läser upp fel på samma sätt som i en webbläsare.
- NVDA+alt+f listar fältets stavfel.
- Tangenten Applications på ett felstavat ord öppnar en meny: rättelserna, Ignorera, Lägg till i ordlistan och Discords egen meny.

### Menyer och omkopplare

- Tangenten Applications och Skift+F10 öppnar menyn för elementet du står på (den nya appen öppnar menyn för elementet under musen).
- I menyer fastnar piltangenterna inte längre på kryssrutor; vänsterpilen i en undermeny går tillbaka till alternativet som öppnade den.
- Mikrofon och ljud är omkopplare (tangenten X). Ctrl+Skift+M och Ctrl+Skift+D, Discords egna tangenter, talar om vad som ändrades.
- Knapparna för kamera, skärmdelning och aktivitet talar om vad de gör.

### Röst

- I en röstkanal talar NVDA+alt+p om den genomsnittliga latensen, den senaste latensen och paketförlusten. Tillägget öppnar fönstret med röstinformation, läser det och stänger det.

### Servrar

- Ctrl+6 öppnar det sjätte objektet i serverlistan på tangentbord där denna tangent ger "-" (franskt AZERTY): den nya appen gör inte det själv.

## Äldre appen

- Snabbmenyer (tangenten Applications på en person, en kanal eller ett meddelande) läses upp i sin helhet, även de delar som Discord utelämnar i alternativets namn; ett alternativ som öppnar en undermeny säger det.
- På reglaget för användarvolym ändrar vänster- och högerpilarna volymen, upp- och nedpilarna flyttar till menyns andra alternativ.
- När Discord släpper fokus på sidan medan en meny fortfarande är öppen går fokus tillbaka till det sista alternativet. NVDA+alt+m gör det för hand.
- Serverlistan växlar till fokusläge av sig själv: en server per rad.
- Knapparna för kamera, skärmdelning och aktivitet talar om vad de gör.

## Tangenter

Alla dessa tangenter fungerar bara i Discord. De kan ändras i NVDA:s dialogruta Inmatningsgester, kategorin Discord.

| Tangent | Åtgärd |
| --- | --- |
| NVDA+F5 | Nya appen: läs hela fönstret igen |
| NVDA+F7 | Nya appen: lista över element (rubriker, länkar, knappar...) |
| Escape | Nya appen: stäng dialogrutan du befinner dig i; i meddelandefältet, tillbaka till bläddringsläget |
| Ctrl+End | Nya appen, i meddelandelistan efter rullning uppåt: tillbaka till de senaste meddelandena |
| Applications, Skift+F10 | Nya appen: menyn för elementet du står på; på ett felstavat ord, rättelserna |
| NVDA+alt+f | Lista stavfelen i meddelandefältet |
| NVDA+alt+p | Nya appen, i en röstkanal: tala om anslutningens ping |
| Ctrl+Skift+M, Ctrl+Skift+D | Nya appen: Discords egna tangenter för mikrofon och ljud; NVDA talar om vad som ändrades |
| Ctrl+6 | Nya appen, tangentbord där denna tangent ger "-": öppna det sjätte objektet i serverlistan |
| NVDA+alt+m | Äldre appen: tillbaka till det sista menyalternativet |
| NVDA+alt+r | Skriv en rapport om det aktuella elementet, i båda apparna |

## Uppdateringar

En gång om dagen letar tillägget efter en nyare version på GitHub och frågar innan den installeras: Installera nu, I morgon (även Escape) eller Påminn mig om 7 dagar. Den här kontrollen är avstängd när tillägget installerades från NVDA:s Add-on Store, som sköter uppdateringarna själv. En tangent för manuell kontroll kan tilldelas i NVDA:s dialogruta Inmatningsgester, kategorin Discord.

## Vad tillägget gör å dina vägnar

Den nya appen ger NVDA inget sätt att göra vissa saker. Endast i dessa fall agerar tillägget som en användare, inne i Discords fönster:

- **Mushjul**: för att ladda äldre meddelanden, för att hämta tillbaka de senaste, för att ladda resten av en lista och för att föra ett listobjekt in i bild innan dess meny öppnas. Hjulet är ett meddelande som skickas till Discords fönster: muspekaren rör sig inte.
- **Högerklick**: tangenten Applications och Skift+F10 öppnar menyn för elementet du står på genom ett högerklick på dess plats.
- **Tangenter**: när ett felstavat ord ersätts skrivs rättelsen, genom meddelanden som skickas till Discords fönster, inte riktiga tangenttryckningar. Retur skickas för att öppna en server, ett direktmeddelande, en knapp med en meny eller ett fönster; Escape skickas efter att fokus har lagts tillbaka i en dialogruta, så att Discord stänger den.

Överallt där den nya appen erbjuder ett sätt att agera via UI Automation använder tillägget det och skickar ingenting. I den äldre appen för tillägget bara vidare dina egna tangenter till Discord.

## Integritet och nätverk

Den enda anslutningen är den dagliga uppdateringskontrollen mot det här tilläggets utgåvor på GitHub (ingen när det installerades från Add-on Store). Ingenting samlas in eller skickas någonstans.

## Rapportera ett problem

1. Gå till elementet där problemet uppstår och tryck på NVDA+alt+r: tillägget skriver en rapport och säger "Discord-rapporten sparad".
2. Rapporterna finns i mappen `%APPDATA%\nvda\discordAppAccess-reports`. De kan innehålla namn på personer, servrar och kanaler: läs dem innan du delar dem.
3. Öppna ett ärende på [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) med rapporten och vad du gjorde.

## Andra tillägg

Discord App Access fungerar tillsammans med tillägget Discord Message Hotkeys: NVDA läser bara in en modul för Discord, så det här tillägget lägger sin egen först och bygger vidare på det andra, vars tangenter fortsätter att fungera. Ingen annan applikation och inget annat tillägg påverkas.

## Licens

GNU General Public License version 2. Upphovsman: Naxedim.

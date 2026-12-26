# Discord App Access

Gör båda Discords skrivbordsappar användbara med NVDA: den nya appen (Phoenix) och den äldre. Fungerar på alla språk i Discord. Kräver NVDA 2025.1 eller senare.

## Två sätt att använda Discord

Tryck på NVDA+alt+n i Discord för att växla mellan de två, när som helst; NVDA säger vilket som är på. Valet behålls när NVDA startas om.

- Tilläggets sätt (på som standard): läsläge, som på en webbsida, med alla förbättringar som beskrivs nedan.
- Discords eget sätt: tillägget skapar ingen sida. Du rör dig med Discords egna tangenter (Tab, piltangenter, F6), och alla Discords tangenter når Discord, till exempel Q, R eller E på ett meddelande.

Samma val finns i NVDA:s inställningar, kategorin Discord App Access: ”Använd läsläge i Discord”.

## Tangenter

Dessa tangenter fungerar bara i Discord. De kan ändras i NVDA:s Inmatningsgester, kategorin Discord.

- NVDA+F5: läs hela fönstret igen (nya appen).
- NVDA+F7: lista över rubriker, länkar, knappar och andra element (nya appen).
- Escape: stäng dialogrutan du är i; i meddelandefältet, tillbaka till läsläge.
- Ctrl+End: i meddelandelistan, gå till det senaste meddelandet.
- Applications eller Skift+F10: meny för elementet du står på; på ett felstavat ord, rättelserna.
- NVDA+alt+f: lista stavfelen i meddelandefältet.
- NVDA+alt+p: i en röstkanal, säg pingen; vid två tryck även genomsnittet och paketförlusten.
- Ctrl+Skift+M och Ctrl+Skift+D: Discords tangenter för mikrofon och ljud; NVDA säger vad som ändrades.
- Ctrl+6: öppna den sjätte servern, på tangentbord där den här tangenten ger "-" (franskt AZERTY).
- NVDA+alt+m: tillbaka till det sista menyalternativet (äldre appen).
- NVDA+alt+r: spara en anonym rapport om det aktuella elementet.
- NVDA+alt+n: växla mellan tilläggets sätt och Discords eget sätt (läsläge på eller av).

## Inställningar

I NVDA:s inställningar har kategorin Discord App Access tre alternativ:

- Använd läsläge i Discord (på som standard). När det är av skapar tillägget ingen sida: du använder Discords egen tangentbordsåtkomst (Tab, piltangenter, F6), och alla Discords tangenter når Discord, till exempel Q, R eller E på ett meddelande. NVDA+alt+n gör detsamma.
- Sök efter uppdateringar på GitHub en gång om dagen (visas inte när tillägget kommer från tilläggsbutiken Add-on Store).
- Erbjud även förhandsversioner (av som standard; visas inte när tillägget kommer från tilläggsbutiken Add-on Store). Förhandsversioner är testversioner som publiceras på GitHub före den officiella versionen. De är mindre testade och kan ha fler fel än stabila versioner.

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
- När du byter kanal går fokus till meddelandefältet, inte till medlemslistan.

## Uppdateringar

En gång om dagen letar tillägget efter en ny version på GitHub och frågar innan den installeras. Med ”Erbjud även förhandsversioner” ibockat erbjuder det även testversioner och säger det i sin fråga. Förhandsversioner är mindre testade och kan ha fler fel än stabila versioner. Ingen kontroll sker när det installerades från Add-on Store: Store uppdaterar det.

## Rapportera ett problem

Tryck NVDA+alt+r på elementet där problemet uppstår. Rapporten sparas i `%APPDATA%\nvda\discordAppAccess-reports`. Den är anonym: namn på personer, servrar och kanaler, meddelanden och siffror ersätts med neutrala koder (m1, m2, 0) innan filen sparas. Skicka den med en beskrivning på [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Frågor, idéer och synpunkter är välkomna i [diskussionerna](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licens

GNU General Public License version 2. Upphovsman: Naxedim.

# Discord App Access

Gör båda Discords skrivbordsappar användbara med NVDA: den nya appen (Phoenix) och den äldre. Fungerar på alla språk i Discord. Kräver NVDA 2025.1 eller senare.

## Tangenter

Dessa tangenter fungerar bara i Discord. De kan ändras i NVDA:s Inmatningsgester, kategorin Discord.

- NVDA+F5: läs hela fönstret igen (nya appen).
- NVDA+F7: lista över rubriker, länkar, knappar och andra element (nya appen).
- Escape: stäng dialogrutan du är i; i meddelandefältet, tillbaka till läsläge.
- Ctrl+End: i meddelandelistan, efter att du har rullat uppåt, tillbaka till de senaste meddelandena.
- Applications eller Skift+F10: meny för elementet du står på; på ett felstavat ord, rättelserna.
- NVDA+alt+f: lista stavfelen i meddelandefältet.
- NVDA+alt+p: i en röstkanal, säg pingen.
- Ctrl+Skift+M och Ctrl+Skift+D: Discords tangenter för mikrofon och ljud; NVDA säger vad som ändrades.
- Ctrl+6: öppna den sjätte servern, på tangentbord där den här tangenten ger "-" (franskt AZERTY).
- NVDA+alt+m: tillbaka till det sista menyalternativet (äldre appen).
- NVDA+alt+r: spara en rapport om det aktuella elementet.
- NVDA+alt+n: slå på eller av läsläge i Discord.

## Inställningar

I NVDA:s inställningar har kategorin Discord App Access två alternativ:

- Använd läsläge i Discord (på som standard). När det är av skapar tillägget ingen sida: du använder Discords egen tangentbordsåtkomst (Tab, piltangenter, F6), och alla Discords tangenter når Discord, till exempel Q, R eller E på ett meddelande. NVDA+alt+n gör detsamma.
- Sök efter uppdateringar på GitHub en gång om dagen (visas inte när tillägget kommer från tilläggsbutiken Add-on Store).

## Nya appen

- Discords egen tangentbordsåtkomst fungerar: F6 flyttar mellan områdena, Tab mellan elementen. Tillägget lägger läsläge ovanpå, som i den äldre appen.
- I Discords fönster (fästa meddelanden, inkorg) hålls musen över meddelandet under NVDA-markören, så att knappar som bara visas under musen, som ”Hoppa”, kan nås. Discord måste vara i förgrunden.
- Läsläge fungerar som på en webbsida: piltangenter, snabbnavigeringstangenter (H för meddelanden, D för regioner, B för knappar, K för länkar, E för redigeringsfält, I för listobjekt), Enter för att aktivera.
- Sidan följer Discord automatiskt: nya meddelanden, kanalbyten.
- Äldre meddelanden läses in när du når toppen av en kanal; långa listor (vänner, medlemmar) läses in när du når slutet.
- Enter på en server eller ett direktmeddelande öppnar det; på en kanalkategori fälls den ihop eller ut.
- Felstavade ord spelar upp NVDA:s felljud medan du skriver.
- Mikrofon och ljud är omkopplare: tryck på X för att komma till dem.
- Komma och Skift+komma hoppar till slutet eller början av en lista eller ett meddelande.
- Om Discord hänger sig säger NVDA det i stället för att hänga sig med.

## Äldre appen

- Snabbmenyer läses upp i sin helhet; på reglaget för användarvolym ändrar vänster och höger volymen, upp och ner flyttar genom menyn.
- Serverlistan växlar automatiskt till fokusläge.

## Uppdateringar

En gång om dagen letar tillägget efter en ny version på GitHub och frågar innan den installeras. Ingen kontroll sker när det installerades från Add-on Store.

## Rapportera ett problem

Tryck NVDA+alt+r på elementet där problemet uppstår. Rapporten sparas i `%APPDATA%\nvda\discordAppAccess-reports`; namn och texter i den är maskerade, så den innehåller inget personligt. Skicka den med en beskrivning på [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Frågor, idéer och synpunkter är välkomna i [diskussionerna](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licens

GNU General Public License version 2. Upphovsman: Naxedim.

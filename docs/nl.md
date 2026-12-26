# Discord App Access

Maakt beide Discord-bureaubladapps bruikbaar met NVDA: de nieuwe app (Phoenix) en de oudere. Werkt in elke Discord-taal. Vereist NVDA 2025.1 of nieuwer.

## Twee manieren om Discord te gebruiken

Druk in Discord op NVDA+alt+n om op elk moment tussen de twee te wisselen; NVDA zegt welke aan staat. De keuze blijft bewaard na een herstart van NVDA.

- De manier van de add-on (standaard ingeschakeld): bladermodus, zoals op een webpagina, met alle verbeteringen hieronder.
- De eigen manier van Discord: de add-on maakt geen pagina. U beweegt met de eigen toetsen van Discord (Tab, pijltoetsen, F6) en alle toetsen van Discord komen bij Discord aan, zoals Q, R of E op een bericht.

Dezelfde keuze staat in de NVDA-instellingen, categorie Discord App Access: “Bladermodus gebruiken in Discord”.

## Toetsen

Deze toetsen werken alleen in Discord. Ze kunnen worden gewijzigd in de Invoerhandelingen van NVDA, categorie Discord.

- NVDA+F5: het hele venster opnieuw lezen (nieuwe app).
- NVDA+F7: lijst met koppen, koppelingen, knoppen en andere elementen (nieuwe app).
- Escape: sluit het dialoogvenster waarin u zit; in het berichtveld terug naar de bladermodus.
- Ctrl+End: in de berichtenlijst naar het laatste bericht gaan.
- Applications of Shift+F10: menu van het element waarop u staat; bij een verkeerd gespeld woord de correcties.
- NVDA+alt+f: toon de spelfouten van het berichtveld.
- NVDA+alt+p: in een spraakkanaal de ping uitspreken; tweemaal gedrukt ook het gemiddelde en het pakketverlies.
- Ctrl+Shift+M en Ctrl+Shift+D: de toetsen van Discord voor microfoon en geluid; NVDA zegt wat er is veranderd.
- Ctrl+6: open de 6e server, op toetsenborden waarop deze toets "-" geeft (Frans AZERTY).
- NVDA+alt+m: terug naar de laatste menuoptie (oudere app).
- NVDA+alt+r: sla een anoniem rapport over het huidige element op.
- NVDA+alt+n: wisselen tussen de manier van de add-on en de eigen manier van Discord (bladermodus aan of uit).

## Instellingen

In de NVDA-instellingen heeft de categorie Discord App Access drie opties:

- Bladermodus gebruiken in Discord (standaard ingeschakeld). Als deze is uitgeschakeld, maakt de add-on geen pagina: u gebruikt de eigen toetsenbordtoegang van Discord (Tab, pijltoetsen, F6) en alle toetsen van Discord komen bij Discord aan, zoals Q, R of E op een bericht. NVDA+alt+n doet hetzelfde.
- Eén keer per dag op GitHub controleren op updates (niet zichtbaar als de add-on uit de Add-on Store komt).
- Ook pre-releaseversies aanbieden (standaard uitgeschakeld; niet zichtbaar als de add-on uit de Add-on Store komt). Pre-releaseversies zijn testversies die vóór de officiële versie op GitHub worden gepubliceerd. Ze zijn minder getest en kunnen meer bugs bevatten dan stabiele versies.

## Nieuwe app

- De eigen toetsenbordtoegang van Discord werkt: F6 wisselt tussen de gebieden, Tab tussen de elementen. De add-on voegt de bladermodus daaraan toe, zoals bij de oudere app.
- In de vensters van Discord (vastgemaakte berichten, inbox) wordt de muis boven het bericht onder de NVDA-cursor gehouden, zodat knoppen die alleen onder de muis verschijnen, zoals „Springen”, bereikbaar zijn. Discord moet op de voorgrond staan.
- De bladermodus werkt zoals op een webpagina: pijltoetsen, snelnavigatietoetsen (H voor berichten, D voor regio's, B voor knoppen, K voor koppelingen, E voor invoervelden, I voor lijstitems), Enter om te activeren.
- De pagina volgt Discord vanzelf: nieuwe berichten, kanaalwijzigingen.
- Als je van kanaal wisselt, gaat de focus naar het berichtveld; waar je niet kunt schrijven, gaat de cursor naar het laatste bericht.
- Oudere berichten worden geladen wanneer u de bovenkant van een kanaal bereikt; lange lijsten (vrienden, leden) worden geladen wanneer u het einde bereikt.
- Enter op een server of een privébericht opent het; op een kanaalcategorie klapt het in of uit.
- Verkeerd gespelde woorden laten het foutgeluid van NVDA horen terwijl u typt.
- Microfoon en geluid zijn schakelaars: druk op X om ze te bereiken.
- Komma en Shift+komma springen naar het einde of het begin van een lijst of bericht.
- Als Discord vastloopt, meldt NVDA dat in plaats van mee vast te lopen.

## Oudere app

- Contextmenu's worden volledig voorgelezen; op de volumeschuifregelaar van de gebruiker wijzigen links en rechts het volume, omhoog en omlaag gaan door het menu.
- De serverlijst schakelt vanzelf over naar de focusmodus.
- Als je van kanaal wisselt, gaat de focus naar het berichtveld, niet naar de ledenlijst.

## Updates

Eén keer per dag controleert de add-on op GitHub of er een nieuwe versie is en vraagt toestemming voordat die wordt geïnstalleerd. Als “Ook pre-releaseversies aanbieden” is aangevinkt, biedt de add-on ook testversies aan en zegt dat in de vraag. Pre-releaseversies zijn minder getest en kunnen meer bugs bevatten dan stabiele versies. Er is geen controle als de add-on via de Add-on Store is geïnstalleerd: de Store werkt hem bij.

## Een probleem melden

Druk op NVDA+alt+r op het element waar het probleem zich voordoet. Het rapport wordt opgeslagen in `%APPDATA%\nvda\discordAppAccess-reports`. Het is anoniem: namen van personen, servers en kanalen, berichten en getallen worden vóór het opslaan vervangen door neutrale codes (m1, m2, 0). Stuur het met een beschrijving via [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Vragen, ideeën en feedback zijn welkom in de [discussies](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licentie

GNU General Public License version 2. Auteur: Naxedim.

# Discord App Access

Maakt beide Discord-bureaubladapps bruikbaar met NVDA: de nieuwe app (Phoenix) en de oudere. Werkt in elke Discord-taal. Vereist NVDA 2025.1 of nieuwer.

## Toetsen

Deze toetsen werken alleen in Discord. Ze kunnen worden gewijzigd in de Invoerhandelingen van NVDA, categorie Discord.

- NVDA+F5: het hele venster opnieuw lezen (nieuwe app).
- NVDA+F7: lijst met koppen, koppelingen, knoppen en andere elementen (nieuwe app).
- Escape: sluit het dialoogvenster waarin u zit; in het berichtveld terug naar de bladermodus.
- Ctrl+End: in de berichtenlijst, na omhoog scrollen, terug naar de meest recente berichten.
- Applications of Shift+F10: menu van het element waarop u staat; bij een verkeerd gespeld woord de correcties.
- NVDA+alt+f: toon de spelfouten van het berichtveld.
- NVDA+alt+p: in een spraakkanaal de ping uitspreken.
- Ctrl+Shift+M en Ctrl+Shift+D: de toetsen van Discord voor microfoon en geluid; NVDA zegt wat er is veranderd.
- Ctrl+6: open de 6e server, op toetsenborden waarop deze toets "-" geeft (Frans AZERTY).
- NVDA+alt+m: terug naar de laatste menuoptie (oudere app).
- NVDA+alt+r: sla een rapport over het huidige element op.
- NVDA+alt+n: de bladermodus in Discord in- of uitschakelen.

## Instellingen

In de NVDA-instellingen heeft de categorie Discord App Access twee opties:

- Bladermodus gebruiken in Discord (standaard ingeschakeld). Als deze is uitgeschakeld, maakt de add-on geen pagina: u gebruikt de eigen toetsenbordtoegang van Discord (Tab, pijltoetsen, F6) en alle toetsen van Discord komen bij Discord aan, zoals Q, R of E op een bericht. NVDA+alt+n doet hetzelfde.
- Eén keer per dag op GitHub controleren op updates (niet zichtbaar als de add-on uit de Add-on Store komt).

## Nieuwe app

- De eigen toetsenbordtoegang van Discord werkt: F6 wisselt tussen de gebieden, Tab tussen de elementen. De add-on voegt de bladermodus daaraan toe, zoals bij de oudere app.
- In de vensters van Discord (vastgemaakte berichten, inbox) wordt de muis boven het bericht onder de NVDA-cursor gehouden, zodat knoppen die alleen onder de muis verschijnen, zoals „Springen”, bereikbaar zijn. Discord moet op de voorgrond staan.
- De bladermodus werkt zoals op een webpagina: pijltoetsen, snelnavigatietoetsen (H voor berichten, D voor regio's, B voor knoppen, K voor koppelingen, E voor invoervelden, I voor lijstitems), Enter om te activeren.
- De pagina volgt Discord vanzelf: nieuwe berichten, kanaalwijzigingen.
- Oudere berichten worden geladen wanneer u de bovenkant van een kanaal bereikt; lange lijsten (vrienden, leden) worden geladen wanneer u het einde bereikt.
- Enter op een server of een privébericht opent het; op een kanaalcategorie klapt het in of uit.
- Verkeerd gespelde woorden laten het foutgeluid van NVDA horen terwijl u typt.
- Microfoon en geluid zijn schakelaars: druk op X om ze te bereiken.
- Komma en Shift+komma springen naar het einde of het begin van een lijst of bericht.
- Als Discord vastloopt, meldt NVDA dat in plaats van mee vast te lopen.

## Oudere app

- Contextmenu's worden volledig voorgelezen; op de volumeschuifregelaar van de gebruiker wijzigen links en rechts het volume, omhoog en omlaag gaan door het menu.
- De serverlijst schakelt vanzelf over naar de focusmodus.

## Updates

Eén keer per dag controleert de add-on op GitHub of er een nieuwe versie is en vraagt toestemming voordat die wordt geïnstalleerd. Er is geen controle als de add-on via de Add-on Store is geïnstalleerd.

## Een probleem melden

Druk op NVDA+alt+r op het element waar het probleem zich voordoet. Het rapport wordt opgeslagen in `%APPDATA%\nvda\discordAppAccess-reports`; namen en teksten erin zijn afgeschermd, dus het bevat niets persoonlijks. Stuur het met een beschrijving via [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Vragen, ideeën en feedback zijn welkom in de [discussies](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licentie

GNU General Public License version 2. Auteur: Naxedim.

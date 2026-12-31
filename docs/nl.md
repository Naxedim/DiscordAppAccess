# Discord App Access

Maakt beide Discord-bureaubladapps bruikbaar met NVDA: de nieuwe app (Phoenix) en de oudere. Werkt in elke Discord-taal. Vereist NVDA 2025.1 of nieuwer.

## Twee manieren om Discord te gebruiken

Druk in de nieuwe app op NVDA+alt+n om op elk moment tussen de twee te wisselen; NVDA zegt welke aan staat. De keuze blijft bewaard na een herstart van NVDA.

- De manier van de add-on (standaard ingeschakeld): bladermodus, zoals op een webpagina, met alle verbeteringen hieronder.
- De eigen manier van Discord: de add-on maakt geen pagina. U beweegt met de eigen toetsen van Discord (Tab, pijltoetsen, F6) en alle toetsen van Discord komen bij Discord aan, zoals Q, R of E op een bericht.

Dezelfde keuze staat in de NVDA-instellingen, categorie Discord App Access: “Bladermodus gebruiken in de nieuwe Discord-app”. De oudere app is al een webpagina: die houdt altijd de bladermodus, en NVDA+spatiebalk is daar genoeg om de eigen toetsen van Discord te gebruiken.

## Toetsen

Deze toetsen werken alleen in Discord. De toetsen die met NVDA+alt beginnen, kunnen worden gewijzigd: open terwijl u in Discord bent het NVDA-menu, Opties, Invoerhandelingen, categorie Discord.

- NVDA+F5: het hele venster opnieuw lezen (nieuwe app).
- NVDA+F7: lijst met koppen, koppelingen, knoppen en andere elementen (nieuwe app).
- Escape: sluit het dialoogvenster waarin u zit; in het berichtveld terug naar de bladermodus.
- Ctrl+End: in de berichtenlijst naar het laatste bericht gaan.
- Applications of Shift+F10: menu van het element waarop u staat; bij een verkeerd gespeld woord de correcties.
- NVDA+alt+f: toon de spelfouten van het berichtveld.
- NVDA+alt+p: in een spraakkanaal de ping uitspreken; tweemaal gedrukt ook het gemiddelde en het pakketverlies (nieuwe app).
- NVDA+alt+i: het laatste bericht voorlezen, daarna de vorige; NVDA+alt+o gaat terug naar het laatste. Je blijft waar je bent, ook midden in een zin (nieuwe app).
- NVDA+alt+a: nieuwe berichten automatisch voorlezen, of daarmee stoppen (nieuwe app).
- NVDA+alt+e: zeggen wie er aan het typen is (nieuwe app).
- NVDA+alt+v: een anker plaatsen op het kanaal of de server waar u bent, of het verwijderen; NVDA+alt+d: lijst met ankers; NVDA+alt+q en NVDA+alt+w: vorig en volgend anker (nieuwe app, experimenteel, standaard uitgeschakeld).
- Ctrl+Shift+M en Ctrl+Shift+D: de toetsen van Discord voor microfoon en geluid; NVDA zegt wat er is veranderd.
- Ctrl+6: open de 6e server, op toetsenborden waarop deze toets "-" geeft (Frans AZERTY).
- NVDA+alt+m: terug naar de laatste menuoptie (oudere app).
- NVDA+alt+r: sla een anoniem rapport over het huidige element op.
- NVDA+alt+n: wisselen tussen de manier van de add-on en de eigen manier van Discord, bladermodus aan of uit (nieuwe app).

## Instellingen

In de NVDA-instellingen heeft de categorie Discord App Access twaalf opties en twee knoppen:

- Bladermodus gebruiken in de nieuwe Discord-app (standaard ingeschakeld). Als deze is uitgeschakeld, maakt de add-on geen pagina: u gebruikt de eigen toetsenbordtoegang van Discord (Tab, pijltoetsen, F6) en alle toetsen van Discord komen bij Discord aan, zoals Q, R of E op een bericht. NVDA+alt+n doet hetzelfde. De oudere app verandert niet.
- Focus bij het openen van een kanaal (standaard ‘In het berichtveld’): in beide apps. In een kanaal waar u niet kunt schrijven, leest de eerste keuze het laatste bericht voor.
- Nieuwe berichten van het geopende kanaal automatisch voorlezen (standaard uit): NVDA zegt de auteur en de tekst van elk bericht dat binnenkomt, terwijl je in het berichtveld blijft. In een heel actief kanaal praat het vaak. NVDA+alt+a doet hetzelfde.
- Nieuwe berichten melden als (standaard “Auteur en tekst”): de auteur en de tekst, alleen de auteur, of alleen een kort geluid.
- Maximaal aantal nieuwe berichten dat in één keer wordt voorgelezen (standaard 5, van 1 tot 20): als er meer tegelijk binnenkomen, zegt NVDA hoeveel het er zijn en leest dan alleen de laatste voor.
- Lengte van nieuwe berichten (standaard “Heel bericht”): NVDA stopt lange berichten na 100, 200, 500 of 1000 tekens en zegt dat het bericht is afgekapt. NVDA+alt+i leest altijd het hele bericht.
- Tijd van berichten (standaard “Bij het opnieuw lezen van berichten”): nooit gezegd, gezegd met NVDA+alt+i en NVDA+alt+o, of altijd gezegd, ook wanneer een bericht binnenkomt.
- Melden wie er aan het typen is in het geopende gesprek (standaard aan), zoals in de oudere app.
- Taal van de spellingcontrole (standaard “Automatisch”, de taal van NVDA): een van de talen waarvoor Windows een woordenboek heeft.
- Ankers gebruiken op kanalen en servers (experimenteel, standaard uitgeschakeld): alleen in de nieuwe app. Een anker markeert een kanaal of server, zodat u het snel terugvindt. In de lijst (NVDA+alt+d) opent Enter het anker, ook op een andere server, en Delete verwijdert het. De lijst is een boomstructuur: elke server, met de kanalen eronder. NVDA+alt+q en NVDA+alt+w verplaatsen alleen de focus, tussen de ankers van de geopende server. U neemt nooit automatisch deel aan een spraakkanaal: de focus gaat erheen en u drukt zelf op Enter. Ankers worden alleen op uw computer opgeslagen.
- Automatisch op updates controleren op GitHub (niet zichtbaar als de add-on uit de Add-on Store komt).
- Ook pre-releases aanbieden (standaard uitgeschakeld; niet zichtbaar als de add-on uit de Add-on Store komt). Pre-releaseversies zijn testversies die vóór de officiële versie op GitHub worden gepubliceerd. Ze zijn minder getest en kunnen meer bugs bevatten dan stabiele versies.
- Stabiele versie zoeken en Pre-release zoeken: twee knoppen die meteen op GitHub zoeken (niet zichtbaar als de add-on uit de Add-on Store komt).

## Nieuwe app

- De eigen toetsenbordtoegang van Discord werkt: F6 wisselt tussen de gebieden, Tab tussen de elementen. De add-on voegt de bladermodus daaraan toe, zoals bij de oudere app.
- In de vensters van Discord (vastgemaakte berichten, inbox) wordt de muis boven het bericht onder de NVDA-cursor gehouden, zodat knoppen die alleen onder de muis verschijnen, zoals „Springen”, bereikbaar zijn. Discord moet op de voorgrond staan.
- De bladermodus werkt zoals op een webpagina: pijltoetsen, snelnavigatietoetsen (H voor berichten, D voor regio's, B voor knoppen, K voor koppelingen, E voor invoervelden, I voor lijstitems), Enter om te activeren.
- De pagina volgt Discord vanzelf: nieuwe berichten, kanaalwijzigingen.
- Als u van kanaal wisselt, gaat de focus naar het berichtveld; waar u niet kunt schrijven, gaat de cursor naar het laatste bericht.
- Oudere berichten worden geladen wanneer u de bovenkant van een kanaal bereikt; lange lijsten (vrienden, leden) worden geladen wanneer u het einde bereikt.
- Enter op een server of een privébericht opent het; op een kanaalcategorie klapt het in of uit.
- Verkeerd gespelde woorden laten het foutgeluid van NVDA horen terwijl u typt.
- Microfoon en geluid zijn schakelaars: druk op X om ze te bereiken.
- Komma en Shift+komma springen naar het einde of het begin van een lijst of bericht.
- Als Discord vastloopt, meldt NVDA dat in plaats van mee vast te lopen.

## Oudere app

- Contextmenu's worden volledig voorgelezen; op de volumeschuifregelaar van de gebruiker wijzigen links en rechts het volume, omhoog en omlaag gaan door het menu.
- De serverlijst schakelt vanzelf over naar de focusmodus.
- Als u van kanaal wisselt, gaat de focus naar het berichtveld, niet naar de ledenlijst, en blijft de bladermodus aan: druk op Enter om te schrijven.

## Updates

Telkens als NVDA start, en daarna om de 3 uur, controleert de add-on op GitHub of er een nieuwe versie is en vraagt toestemming voordat die wordt geïnstalleerd: nu, morgen, over 3 dagen of over 7 dagen. Als u de vraag sluit, wordt die één dag uitgesteld. Als “Ook pre-releases aanbieden” is aangevinkt, biedt de add-on ook testversies aan en zegt dat in de vraag. Pre-releaseversies zijn minder getest en kunnen meer bugs bevatten dan stabiele versies. Er is geen controle als de add-on via de Add-on Store is geïnstalleerd: de Store werkt hem bij.

## Een probleem melden

Druk op NVDA+alt+r op het element waar het probleem zich voordoet. Het rapport wordt opgeslagen in `%APPDATA%\nvda\discordAppAccess-reports`. Het is anoniem: namen van personen, servers en kanalen, berichten en getallen worden vóór het opslaan vervangen door neutrale codes (m1, m2, 0). Stuur het met een beschrijving via [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Vragen, ideeën en feedback zijn welkom in de [discussies](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licentie

GNU General Public License version 2. Auteur: Naxedim.

## Release-opmerkingen

De nieuwste versie staat bovenaan.

### 1.5.1

#### Nieuw

- Nieuwe app: u kiest hoe nieuwe berichten worden gemeld (auteur en tekst, alleen de auteur, of een geluid), hoeveel er in één keer worden voorgelezen en hoe lang ze mogen zijn.
- Nieuwe app: u kiest wanneer de tijd van berichten wordt gezegd.
- Nieuwe app: u kiest de taal van de spellingcontrole.
- Beide apps: u kiest waar de focus naartoe gaat bij het openen van een kanaal (berichtveld, laatste bericht of waar Discord hem zet).
- Nieuwe app, experimenteel: ankers op kanalen en servers, om ze snel terug te vinden. Schakel ze in bij de instellingen.

#### Opgelost

- Nieuwe app: een verkeerd gespeld woord wordt sneller vervangen nadat u de correctie hebt gekozen.

### 1.5.0

#### Nieuw

- Nieuwe app: NVDA kan nieuwe berichten van het geopende kanaal voorlezen zodra ze binnenkomen. Standaard uit; NVDA+alt+a zet het aan of uit.
- Nieuwe app: NVDA+alt+i en NVDA+alt+o lezen de laatste berichten opnieuw voor zonder het berichtveld te verlaten.
- Nieuwe app: NVDA zegt wie er aan het typen is, zoals in de oudere app; NVDA+alt+e zegt het op verzoek.
- Oudere app: NVDA+alt+n en NVDA+alt+p zeggen dat ze voor de nieuwe app zijn.

#### Opgelost

- Nieuwe app: na NVDA+alt+n werkt de bladermodus meteen.
- Nieuwe app: als u van kanaal wisselt, gaat de focus naar het berichtveld, zonder u te worden afgenomen als u al iets anders doet.
- Nieuwe app: als Discord vastloopt, wacht NVDA niet meer mee en zegt dat Discord niet reageert.
- Nieuwe app: de tekst die u net hebt verzonden wordt niet meer opnieuw gelezen.
- Nieuwe app: K, B en F zetten de cursor op het element zelf, niet meer er net vóór.
- Nieuwe app: NVDA+F7 sorteert koppen op niveau en werkt op het gekozen element, ook als de pagina is veranderd.
- Nieuwe app: Alles lezen verschuift de berichten niet meer tijdens het lezen.
- Nieuwe app: het terugkeren naar recente berichten stopt zodra u iets anders doet.
- Nieuwe app: tweemaal gedrukt leest NVDA+alt+p alleen de details van de spraakverbinding.
- Nieuwe app: NVDA+alt+r schrijft altijd een rapport, ook als de pagina niet kan worden gelezen.
- Beide apps: er wordt nu echt om de 3 uur naar updates gezocht, en na 5 minuten opnieuw als er geen netwerk is.
- Beide apps: als een update wordt aangeboden, staat de focus op Morgen, zodat een Enter die op dat moment wordt getypt die niet installeert; de vraag wordt opnieuw uitgesproken als u terugkeert naar het venster ervan.
- Beide apps: een al geïnstalleerde update wordt niet meer opnieuw aangeboden vóór NVDA opnieuw is gestart.

### 1.4.2

#### Nieuw

- Nieuwe app: sneller lezen; een nieuw bericht of een reactie ververst alleen het deel van het venster waar het gebeurt.
- Nieuwe app: de zoekvelden (zoeken in de server, Ctrl+K, emoji) zijn invoervelden; met de toets E gaat u ernaartoe.
- Nieuwe app: NVDA+alt+p spreekt de ping meteen uit; tweemaal gedrukt ook het gemiddelde en het pakketverlies.
- Nieuwe app: met de toets D bereikt u elk gebied van Discord, en het geopende kanaal wordt gemeld als de huidige pagina.
- Nieuwe app: een menuoptie die andere opties opent, wordt gemeld als een submenu.
- Oudere app: als u van kanaal wisselt, gaat de focus naar het berichtveld in plaats van de ledenlijst.
- Oudere app: als u van kanaal wisselt, blijft de bladermodus aan in het berichtveld; druk op Enter om te schrijven.
- Oudere app: NVDA+alt+n en de instelling voor de bladermodus gelden er niet meer voor; die houdt altijd de bladermodus.
- Beide apps: waar u niet kunt schrijven, gaat de cursor naar het laatste bericht en leest NVDA het voor.
- Beide apps: twee knoppen in de instellingen om naar een stabiele versie of een pre-release te zoeken.
- Beide apps: er wordt naar updates gezocht telkens als NVDA start en om de 3 uur; de vraag kan 1, 3 of 7 dagen worden uitgesteld, en als u die sluit, wordt die één dag uitgesteld.
- Beide apps: rapporten bewaren niets van de teksten, zelfs niet de lengte van de woorden.
- Deze handleiding heeft release-opmerkingen.

#### Opgelost

- Nieuwe app: als u van kanaal wisselt, gaat de focus betrouwbaarder naar het berichtveld.
- Nieuwe app: Ctrl+End in de berichtenlijst gaat altijd naar het laatste bericht, en veel sneller.
- Nieuwe app: er gaat geen woord van een bericht meer verloren of wordt afgekapt.
- Nieuwe app: berichten in de inbox worden met hun tijd voorgelezen, en de naam wordt niet meer tweemaal gelezen.
- Nieuwe app: als het element onder de cursor verdwijnt, blijft de cursor in de buurt van die plek.
- Nieuwe app: de Applications-toets opent het menu van het juiste element, ook als het buiten beeld is, en gaat daarna terug naar dezelfde plek.
- Nieuwe app: activiteiten, servertags en linkkaarten worden volledig voorgelezen.

### 1.4.0

#### Nieuw

- Beide apps: NVDA+alt+n wisselt tussen de bladermodus van de add-on en de eigen toetsenbordtoegang van Discord.
- Beide apps: categorie Discord App Access in de NVDA-instellingen.
- Beide apps: deze handleiding, in de 30 talen van Discord.
- Beide apps: rapporten zijn anoniem.
- Nieuwe app: als u van server of kanaal wisselt, gaat de focus naar het berichtveld.
- Nieuwe app: na omhoog scrollen brengt een knop na de berichtenlijst u terug naar de recente berichten; Ctrl+End doet hetzelfde.
- Nieuwe app: komma en Shift+komma springen naar het einde of het begin van een lijst of bericht.
- Nieuwe app: Ctrl+6 opent de 6e server op toetsenborden waarop deze toets "-" geeft.
- Nieuwe app: Enter klapt een kanaalcategorie in of uit en opent knoppen die een menu hebben.
- Nieuwe app: Escape sluit de inbox, de instellingen en andere dialoogvensters; in het berichtveld gaat het terug naar de bladermodus.
- Nieuwe app: knoppen die alleen onder de muis verschijnen, zoals „Springen”, zijn bereikbaar.
- Nieuwe app: NVDA+alt+p spreekt de ping in een spraakkanaal uit.
- Nieuwe app: als Discord vastloopt, meldt NVDA dat in plaats van mee vast te lopen.

#### Opgelost

- Nieuwe app: typen in het berichtveld hapert niet meer.
- Nieuwe app: berichten met meerdere regels worden volledig voorgelezen, regel voor regel.
- Nieuwe app: een bericht dat volgt op een ander van dezelfde persoon, zegt zijn tijd.
- Nieuwe app: de tekst van een bewerkt bericht wordt niet meer als kop gelezen.
- Nieuwe app: oudere berichten en lange lijsten (vrienden, leden) worden volledig geladen terwijl u ze leest.
- Nieuwe app: ongelezen privéberichten bovenaan de serverlijst staan elk op een eigen regel, en elk kan worden geopend.
- Nieuwe app: Enter kan niet meer per ongeluk een concept verzenden.
- Nieuwe app: na het verzenden van een bericht wordt het laatste woord niet meer aan het eerste woord van het volgende geplakt.
- Nieuwe app: de gespreksduur onderbreekt de spraak niet meer.
- Nieuwe app: in de instellingen wordt het gekozen keuzerondje als geselecteerd gemeld en worden waarden één keer gelezen.

### 1.3.1

#### Nieuw

- Beide apps: NVDA+alt+f toont de spelfouten van het berichtveld.
- Nieuwe app: verkeerd gespelde woorden laten een geluid horen terwijl u typt, en de Applications-toets biedt correcties aan.
- Nieuwe app: oudere berichten worden geladen wanneer u de bovenkant van een kanaal bereikt.

#### Opgelost

- Nieuwe app: in het berichtveld opent de Applications-toets het menu van het woord bij de cursor.
- Nieuwe app: de tekst van het berichtveld wordt maar één keer gelezen.

### 1.3.0

#### Nieuw

- Ondersteuning voor de nieuwe Discord-app (Phoenix): bladermodus zoals op een webpagina, met snelnavigatietoetsen, koppen en regio's, op een pagina die Discord vanzelf volgt.
- Nieuwe app: Enter op een server of een privébericht opent het.
- Nieuwe app: microfoon en geluid zijn schakelaars; Ctrl+Shift+M en Ctrl+Shift+D zeggen wat er is veranderd.
- Nieuwe app: de Applications-toets opent het menu van het element waarop u staat.

### 1.2.1

#### Opgelost

- De vraag over de update laat NVDA niet meer vastlopen, en wordt voorgelezen vóór de knoppen.

### 1.2.0

#### Opgelost

- De add-on werkt samen met de add-on Discord Message Hotkeys.

### 1.1.0

#### Nieuw

- De add-on controleert één keer per dag op updates; u kunt meteen installeren, of morgen of over 7 dagen opnieuw worden gevraagd.

### 1.0.0

Eerste openbare versie, voor de oudere app.

#### Nieuw

- Contextmenu's worden volledig voorgelezen; op de volumeschuifregelaar van de gebruiker gaan omhoog en omlaag door het menu.
- De serverlijst schakelt vanzelf over naar de focusmodus.
- De knoppen voor camera, scherm delen en activiteit zeggen wat ze doen.
- De add-on spreekt de 30 talen van Discord en controleert op GitHub op updates.

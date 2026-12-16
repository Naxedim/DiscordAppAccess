# Discord App Access

Discord App Access is een NVDA-add-on die beide Discord-desktopapps gemakkelijker bruikbaar maakt met een schermlezer:

- de **nieuwe app**, geschreven in Rust (Discord noemt die Phoenix; je kunt hem kiezen via Instellingen > Phoenix);
- de **oudere app**, gebouwd op Chromium.

De add-on werkt in alle talen van Discord: hij vertrouwt op de structuur van de apps, nooit op hun teksten. De eigen meldingen en deze handleiding zijn beschikbaar in de 30 talen van Discord.

## Installatie

1. Download het `.nvda-addon`-bestand van de [nieuwste release](https://github.com/Naxedim/DiscordAppAccess/releases/latest), of installeer de add-on via de NVDA Add-on Store.
2. Open het bestand en bevestig: NVDA installeert de add-on en vraagt om een herstart.
3. Als u de eerdere add-on met de naam "Discord Phoenix Access" of "discordAccess" gebruikte, verwijder die dan: Discord App Access doet alles wat zij deden.

De add-on heeft NVDA 2025.1 of nieuwer nodig.

## Nieuwe app (Phoenix)

De nieuwe app geeft NVDA geen webpagina: zonder deze add-on is er helemaal geen browsemodus. De add-on bouwt er een, naar het model van Discord in een webbrowser, met dezelfde koppen, regio's, lijsten en rollen.

### Het venster lezen

- De browsemodus werkt zoals op een webpagina: de pijltoetsen lezen het venster, de snelnavigatietoetsen werken (H voor elk bericht, D voor regio's, B voor knoppen, K voor links, E voor invoervelden, F voor formuliervelden, I voor lijstitems), NVDA+F7 toont de elementen in een lijst, Enter activeert, Shift met de pijltoetsen selecteert tekst.
- NVDA+F5 leest het hele venster opnieuw.
- De pagina volgt Discord: wanneer u van kanaal wisselt en wanneer er nieuwe berichten binnenkomen, zonder dat u iets hoeft te doen.
- Elk bericht is een lijstitem; de kop ervan (auteur en tijd) is een kop van niveau 3. Een bericht dat op een ander bericht van dezelfde persoon volgt, begint met de tijd.
- De inbox, de instellingen, de Soundboard en het delen van het scherm zijn dialoogvensters, met de koppen van de webpagina.
- Enter op een server of een privébericht opent het; Enter op een kanaalcategorie klapt die in of uit.
- Escape sluit het dialoogvenster waarin u zich bevindt, ook als Discord de focus ergens anders heeft gelaten. In het berichtveld gaat Escape terug naar de browsemodus.

### Berichten

- Wanneer u bij de eerste berichten van een kanaal komt, worden oudere berichten geladen.
- Zodra u omhoog hebt gescrold, volgt een knop "Naar recente berichten" op het laatst geladen bericht, en Ctrl+End in de berichtenlijst doet hetzelfde: Discord gaat terug naar de nieuwste berichten en de cursor gaat naar het laatste. Elders blijft Ctrl+End de toets van NVDA.
- Lijsten met vrienden, privéberichten en leden laden de overige items wanneer u het einde bereikt.

### Schrijven en spelling

De nieuwe app vertelt NVDA niet welke woorden verkeerd gespeld zijn. De add-on gebruikt de Windows-spellingcontrole (die ook Edge en Word gebruiken), in uw NVDA-taal, of in uw Windows-taal als die van NVDA geen woordenboek heeft.

- In het berichtveld speelt NVDA het geluid voor spelfouten af wanneer u een verkeerd gespeld woord typt, en leest het fouten voor zoals in een browser.
- NVDA+alt+f toont de spelfouten van het veld in een lijst.
- De Applicatietoets op een verkeerd gespeld woord opent een menu: de correcties, Negeren, Toevoegen aan woordenboek en het eigen menu van Discord.

### Menu's en schakelaars

- De Applicatietoets en Shift+F10 openen het menu van het element waarop u staat (de nieuwe app opent het menu van het element onder de muis).
- In menu's blijven de pijltoetsen niet meer hangen op selectievakjes; de pijl-links in een submenu gaat terug naar de optie die het opende.
- Microfoon en geluid zijn schakelaars (toets X). Ctrl+Shift+M en Ctrl+Shift+D, de eigen toetsen van Discord, zeggen wat er veranderd is.
- De knoppen voor camera, scherm delen en activiteit zeggen wat ze doen.

### Spraak

- In een spraakkanaal zegt NVDA+alt+p de gemiddelde latentie, de laatste latentie en het pakketverlies. De add-on opent het venster met spraakdetails, leest het en sluit het.

### Servers

- Ctrl+6 opent het 6e item van de serverlijst op toetsenborden waarop deze toets "-" geeft (Frans AZERTY): de nieuwe app doet dat zelf niet.

## Oudere app

- Contextmenu's (Applicatietoets op een persoon, een kanaal of een bericht) worden volledig voorgelezen, inclusief de delen die Discord weglaat uit de naam van de optie; een optie die een submenu opent, zegt dat.
- Op de schuifregelaar voor het gebruikersvolume veranderen pijl-links en pijl-rechts het volume, en pijl-omhoog en pijl-omlaag gaan naar de andere opties van het menu.
- Wanneer Discord de focus op de pagina laat vallen terwijl een menu nog open is, gaat de focus terug naar de laatste optie. NVDA+alt+m doet dat handmatig.
- De serverlijst schakelt zelf over naar de focusmodus: één server per regel.
- De knoppen voor camera, scherm delen en activiteit zeggen wat ze doen.

## Toetsen

Al deze toetsen werken alleen in Discord. Ze kunnen worden gewijzigd in de Invoerhandelingen van NVDA, categorie Discord.

| Toets | Actie |
| --- | --- |
| NVDA+F5 | Nieuwe app: het hele venster opnieuw lezen |
| NVDA+F7 | Nieuwe app: lijst met elementen (koppen, links, knoppen...) |
| Escape | Nieuwe app: het dialoogvenster sluiten waarin u zich bevindt; in het berichtveld terug naar de browsemodus |
| Ctrl+End | Nieuwe app, in de berichtenlijst na omhoog scrollen: terug naar de nieuwste berichten |
| Applicatietoets, Shift+F10 | Nieuwe app: menu van het element waarop u staat; op een verkeerd gespeld woord, de correcties |
| NVDA+alt+f | De spelfouten van het berichtveld in een lijst tonen |
| NVDA+alt+p | Nieuwe app, in een spraakkanaal: de ping van de verbinding zeggen |
| Ctrl+Shift+M, Ctrl+Shift+D | Nieuwe app: de eigen toetsen van Discord voor microfoon en geluid; NVDA zegt wat er veranderd is |
| Ctrl+6 | Nieuwe app, toetsenborden waarop deze toets "-" geeft: het 6e item van de serverlijst openen |
| NVDA+alt+m | Oudere app: terug naar de laatste menuoptie |
| NVDA+alt+r | Een rapport schrijven over het huidige element, in beide apps |

## Updates

Eén keer per dag zoekt de add-on op GitHub naar een nieuwere versie en vraagt toestemming voordat hij die installeert: Nu installeren, Morgen (ook Escape) of Herinner me over 7 dagen. Deze controle staat uit wanneer de add-on via de NVDA Add-on Store is geïnstalleerd, want die regelt de updates zelf. Een toets voor een handmatige controle kan worden toegewezen in de Invoerhandelingen van NVDA, categorie Discord.

## Wat de add-on namens u doet

De nieuwe app geeft NVDA geen manier om sommige dingen te doen. Alleen in die gevallen handelt de add-on zoals een gebruiker zou doen, binnen het venster van Discord:

- **Muiswiel**: om oudere berichten te laden, om de recente terug te halen, om de rest van een lijst te laden en om een item van een lijst in beeld te brengen voordat zijn menu opent. Het wiel is een bericht dat naar het venster van Discord wordt gestuurd: de muisaanwijzer beweegt niet.
- **Rechtsklik**: de Applicatietoets en Shift+F10 openen het menu van het element waarop u staat met een rechtsklik op zijn plaats.
- **Toetsen**: een verkeerd gespeld woord vervangen typt de correctie, via berichten die naar het venster van Discord worden gestuurd, niet via echte toetsaanslagen. Enter wordt gestuurd om een server, een privébericht, een knop met een menu of een venster te openen; Escape wordt gestuurd nadat de focus weer in een dialoogvenster is gezet, zodat Discord het sluit.

Waar de nieuwe app een manier biedt om via UI Automation te handelen, gebruikt de add-on die en stuurt hij niets. In de oudere app geeft de add-on alleen uw eigen toetsen door aan Discord.

## Privacy en netwerk

De enige verbinding is de dagelijkse controle op updates bij de GitHub-releases van deze add-on (geen als hij via de Add-on Store is geïnstalleerd). Er wordt niets verzameld of ergens naartoe gestuurd.

## Een probleem melden

1. Ga naar het element waar het probleem optreedt en druk op NVDA+alt+r: de add-on schrijft een rapport en zegt "Discord-rapport opgeslagen".
2. De rapporten staan in de map `%APPDATA%\nvda\discordAppAccess-reports`. Ze kunnen namen van personen, servers en kanalen bevatten: lees ze voordat u ze deelt.
3. Open een issue op [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) met het rapport en wat u hebt gedaan.

## Andere add-ons

Discord App Access werkt naast de add-on Discord Message Hotkeys: NVDA laadt maar één module voor Discord, dus deze add-on zet zijn eigen module vooraan en bouwt voort op de andere, waarvan de toetsen blijven werken. Geen enkele andere toepassing en geen enkele andere add-on wordt beïnvloed.

## Licentie

GNU General Public License versie 2. Auteur: Naxedim.

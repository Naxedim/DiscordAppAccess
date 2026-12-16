# Discord App Access

Discord App Access on NVDA-lisäosa, joka helpottaa Discordin molempien tietokonesovellusten käyttöä ruudunlukuohjelmalla:

- **uusi sovellus**, joka on kirjoitettu Rustilla (Discord kutsuu sitä nimellä Phoenix; sen voi valita kohdasta Asetukset > Phoenix);
- **vanhempi sovellus**, joka perustuu Chromiumiin.

Se toimii kaikilla Discordin kielillä: se tukeutuu sovellusten rakenteeseen, ei koskaan niiden teksteihin. Sen omat ilmoitukset ja tämä opas ovat saatavilla Discordin 30 kielellä.

## Asennus

1. Lataa `.nvda-addon`-tiedosto [uusimmasta julkaisusta](https://github.com/Naxedim/DiscordAppAccess/releases/latest) tai asenna lisäosa NVDA:n lisäosakaupasta (Add-on Store).
2. Avaa tiedosto ja vahvista: NVDA asentaa lisäosan ja pyytää käynnistämään itsensä uudelleen.
3. Jos käytit aiempaa lisäosaa nimeltä "Discord Phoenix Access" tai "discordAccess", poista se: Discord App Access tekee kaiken, mitä ne tekivät.

Lisäosa vaatii NVDA:n version 2025.1 tai uudemman.

## Uusi sovellus (Phoenix)

Uusi sovellus ei anna NVDA:lle verkkosivua: ilman tätä lisäosaa selaustilaa ei ole lainkaan. Lisäosa rakentaa sellaisen verkkoselaimessa toimivan Discordin mallin mukaan samoine otsikoineen, alueineen, luetteloineen ja rooleineen.

### Ikkunan lukeminen

- Selaustila toimii kuten verkkosivulla: nuolet lukevat ikkunaa, pikanavigointinäppäimet toimivat (H jokaiselle viestille, D alueille, B painikkeille, K linkeille, E muokkauskentille, F lomakekentille, I luettelokohteille), NVDA+F7 luettelee elementit, Enter aktivoi, Vaihto nuolten kanssa valitsee tekstiä.
- NVDA+F5 lukee koko ikkunan uudelleen.
- Sivu seuraa Discordia: kun vaihdat kanavaa ja kun uusia viestejä saapuu, ilman että teet mitään.
- Jokainen viesti on luettelokohde; sen yläosa (lähettäjä ja aika) on tason 3 otsikko. Viesti, joka seuraa saman henkilön toista viestiä, alkaa omalla ajallaan.
- Saapuneet, asetukset, Soundboard ja ruudunjako ovat valintaikkunoita, joissa on verkkosivun otsikot.
- Enter palvelimella tai suoralla viestillä avaa sen; Enter kanavaluokassa tiivistää tai laajentaa sen.
- Escape sulkee valintaikkunan, jossa olet, vaikka Discord olisi jättänyt kohdistuksen muualle. Viestikentässä Escape palaa selaustilaan.

### Viestit

- Kun pääset kanavan ensimmäisiin viesteihin, vanhempia ladataan.
- Kun olet vierittänyt ylös, viimeisen ladatun viestin jälkeen on painike "Siirry uusimpiin viesteihin", ja Ctrl+End viestiluettelossa tekee saman: Discord palaa uusimpiin viesteihin ja kohdistin siirtyy viimeiseen. Muualla Ctrl+End pysyy NVDA:n näppäimenä.
- Ystävien, suorien viestien ja jäsenten luettelot lataavat loput kohteensa, kun pääset niiden loppuun.

### Kirjoittaminen ja oikeinkirjoitus

Uusi sovellus ei kerro NVDA:lle, mitkä sanat on kirjoitettu väärin. Lisäosa käyttää Windowsin oikoluentaa (samaa, jota Edge ja Word käyttävät) NVDA:n kielellä tai Windowsin kielellä, jos NVDA:n kielelle ei ole sanakirjaa.

- Viestikentässä NVDA toistaa kirjoitusvirheen äänensä, kun kirjoitat väärin kirjoitetun sanan, ja lukee virheet kuten selaimessa.
- NVDA+alt+f luettelee kentän kirjoitusvirheet.
- Sovellusnäppäin väärin kirjoitetun sanan kohdalla avaa valikon: korjaukset, Ohita, Lisää sanakirjaan ja Discordin oman valikon.

### Valikot ja kytkimet

- Sovellusnäppäin ja Vaihto+F10 avaavat sen elementin valikon, jonka kohdalla olet (uusi sovellus avaa hiiren alla olevan elementin valikon).
- Valikoissa nuolet eivät enää jää jumiin valintaruutuihin; vasen nuoli alivalikossa palaa vaihtoehtoon, joka sen avasi.
- Mikrofoni ja ääni ovat kytkimiä (X-näppäin). Ctrl+Vaihto+M ja Ctrl+Vaihto+D, Discordin omat näppäimet, kertovat, mikä muuttui.
- Kameran, ruudunjaon ja toiminnan painikkeet kertovat, mitä ne tekevät.

### Ääni

- Äänikanavalla NVDA+alt+p kertoo keskimääräisen viiveen, viimeisen viiveen ja pakettihäviön. Lisäosa avaa äänen tietojen ikkunan, lukee sen ja sulkee sen.

### Palvelimet

- Ctrl+6 avaa palvelinluettelon 6. kohteen näppäimistöillä, joilla tämä näppäin tuottaa merkin "-" (ranskalainen AZERTY): uusi sovellus ei tee sitä itse.

## Vanhempi sovellus

- Kontekstivalikot (sovellusnäppäin henkilön, kanavan tai viestin kohdalla) luetaan kokonaan, myös ne osat, jotka Discord jättää pois vaihtoehdon nimestä; alivalikon avaava vaihtoehto kertoo sen.
- Käyttäjän äänenvoimakkuuden liukusäätimellä vasen ja oikea nuoli muuttavat äänenvoimakkuutta, ylä- ja alanuoli siirtyvät valikon muihin vaihtoehtoihin.
- Kun Discord pudottaa kohdistuksen sivulle valikon ollessa yhä auki, kohdistus palaa viimeiseen vaihtoehtoon. NVDA+alt+m tekee sen käsin.
- Palvelinluettelo siirtyy itse kohdistustilaan: yksi palvelin riviä kohti.
- Kameran, ruudunjaon ja toiminnan painikkeet kertovat, mitä ne tekevät.

## Näppäimet

Kaikki nämä näppäimet toimivat vain Discordissa. Ne voi muuttaa NVDA:n Syöttökomennot-ikkunassa, Discord-luokassa.

| Näppäin | Toiminto |
| --- | --- |
| NVDA+F5 | Uusi sovellus: lue koko ikkuna uudelleen |
| NVDA+F7 | Uusi sovellus: elementtien luettelo (otsikot, linkit, painikkeet...) |
| Escape | Uusi sovellus: sulje valintaikkuna, jossa olet; viestikentässä takaisin selaustilaan |
| Ctrl+End | Uusi sovellus, viestiluettelossa ylös vierittämisen jälkeen: takaisin uusimpiin viesteihin |
| Sovellusnäppäin, Vaihto+F10 | Uusi sovellus: sen elementin valikko, jonka kohdalla olet; väärin kirjoitetun sanan kohdalla korjaukset |
| NVDA+alt+f | Luettele viestikentän kirjoitusvirheet |
| NVDA+alt+p | Uusi sovellus, äänikanavalla: kerro yhteyden ping |
| Ctrl+Vaihto+M, Ctrl+Vaihto+D | Uusi sovellus: Discordin omat näppäimet mikrofonille ja äänelle; NVDA kertoo, mikä muuttui |
| Ctrl+6 | Uusi sovellus, näppäimistöt, joilla tämä näppäin tuottaa merkin "-": avaa palvelinluettelon 6. kohde |
| NVDA+alt+m | Vanhempi sovellus: takaisin valikon viimeiseen vaihtoehtoon |
| NVDA+alt+r | Kirjoita raportti nykyisestä elementistä, molemmissa sovelluksissa |

## Päivitykset

Kerran päivässä lisäosa etsii GitHubista uudempaa versiota ja kysyy ennen asentamista: Asenna nyt, Huomenna (myös Escape) tai Muistuta 7 päivän päästä. Tämä tarkistus on pois käytöstä, kun lisäosa on asennettu NVDA:n lisäosakaupasta, joka hoitaa päivitykset itse. Näppäimen käsin tehtävää tarkistusta varten voi määrittää NVDA:n Syöttökomennot-ikkunassa, Discord-luokassa.

## Mitä lisäosa tekee puolestasi

Uusi sovellus ei anna NVDA:lle keinoa tehdä joitakin asioita. Vain näissä tapauksissa lisäosa toimii kuten käyttäjä, Discordin ikkunan sisällä:

- **Hiiren rulla**: vanhempien viestien lataamiseen, uusimpien tuomiseen takaisin, luettelon lopun lataamiseen ja luettelokohteen tuomiseen näkyviin ennen kuin sen valikko avautuu. Rulla on Discordin ikkunalle lähetetty viesti: hiiren osoitin ei liiku.
- **Hiiren oikea painike**: sovellusnäppäin ja Vaihto+F10 avaavat sen elementin valikon, jonka kohdalla olet, napsauttamalla oikealla painikkeella sen paikassa.
- **Näppäimet**: väärin kirjoitetun sanan korvaaminen kirjoittaa korjauksen Discordin ikkunalle lähetettyjen viestien avulla, ei oikeilla näppäinpainalluksilla. Enter lähetetään palvelimen, suoran viestin, valikollisen painikkeen tai ikkunan avaamiseksi; Escape lähetetään sen jälkeen, kun kohdistus on palautettu valintaikkunaan, jotta Discord sulkee sen.

Missä uusi sovellus tarjoaa UI Automation -tavan toimia, lisäosa käyttää sitä eikä lähetä mitään. Vanhemmassa sovelluksessa lisäosa vain välittää omat näppäimesi Discordille.

## Tietosuoja ja verkko

Ainoa yhteys on päivittäinen päivitystarkistus tämän lisäosan GitHub-julkaisuista (ei yhtään, kun se on asennettu lisäosakaupasta). Mitään ei kerätä eikä lähetetä minnekään.

## Ongelmasta ilmoittaminen

1. Siirry elementtiin, jossa ongelma ilmenee, ja paina NVDA+alt+r: lisäosa kirjoittaa raportin ja sanoo "Discord-raportti tallennettu".
2. Raportit ovat kansiossa `%APPDATA%\nvda\discordAppAccess-reports`. Ne voivat sisältää henkilöiden, palvelimien ja kanavien nimiä: lue ne ennen jakamista.
3. Avaa [GitHubissa](https://github.com/Naxedim/DiscordAppAccess/issues) issue, johon liität raportin ja kerrot, mitä teit.

## Muut lisäosat

Discord App Access toimii yhdessä Discord Message Hotkeys -lisäosan kanssa: NVDA lataa Discordille vain yhden moduulin, joten tämä lisäosa asettaa omansa ensimmäiseksi ja rakentaa toisen päälle, jonka näppäimet toimivat edelleen. Tämä ei vaikuta mihinkään muuhun sovellukseen eikä lisäosaan.

## Lisenssi

GNU General Public License, versio 2. Tekijä: Naxedim.

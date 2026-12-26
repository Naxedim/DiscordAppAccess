# Discord App Access

Tekee molemmat Discordin työpöytäsovellukset käyttökelpoisiksi NVDA:lla: uuden sovelluksen (Phoenix) ja vanhemman. Toimii kaikilla Discordin kielillä. Vaatii NVDA 2025.1:n tai uudemman.

## Kaksi tapaa käyttää Discordia

NVDA+alt+n Discordissa vaihtaa tavasta toiseen milloin tahansa; NVDA kertoo, kumpi on käytössä. Valinta säilyy NVDA:n uudelleenkäynnistyksen jälkeen.

- Lisäosan tapa (oletuksena päällä): selaustila kuten verkkosivulla, kaikkine alla kuvattuine parannuksineen.
- Discordin oma tapa: lisäosa ei luo sivua. Liikut Discordin omilla näppäimillä (Tab, nuolet, F6), ja kaikki Discordin näppäimet välittyvät sille, kuten Q, R tai E viestin kohdalla.

Sama valinta on NVDA:n asetuksissa, Discord App Access -luokassa: ”Käytä selaustilaa Discordissa”.

## Näppäimet

Nämä näppäimet toimivat vain Discordissa. Niitä voi muuttaa NVDA:n Näppäinkomennot-valintaikkunassa, luokassa Discord.

- NVDA+F5: lukee koko ikkunan uudelleen (uusi sovellus).
- NVDA+F7: luettelo otsikoista, linkeistä, painikkeista ja muista kohteista (uusi sovellus).
- Escape: sulkee valintaikkunan, jossa olet; viestikentässä palaa selaustilaan.
- Ctrl+End: viestiluettelossa siirtyy viimeisimpään viestiin.
- Sovellus tai Vaihto+F10: kohteen valikko, jonka kohdalla olet; väärin kirjoitetulla sanalla korjausehdotukset.
- NVDA+alt+f: luettelee viestikentän oikeinkirjoitusvirheet.
- NVDA+alt+p: äänikanavalla kertoo pingin; kahdesti painettuna myös keskiarvon ja pakettihävikin.
- Ctrl+Vaihto+M ja Ctrl+Vaihto+D: Discordin näppäimet mikrofonille ja äänelle; NVDA kertoo, mikä muuttui.
- Ctrl+6: avaa 6. palvelimen näppäimistöillä, joilla tämä näppäin antaa "-" (ranskalainen AZERTY).
- NVDA+alt+m: takaisin viimeiseen valikon vaihtoehtoon (vanhempi sovellus).
- NVDA+alt+r: tallentaa anonyymin raportin nykyisestä kohteesta.
- NVDA+alt+n: vaihtaa lisäosan tavan ja Discordin oman tavan välillä (selaustila päällä tai pois).

## Asetukset

NVDA:n asetuksissa Discord App Access -luokassa on kolme vaihtoehtoa:

- Käytä selaustilaa Discordissa (oletuksena päällä). Kun se on pois päältä, lisäosa ei luo sivua: käytät Discordin omaa näppäimistökäyttöä (Tab, nuolet, F6), ja kaikki Discordin näppäimet välittyvät sille, kuten Q, R tai E viestin kohdalla. NVDA+alt+n tekee saman.
- Tarkista päivitykset GitHubista kerran päivässä (ei näy, kun lisäosa on peräisin Lisäosakaupasta).
- Tarjoa myös esiversioita (oletuksena pois päältä; ei näy, kun lisäosa on peräisin Lisäosakaupasta). Esiversiot ovat testiversioita, jotka julkaistaan GitHubissa ennen virallista versiota. Ne on testattu vähemmän ja niissä voi olla enemmän virheitä kuin vakaissa versioissa.

## Uusi sovellus

- Discordin oma näppäimistökäyttö toimii: F6 siirtää sen alueiden välillä, Tab elementtien välillä. Lisäosa lisää selaustilan päälle, kuten vanhemmassa sovelluksessa.
- Discordin ikkunoissa (kiinnitetyt viestit, saapuneet) hiiri viedään NVDA-kohdistimen alla olevan viestin päälle, joten painikkeet, jotka näkyvät vain hiiren alla, kuten ”Siirry”, ovat tavoitettavissa. Discordin täytyy olla etualalla.
- Selaustila toimii kuten verkkosivulla: nuolinäppäimet, pikanavigointinäppäimet (H viesteille, D alueille, B painikkeille, K linkeille, E muokkauskentille, I luettelon kohteille), Enter aktivoi.
- Sivu seuraa Discordia itse: uudet viestit, kanavan vaihdot.
- Kun vaihdat kanavaa, kohdistus siirtyy viestikenttään; jos kanavalle ei voi kirjoittaa, kohdistin siirtyy viimeisimpään viestiin.
- Vanhemmat viestit latautuvat, kun saavut kanavan alkuun; pitkät luettelot (kaverit, jäsenet) latautuvat, kun saavut niiden loppuun.
- Enter palvelimella tai yksityisviestillä avaa sen; kanavaluokassa sulkee tai avaa sen.
- Väärin kirjoitetut sanat toistavat NVDA:n virheäänen kirjoittaessasi.
- Mikrofoni ja ääni ovat kytkimiä: pääset niihin painamalla X.
- Pilkku ja Shift+pilkku hyppäävät luettelon tai viestin loppuun tai alkuun.
- Jos Discord jäätyy, NVDA kertoo siitä sen sijaan, että jäätyisi mukana.

## Vanhempi sovellus

- Kontekstivalikot luetaan kokonaan; käyttäjän äänenvoimakkuuden liukusäätimellä vasen ja oikea muuttavat äänenvoimakkuutta, ylös ja alas liikkuvat valikossa.
- Palvelinluettelo siirtyy itse kohdistustilaan.
- Kun vaihdat kanavaa, kohdistus siirtyy viestikenttään eikä jäsenluetteloon.

## Päivitykset

Kerran päivässä lisäosa tarkistaa GitHubista uuden version ja kysyy ennen asennusta. Kun ”Tarjoa myös esiversioita” on valittuna, se tarjoaa myös testiversioita ja kertoo sen kysymyksessään. Esiversiot on testattu vähemmän ja niissä voi olla enemmän virheitä kuin vakaissa versioissa. Tarkistusta ei tehdä, jos se on asennettu Lisäosakaupasta: Kauppa päivittää sen.

## Ongelmasta ilmoittaminen

Paina NVDA+alt+r kohteella, jossa ongelma esiintyy. Raportti tallennetaan kansioon `%APPDATA%\nvda\discordAppAccess-reports`. Se on anonyymi: ihmisten, palvelinten ja kanavien nimet, viestit ja numerot korvataan neutraaleilla koodeilla (m1, m2, 0) ennen tiedoston tallentamista. Lähetä se kuvauksen kanssa [GitHubiin](https://github.com/Naxedim/DiscordAppAccess/issues).

Kysymykset, ideat ja palaute ovat tervetulleita [keskusteluihin](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Lisenssi

GNU General Public License version 2. Tekijä: Naxedim.

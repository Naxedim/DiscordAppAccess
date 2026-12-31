# Discord App Access

Tekee molemmat Discordin työpöytäsovellukset käyttökelpoisiksi NVDA:lla: uuden sovelluksen (Phoenix) ja vanhemman. Toimii kaikilla Discordin kielillä. Vaatii NVDA 2025.1:n tai uudemman.

## Kaksi tapaa käyttää Discordia

Uudessa sovelluksessa NVDA+alt+n vaihtaa tavasta toiseen milloin tahansa; NVDA kertoo, kumpi on käytössä. Valinta säilyy NVDA:n uudelleenkäynnistyksen jälkeen.

- Lisäosan tapa (oletuksena päällä): selaustila kuten verkkosivulla, kaikkine alla kuvattuine parannuksineen.
- Discordin oma tapa: lisäosa ei luo sivua. Liikut Discordin omilla näppäimillä (Tab, nuolet, F6), ja kaikki Discordin näppäimet välittyvät sille, kuten Q, R tai E viestin kohdalla.

Sama valinta on NVDA:n asetuksissa, Discord App Access -luokassa: ”Käytä selaustilaa uudessa Discord-sovelluksessa”. Vanhempi sovellus on jo verkkosivu: siinä selaustila pysyy aina käytössä, ja NVDA+välilyönti riittää Discordin omien näppäinten käyttämiseen.

## Näppäimet

Nämä näppäimet toimivat vain Discordissa. NVDA+alt-alkuisia voi muuttaa: avaa Discordissa ollessasi NVDA-valikko, Mukautukset, Näppäinkomennot, luokka Discord.

- NVDA+F5: lukee koko ikkunan uudelleen (uusi sovellus).
- NVDA+F7: luettelo otsikoista, linkeistä, painikkeista ja muista kohteista (uusi sovellus).
- Escape: sulkee valintaikkunan, jossa olet; viestikentässä palaa selaustilaan.
- Ctrl+End: viestiluettelossa siirtyy viimeisimpään viestiin.
- Sovellus tai Vaihto+F10: kohteen valikko, jonka kohdalla olet; väärin kirjoitetulla sanalla korjausehdotukset.
- NVDA+alt+f: luettelee viestikentän oikeinkirjoitusvirheet.
- NVDA+alt+p: äänikanavalla kertoo pingin; kahdesti painettuna myös keskiarvon ja pakettihävikin (uusi sovellus).
- NVDA+alt+i: lukee viimeisen viestin, sitten edelliset; NVDA+alt+o palaa kohti viimeistä. Pysyt paikallasi, vaikka lause olisi kesken (uusi sovellus).
- NVDA+alt+a: lukee uudet viestit automaattisesti tai lopettaa sen (uusi sovellus).
- NVDA+alt+e: kertoo, kuka kirjoittaa (uusi sovellus).
- NVDA+alt+v: lisää kirjanmerkki kanavalle tai palvelimelle, jolla olet, tai poista se; NVDA+alt+d: kirjanmerkkiluettelo; NVDA+alt+q ja NVDA+alt+w: edellinen ja seuraava kirjanmerkki (uusi sovellus, kokeellinen, oletuksena pois päältä).
- Ctrl+Vaihto+M ja Ctrl+Vaihto+D: Discordin näppäimet mikrofonille ja äänelle; NVDA kertoo, mikä muuttui.
- Ctrl+6: avaa 6. palvelimen näppäimistöillä, joilla tämä näppäin antaa "-" (ranskalainen AZERTY).
- NVDA+alt+m: takaisin viimeiseen valikon vaihtoehtoon (vanhempi sovellus).
- NVDA+alt+r: tallentaa anonyymin raportin nykyisestä kohteesta.
- NVDA+alt+n: vaihtaa lisäosan tavan ja Discordin oman tavan välillä, selaustila päällä tai pois (uusi sovellus).

## Asetukset

NVDA:n asetuksissa Discord App Access -luokassa on kaksitoista vaihtoehtoa ja kaksi painiketta:

- Käytä selaustilaa uudessa Discord-sovelluksessa (oletuksena päällä). Kun se on pois päältä, lisäosa ei luo sivua: käytät Discordin omaa näppäimistökäyttöä (Tab, nuolet, F6), ja kaikki Discordin näppäimet välittyvät sille, kuten Q, R tai E viestin kohdalla. NVDA+alt+n tekee saman. Vanhempi sovellus ei muutu.
- Kohdistus kanavan avautuessa (oletuksena ”Viestikentässä”): molemmissa sovelluksissa. Kanavalla, jolle ei voi kirjoittaa, ensimmäinen vaihtoehto lukee viimeisimmän viestin.
- Lue avoimen kanavan uudet viestit automaattisesti (oletuksena pois käytöstä): NVDA kertoo jokaisen saapuvan viestin kirjoittajan ja tekstin, kun pysyt viestikentässä. Hyvin vilkkaalla kanavalla se puhuu usein. NVDA+alt+a tekee saman.
- Ilmoita uudet viestit muodossa (oletuksena ”Kirjoittaja ja teksti”): kirjoittaja ja teksti, vain kirjoittaja tai vain lyhyt ääni.
- Kerralla luettavien uusien viestien enimmäismäärä (oletuksena 5, väliltä 1–20): kun niitä saapuu kerralla enemmän, NVDA kertoo määrän ja lukee sitten vain viimeiset.
- Uusien viestien pituus (oletuksena ”Koko viesti”): NVDA lopettaa pitkät viestit 100, 200, 500 tai 1000 merkin jälkeen ja kertoo, että viesti katkaistiin. NVDA+alt+i lukee aina koko viestin.
- Viestin aika (oletuksena ”Kun viestejä luetaan uudelleen”): ei sanota koskaan, sanotaan komennoilla NVDA+alt+i ja NVDA+alt+o tai sanotaan aina, myös viestin saapuessa.
- Ilmoita, kuka kirjoittaa avoimessa keskustelussa (oletuksena käytössä), kuten vanhemmassa sovelluksessa.
- Oikoluvun kieli (oletuksena ”Automaattinen”, eli NVDA:n kieli): jokin niistä kielistä, joille Windowsissa on sanasto.
- Käytä kirjanmerkkejä kanavilla ja palvelimilla (kokeellinen, oletuksena pois päältä): vain uudessa sovelluksessa. Kirjanmerkki merkitsee kanavan tai palvelimen, jotta löydät sen nopeasti uudelleen. Luettelossa (NVDA+alt+d) Enter avaa kirjanmerkin, myös toisella palvelimella, ja Delete poistaa sen. Luettelo on puunäkymä: jokainen palvelin ja sen alla kanavat. NVDA+alt+q ja NVDA+alt+w vain siirtävät kohdistusta avoimen palvelimen kirjanmerkkien välillä. Puhekanavalle ei koskaan liitytä automaattisesti: kohdistus siirtyy sille, ja sinä painat Enter. Kirjanmerkit tallennetaan vain omalle tietokoneellesi.
- Tarkista päivitykset GitHubista automaattisesti (ei näy, kun lisäosa on peräisin Lisäosakaupasta).
- Tarjoa myös esiversiot (oletuksena pois päältä; ei näy, kun lisäosa on peräisin Lisäosakaupasta). Esiversiot ovat testiversioita, jotka julkaistaan GitHubissa ennen virallista versiota. Ne on testattu vähemmän ja niissä voi olla enemmän virheitä kuin vakaissa versioissa.
- Etsi vakaa versio ja Etsi esiversio: kaksi painiketta, jotka etsivät GitHubista heti (eivät näy, kun lisäosa on peräisin Lisäosakaupasta).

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
- Kun vaihdat kanavaa, kohdistus siirtyy viestikenttään eikä jäsenluetteloon, ja selaustila pysyy päällä: kirjoita painamalla Enter.

## Päivitykset

Aina kun NVDA käynnistyy ja sen jälkeen 3 tunnin välein lisäosa tarkistaa GitHubista uuden version ja kysyy ennen asennusta: nyt, huomenna, 3 päivän päästä vai 7 päivän päästä. Kysymyksen sulkeminen lykkää sitä päivällä. Kun ”Tarjoa myös esiversiot” on valittuna, se tarjoaa myös testiversioita ja kertoo sen kysymyksessään. Esiversiot on testattu vähemmän ja niissä voi olla enemmän virheitä kuin vakaissa versioissa. Tarkistusta ei tehdä, jos se on asennettu Lisäosakaupasta: Kauppa päivittää sen.

## Ongelmasta ilmoittaminen

Paina NVDA+alt+r kohteella, jossa ongelma esiintyy. Raportti tallennetaan kansioon `%APPDATA%\nvda\discordAppAccess-reports`. Se on anonyymi: ihmisten, palvelinten ja kanavien nimet, viestit ja numerot korvataan neutraaleilla koodeilla (m1, m2, 0) ennen tiedoston tallentamista. Lähetä se kuvauksen kanssa [GitHubiin](https://github.com/Naxedim/DiscordAppAccess/issues).

Kysymykset, ideat ja palaute ovat tervetulleita [keskusteluihin](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Lisenssi

GNU General Public License version 2. Tekijä: Naxedim.

## Julkaisutiedot

Uusin versio on ensimmäisenä.

### 1.5.1

#### Uutta

- Uusi sovellus: valitset, miten uudet viestit ilmoitetaan (kirjoittaja ja teksti, vain kirjoittaja tai ääni), montako luetaan kerralla ja kuinka pitkiä ne voivat olla.
- Uusi sovellus: valitset, milloin viestien aika sanotaan.
- Uusi sovellus: valitset oikoluvun kielen.
- Molemmat sovellukset: valitset, mihin kohdistus siirtyy kanavan avautuessa (viestikenttä, viimeisin viesti tai se, mihin Discord sen asettaa).
- Uusi sovellus, kokeellinen: kirjanmerkit kanaville ja palvelimille, jotta löydät ne nopeasti uudelleen. Ota ne käyttöön asetuksissa.

#### Korjattu

- Uusi sovellus: väärin kirjoitettu sana korvataan nopeammin, kun olet valinnut korjauksen.

### 1.5.0

#### Uutta

- Uusi sovellus: NVDA voi lukea avoimen kanavan uudet viestit heti niiden saapuessa. Oletuksena pois käytöstä; NVDA+alt+a ottaa sen käyttöön tai poistaa käytöstä.
- Uusi sovellus: NVDA+alt+i ja NVDA+alt+o lukevat viimeiset viestit uudelleen poistumatta viestikentästä.
- Uusi sovellus: NVDA kertoo, kuka kirjoittaa, kuten vanhemmassa sovelluksessa; NVDA+alt+e kertoo sen pyydettäessä.
- Vanhempi sovellus: NVDA+alt+n ja NVDA+alt+p kertovat, että ne ovat uutta sovellusta varten.

#### Korjattu

- Uusi sovellus: NVDA+alt+n-komennon jälkeen selaustila toimii heti.
- Uusi sovellus: kun vaihdat kanavaa, kohdistus siirtyy viestikenttään, mutta sitä ei viedä sinulta, jos teet jo jotain muuta.
- Uusi sovellus: kun Discord jäätyy, NVDA ei enää odota sen mukana vaan kertoo, että Discord ei vastaa.
- Uusi sovellus: juuri lähettämääsi tekstiä ei enää lueta uudelleen.
- Uusi sovellus: K, B ja F vievät kohdistimen itse kohteeseen, eivät enää juuri sen eteen.
- Uusi sovellus: NVDA+F7 järjestää otsikot tason mukaan ja toimii valitussa kohteessa, vaikka sivu olisi muuttunut.
- Uusi sovellus: jatkuva luku ei enää vieritä viestejä lukiessaan niitä.
- Uusi sovellus: paluu uusimpiin viesteihin keskeytyy heti, kun teet jotain muuta.
- Uusi sovellus: kahdesti painettuna NVDA+alt+p lukee vain ääniyhteyden tiedot.
- Uusi sovellus: NVDA+alt+r kirjoittaa aina raportin, myös silloin kun sivua ei voi lukea.
- Molemmat sovellukset: päivityksiä etsitään nyt todella 3 tunnin välein, ja ilman verkkoyhteyttä uudelleen 5 minuutin kuluttua.
- Molemmat sovellukset: kun päivitystä tarjotaan, kohdistus on Huomenna-painikkeessa, jotta sillä hetkellä painettu Enter ei asenna sitä; kysymys luetaan uudelleen, kun palaat sen ikkunaan.
- Molemmat sovellukset: jo asennettua päivitystä ei enää tarjota uudelleen ennen NVDA:n uudelleenkäynnistystä.

### 1.4.2

#### Uutta

- Uusi sovellus: nopeampi lukeminen; uusi viesti tai reaktio päivittää vain sen ikkunan osan, jossa se tapahtuu.
- Uusi sovellus: hakukentät (palvelinhaku, Ctrl+K, emojit) ovat muokkauskenttiä; E-näppäin siirtyy niihin.
- Uusi sovellus: NVDA+alt+p kertoo pingin heti; kahdesti painettuna myös keskiarvon ja pakettihävikin.
- Uusi sovellus: D-näppäin tavoittaa kaikki Discordin alueet, ja avoin kanava ilmoitetaan nykyisenä sivuna.
- Uusi sovellus: valikon vaihtoehto, joka avaa muita vaihtoehtoja, ilmoitetaan alivalikkona.
- Vanhempi sovellus: kun vaihdat kanavaa, kohdistus siirtyy viestikenttään eikä jäsenluetteloon.
- Vanhempi sovellus: kun vaihdat kanavaa, selaustila pysyy päällä viestikentässä; kirjoita painamalla Enter.
- Vanhempi sovellus: NVDA+alt+n ja selaustilan asetus eivät enää koske sitä; siinä selaustila pysyy aina käytössä.
- Molemmat sovellukset: jos kanavalle ei voi kirjoittaa, kohdistin siirtyy viimeisimpään viestiin ja NVDA lukee sen.
- Molemmat sovellukset: asetuksissa kaksi painiketta, joilla voi etsiä vakaan päivityksen tai esiversion.
- Molemmat sovellukset: päivityksiä etsitään aina kun NVDA käynnistyy ja 3 tunnin välein; kysymystä voi lykätä 1, 3 tai 7 päivää, ja sen sulkeminen lykkää sitä päivällä.
- Molemmat sovellukset: raportit eivät säilytä teksteistä mitään, eivät edes sanojen pituutta.
- Tässä oppaassa on julkaisutiedot.

#### Korjattu

- Uusi sovellus: kun vaihdat kanavaa, kohdistus siirtyy viestikenttään luotettavammin.
- Uusi sovellus: Ctrl+End viestiluettelossa siirtyy aina viimeisimpään viestiin, ja paljon nopeammin.
- Uusi sovellus: viestistä ei enää katoa tai katkea yhtään sanaa.
- Uusi sovellus: saapuneiden viestit luetaan kellonaikoineen, eikä nimeä enää lueta kahdesti.
- Uusi sovellus: kun kohdistimen alla oleva elementti katoaa, kohdistin pysyy lähellä sen paikkaa.
- Uusi sovellus: Sovellus-näppäin avaa oikean kohteen valikon, vaikka kohde olisi näytön ulkopuolella, ja palaa sitten samaan paikkaan.
- Uusi sovellus: aktiviteetit, palvelintunnisteet ja linkkikortit luetaan kokonaan.

### 1.4.0

#### Uutta

- Molemmat sovellukset: NVDA+alt+n vaihtaa lisäosan selaustilan ja Discordin oman näppäimistökäytön välillä.
- Molemmat sovellukset: Discord App Access -luokka NVDA:n asetuksissa.
- Molemmat sovellukset: tämä opas Discordin 30 kielellä.
- Molemmat sovellukset: raportit ovat anonyymejä.
- Uusi sovellus: kun vaihdat palvelinta tai kanavaa, kohdistus siirtyy viestikenttään.
- Uusi sovellus: kun olet vierittänyt ylöspäin, viestiluettelon jälkeinen painike palauttaa uusimpiin viesteihin; Ctrl+End tekee saman.
- Uusi sovellus: pilkku ja Shift+pilkku hyppäävät luettelon tai viestin loppuun tai alkuun.
- Uusi sovellus: Ctrl+6 avaa 6. palvelimen näppäimistöillä, joilla tämä näppäin antaa "-".
- Uusi sovellus: Enter sulkee tai avaa kanavaluokan ja avaa painikkeet, joissa on valikko.
- Uusi sovellus: Escape sulkee saapuneet, asetukset ja muut valintaikkunat; viestikentässä se palaa selaustilaan.
- Uusi sovellus: painikkeet, jotka näkyvät vain hiiren alla, kuten ”Siirry”, ovat tavoitettavissa.
- Uusi sovellus: NVDA+alt+p kertoo pingin äänikanavalla.
- Uusi sovellus: jos Discord jäätyy, NVDA kertoo siitä sen sijaan, että jäätyisi mukana.

#### Korjattu

- Uusi sovellus: kirjoittaminen viestikentässä ei enää viivästy.
- Uusi sovellus: monirivisiset viestit luetaan kokonaan, rivi riviltä.
- Uusi sovellus: saman henkilön toista viestiä seuraava viesti kertoo kellonaikansa.
- Uusi sovellus: muokatun viestin tekstiä ei enää lueta otsikkona.
- Uusi sovellus: vanhemmat viestit ja pitkät luettelot (kaverit, jäsenet) latautuvat kokonaan, kun luet niitä.
- Uusi sovellus: lukemattomat yksityisviestit palvelinluettelon alussa ovat kukin omalla rivillään, ja jokaisen voi avata.
- Uusi sovellus: Enter ei voi enää lähettää luonnosta vahingossa.
- Uusi sovellus: viestin lähettämisen jälkeen sen viimeinen sana ei enää yhdisty seuraavan ensimmäiseen sanaan.
- Uusi sovellus: puhelun kesto ei enää keskeytä puhetta.
- Uusi sovellus: asetuksissa valittu valintanappi ilmoitetaan valittuna ja arvot luetaan vain kerran.

### 1.3.1

#### Uutta

- Molemmat sovellukset: NVDA+alt+f luettelee viestikentän oikeinkirjoitusvirheet.
- Uusi sovellus: väärin kirjoitetut sanat toistavat äänen kirjoittaessasi, ja Sovellus-näppäin tarjoaa korjauksia.
- Uusi sovellus: vanhemmat viestit latautuvat, kun saavut kanavan alkuun.

#### Korjattu

- Uusi sovellus: viestikentässä Sovellus-näppäin avaa kohdistimen kohdalla olevan sanan valikon.
- Uusi sovellus: viestikentän teksti luetaan vain kerran.

### 1.3.0

#### Uutta

- Tuki uudelle Discord-sovellukselle (Phoenix): selaustila kuten verkkosivulla, pikanavigointinäppäimineen, otsikoineen ja alueineen, sivulla, joka seuraa Discordia itse.
- Uusi sovellus: Enter palvelimella tai yksityisviestillä avaa sen.
- Uusi sovellus: mikrofoni ja ääni ovat kytkimiä; Ctrl+Vaihto+M ja Ctrl+Vaihto+D kertovat, mikä muuttui.
- Uusi sovellus: Sovellus-näppäin avaa sen kohteen valikon, jonka kohdalla olet.

### 1.2.1

#### Korjattu

- Päivityskysymys ei enää jäädytä NVDA:ta, ja se luetaan ennen painikkeitaan.

### 1.2.0

#### Korjattu

- Lisäosa toimii yhdessä Discord Message Hotkeys -lisäosan kanssa.

### 1.1.0

#### Uutta

- Lisäosa tarkistaa päivitykset kerran päivässä; voit asentaa heti tai pyytää kysymään uudelleen huomenna tai 7 päivän kuluttua.

### 1.0.0

Ensimmäinen julkinen versio, vanhemmalle sovellukselle.

#### Uutta

- Kontekstivalikot luetaan kokonaan; käyttäjän äänenvoimakkuuden liukusäätimellä ylös ja alas liikkuvat valikossa.
- Palvelinluettelo siirtyy itse kohdistustilaan.
- Kameran, näytön jakamisen ja aktiviteettien painikkeet kertovat, mitä ne tekevät.
- Lisäosa puhuu Discordin 30 kieltä ja tarkistaa päivitykset GitHubista.

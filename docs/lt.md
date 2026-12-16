# Discord App Access

Discord App Access yra NVDA papildinys, padedantis naudotis abiem Discord darbalaukio programomis su ekrano skaitytuvu:

- **nauja programa**, parašyta Rust kalba (Discord ją vadina Phoenix; ją galima pasirinkti per Nustatymai > Phoenix);
- **senesnė programa**, sukurta su Chromium.

Papildinys veikia su visomis Discord kalbomis: jis remiasi programų struktūra, o ne jų tekstais. Jo paties pranešimai ir šis vadovas pateikiami 30 Discord kalbų.

## Įdiegimas

1. Atsisiųskite `.nvda-addon` failą iš [naujausio leidimo](https://github.com/Naxedim/DiscordAppAccess/releases/latest) arba įdiekite papildinį iš NVDA papildinių parduotuvės.
2. Atidarykite failą ir patvirtinkite: NVDA įdiegs papildinį ir paprašys paleisti iš naujo.
3. Jei naudojote ankstesnį papildinį pavadinimu „Discord Phoenix Access“ arba „discordAccess“, pašalinkite jį: Discord App Access atlieka viską, ką darė jie.

Papildiniui reikia NVDA 2025.1 arba naujesnės versijos.

## Nauja programa (Phoenix)

Nauja programa NVDA nepateikia tinklalapio: be šio papildinio naršymo režimo nėra visai. Papildinys jį sukuria pagal Discord naršyklėje, su tomis pačiomis antraštėmis, sritimis, sąrašais ir vaidmenimis.

### Lango skaitymas

- Naršymo režimas veikia kaip tinklalapyje: rodyklės skaito langą, veikia sparčiosios naršymo klavišai (H – kiekviena žinutė, D – sritys, B – mygtukai, K – nuorodos, E – redagavimo laukai, F – formos laukai, I – sąrašo elementai), NVDA+F7 parodo elementų sąrašą, Enter aktyvina, Shift su rodyklėmis pažymi tekstą.
- NVDA+F5 iš naujo perskaito visą langą.
- Puslapis seka Discord: kai keičiate kanalus ir kai ateina naujų žinučių, jums nieko nedarant.
- Kiekviena žinutė yra sąrašo elementas; jos antraštė (autorius ir laikas) yra 3 lygio antraštė. Žinutė, einanti po to paties žmogaus žinutės, prasideda laiku.
- Gautieji, nustatymai, Soundboard ir ekrano bendrinimas yra dialogo langai su tinklalapio antraštėmis.
- Enter ant serverio ar privačios žinutės ją atidaro; Enter ant kanalų kategorijos ją suskleidžia arba išskleidžia.
- Escape uždaro dialogo langą, kuriame esate, net jei Discord paliko fokusą kitur. Žinutės lauke Escape grąžina į naršymo režimą.

### Žinutės

- Pasiekus pirmąsias kanalo žinutes, įkeliamos senesnės.
- Pakilus aukštyn, po paskutinės įkeltos žinutės atsiranda mygtukas „Eiti į naujausias žinutes“, o Ctrl+End žinučių sąraše daro tą patį: Discord grįžta prie naujausių žinučių, o žymeklis pereina prie paskutinės. Kitur Ctrl+End lieka NVDA klavišu.
- Draugų, privačių žinučių ir narių sąrašai, pasiekus jų pabaigą, įkelia likusius elementus.

### Rašymas ir rašyba

Nauja programa nepasako NVDA, kurie žodžiai parašyti neteisingai. Papildinys naudoja „Windows“ rašybos tikrintuvą (tą patį, kurį naudoja Edge ir Word) jūsų NVDA kalba arba „Windows“ kalba, jei NVDA kalbos žodyno nėra.

- Žinutės lauke NVDA, kai įvedate neteisingai parašytą žodį, atkuria rašybos klaidos garsą ir skaito klaidas taip, kaip naršyklėje.
- NVDA+alt+f parodo lauko rašybos klaidų sąrašą.
- Programų klavišas ant neteisingai parašyto žodžio atveria meniu: pataisymai, Ignoruoti, Pridėti į žodyną ir paties Discord meniu.

### Meniu ir jungikliai

- Programų klavišas ir Shift+F10 atveria elemento, kuriame esate, meniu (nauja programa atveria po pele esančio elemento meniu).
- Meniu rodyklės nebesustoja ant žymimųjų langelių; rodyklė kairėn submeniu grąžina prie parinkties, kuri jį atvėrė.
- Mikrofonas ir garsas yra jungikliai (klavišas X). Ctrl+Shift+M ir Ctrl+Shift+D, paties Discord klavišai, pasako, kas pasikeitė.
- Kameros, ekrano bendrinimo ir veiklos mygtukai pasako, ką jie daro.

### Balsas

- Balso kanale NVDA+alt+p pasako vidutinį vėlinimą, paskutinį vėlinimą ir paketų praradimą. Papildinys atveria balso informacijos langą, perskaito jį ir uždaro.

### Serveriai

- Ctrl+6 atveria 6-ą serverių sąrašo elementą klaviatūrose, kuriose šis klavišas duoda „-“ (prancūziškas AZERTY): nauja programa pati to nedaro.

## Senesnė programa

- Kontekstiniai meniu (Programų klavišas ant žmogaus, kanalo ar žinutės) perskaitomi visiškai, įskaitant dalis, kurių Discord nepateikia parinkties pavadinime; parinktis, atverianti submeniu, tai pasako.
- Naudotojo garsumo slankiklyje rodyklės kairėn ir dešinėn keičia garsumą, rodyklės aukštyn ir žemyn pereina prie kitų meniu parinkčių.
- Kai Discord numeta fokusą į puslapį, nors meniu dar atidarytas, fokusas grįžta prie paskutinės parinkties. NVDA+alt+m tai padaro rankiniu būdu.
- Serverių sąrašas pats persijungia į fokusavimo režimą: vienas serveris eilutėje.
- Kameros, ekrano bendrinimo ir veiklos mygtukai pasako, ką jie daro.

## Klavišai

Visi šie klavišai veikia tik Discord. Juos galima pakeisti NVDA įvesties gestuose, kategorijoje Discord.

| Klavišas | Veiksmas |
| --- | --- |
| NVDA+F5 | Nauja programa: iš naujo perskaityti visą langą |
| NVDA+F7 | Nauja programa: elementų sąrašas (antraštės, nuorodos, mygtukai...) |
| Escape | Nauja programa: uždaryti dialogo langą, kuriame esate; žinutės lauke – grįžti į naršymo režimą |
| Ctrl+End | Nauja programa, žinučių sąraše pakilus aukštyn: grįžti prie naujausių žinučių |
| Programų klavišas, Shift+F10 | Nauja programa: elemento, kuriame esate, meniu; ant neteisingai parašyto žodžio – pataisymai |
| NVDA+alt+f | Parodyti žinutės lauko rašybos klaidų sąrašą |
| NVDA+alt+p | Nauja programa, balso kanale: pasakyti ryšio vėlinimą |
| Ctrl+Shift+M, Ctrl+Shift+D | Nauja programa: paties Discord klavišai mikrofonui ir garsui; NVDA pasako, kas pasikeitė |
| Ctrl+6 | Nauja programa, klaviatūrose, kuriose šis klavišas duoda „-“: atverti 6-ą serverių sąrašo elementą |
| NVDA+alt+m | Senesnė programa: grįžti prie paskutinės meniu parinkties |
| NVDA+alt+r | Parašyti ataskaitą apie esamą elementą abiejose programose |

## Atnaujinimai

Kartą per dieną papildinys „GitHub“ ieško naujesnės versijos ir prieš diegdamas paklausia: Įdiegti dabar, Rytoj (taip pat Escape) arba Priminti po 7 dienų. Šis tikrinimas išjungtas, kai papildinys įdiegtas iš NVDA papildinių parduotuvės, kuri atnaujinimus tvarko pati. Rankinio tikrinimo klavišą galima priskirti NVDA įvesties gestuose, kategorijoje Discord.

## Ką papildinys daro jūsų vardu

Nauja programa NVDA neleidžia kai kurių dalykų atlikti. Tik šiais atvejais papildinys veikia kaip naudotojas, Discord lange:

- **Pelės ratukas**: įkelti senesnėms žinutėms, sugrąžinti naujausias, įkelti likusią sąrašo dalį ir parodyti sąrašo elementą prieš atveriant jo meniu. Ratukas yra Discord langui siunčiamas pranešimas: pelės žymeklis nejuda.
- **Dešinysis pelės klavišas**: Programų klavišas ir Shift+F10 atveria elemento, kuriame esate, meniu spustelėjus dešiniuoju klavišu jo vietoje.
- **Klavišai**: neteisingai parašytam žodžiui pakeisti įvedamas pataisymas per Discord langui siunčiamus pranešimus, o ne tikrais klavišų paspaudimais. Enter siunčiamas serveriui, privačiai žinutei, mygtukui su meniu ar langui atverti; Escape siunčiamas grąžinus fokusą į dialogo langą, kad Discord jį uždarytų.

Kur nauja programa siūlo veikti per UI Automation, papildinys tai naudoja ir nieko nesiunčia. Senesnėje programoje papildinys tik perduoda Discord jūsų pačių klavišus.

## Privatumas ir tinklas

Vienintelis ryšys yra kasdienis atnaujinimų tikrinimas šio papildinio „GitHub“ leidimuose (jo nėra, kai papildinys įdiegtas iš papildinių parduotuvės). Niekas nerenkama ir niekur nesiunčiama.

## Problemos pranešimas

1. Eikite prie elemento, kuriame kyla problema, ir paspauskite NVDA+alt+r: papildinys parašo ataskaitą ir pasako „Discord ataskaita įrašyta“.
2. Ataskaitos yra aplanke `%APPDATA%\nvda\discordAppAccess-reports`. Jose gali būti žmonių, serverių ir kanalų pavadinimų: perskaitykite jas prieš dalindamiesi.
3. Atidarykite problemą [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) su ataskaita ir aprašykite, ką darėte.

## Kiti papildiniai

Discord App Access veikia kartu su papildiniu Discord Message Hotkeys: NVDA įkelia tik vieną Discord modulį, todėl šis papildinys iš pradžių įkelia savo ir remiasi kitu, kurio klavišai toliau veikia. Jokia kita programa ir joks kitas papildinys neliečiami.

## Licencija

GNU General Public License 2 versija. Autorius: Naxedim.

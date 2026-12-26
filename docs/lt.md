# Discord App Access

Leidžia naudotis abiem Discord darbalaukio programomis su NVDA: nauja programa (Phoenix) ir senesne. Veikia su visomis Discord kalbomis. Reikalingas NVDA 2025.1 arba naujesnis.

## Du būdai naudoti Discord

Discord programoje paspaudus NVDA+alt+n bet kada galima perjungti tarp jų; NVDA pasako, kuris įjungtas. Pasirinkimas išlieka paleidus NVDA iš naujo.

- Priedo būdas (pagal numatytuosius nustatymus įjungta): naršymo režimas, kaip tinklalapyje, su visais toliau aprašytais patobulinimais.
- Paties Discord būdas: priedas nekuria puslapio. Judate paties Discord klavišais (Tab, rodyklės, F6), o visi Discord klavišai pasiekia Discord, pavyzdžiui, Q, R ar E ant žinutės.

Tas pats pasirinkimas yra NVDA nustatymuose, kategorijoje Discord App Access: „Naudoti naršymo režimą Discord programoje“.

## Klavišai

Šie klavišai veikia tik Discord programoje. Juos galima pakeisti NVDA įvesties gestų lange, kategorijoje Discord.

- NVDA+F5: dar kartą perskaityti visą langą (nauja programa).
- NVDA+F7: antraščių, nuorodų, mygtukų ir kitų elementų sąrašas (nauja programa).
- Escape: uždaryti dialogo langą, kuriame esate; žinutės lauke grįžti į naršymo režimą.
- Ctrl+End: žinučių sąraše eiti į paskutinę žinutę.
- Applications arba Shift+F10: elemento, kuriame esate, meniu; ties klaidingai parašytu žodžiu – pataisymai.
- NVDA+alt+f: išvardyti rašybos klaidas žinutės lauke.
- NVDA+alt+p: balso kanale pasakyti ryšio vėlinimą (ping); paspaudus du kartus – ir vidurkį bei paketų praradimą.
- Ctrl+Shift+M ir Ctrl+Shift+D: Discord klavišai mikrofonui ir garsui; NVDA pasako, kas pasikeitė.
- Ctrl+6: atidaryti 6-ą serverį klaviatūrose, kuriose šis klavišas rašo „-“ (prancūziška AZERTY).
- NVDA+alt+m: grįžti prie paskutinio meniu punkto (senesnė programa).
- NVDA+alt+r: išsaugoti anoniminę ataskaitą apie esamą elementą.
- NVDA+alt+n: perjungti tarp priedo būdo ir paties Discord būdo (naršymo režimas įjungtas arba išjungtas).

## Nustatymai

NVDA nustatymuose kategorija Discord App Access turi tris parinktis:

- Naudoti naršymo režimą Discord programoje (pagal numatytuosius nustatymus įjungta). Kai išjungta, priedas nekuria puslapio: naudojatės paties Discord klaviatūros prieiga (Tab, rodyklės, F6), o visi Discord klavišai pasiekia Discord, pavyzdžiui, Q, R ar E ant žinutės. NVDA+alt+n daro tą patį.
- Kartą per dieną tikrinti naujinimus GitHub (nerodoma, kai priedas gautas iš priedų parduotuvės Add-on Store).
- Siūlyti ir išankstines versijas (pagal numatytuosius nustatymus išjungta; nerodoma, kai priedas gautas iš priedų parduotuvės Add-on Store). Išankstinės versijos yra bandomosios versijos, skelbiamos GitHub prieš oficialiąją. Jos mažiau išbandytos ir gali turėti daugiau klaidų nei stabilios versijos.

## Nauja programa

- Veikia paties Discord klaviatūros prieiga: F6 perkelia tarp jo sričių, Tab tarp elementų. Priedas papildomai prideda naršymo režimą, kaip senesnėje programoje.
- Discord languose (prisegtos žinutės, gautieji) pelė užvedama ant žinutės po NVDA žymekliu, todėl galima pasiekti mygtukus, kurie rodomi tik po pele, pavyzdžiui, „Pereiti“. Discord turi būti priekiniame plane.
- Naršymo režimas veikia kaip tinklalapyje: rodyklės, greitosios naršymo klavišai (H žinutėms, D sritims, B mygtukams, K nuorodoms, E redagavimo laukams, I sąrašo elementams), Enter aktyvuoja.
- Puslapis pats seka Discord: naujos žinutės, kanalų pasikeitimai.
- Pakeitus kanalą, fokusas pereina į žinutės lauką; kur rašyti negalima, žymeklis pereina prie paskutinės žinutės.
- Senesnės žinutės įkeliamos, kai pasiekiate kanalo viršų; ilgi sąrašai (draugai, nariai) įkeliami, kai pasiekiate jų pabaigą.
- Enter ant serverio ar tiesioginės žinutės ją atidaro; ant kanalų kategorijos – sutraukia arba išskleidžia.
- Rašant klaidingi žodžiai grojami NVDA klaidos garsu.
- Mikrofonas ir garsas yra jungikliai: paspauskite X, kad juos pasiektumėte.
- Kablelis ir Shift+kablelis peršoka į sąrašo ar pranešimo pabaigą arba pradžią.
- Jei „Discord“ užstringa, NVDA tai pasako, užuot strigęs kartu.

## Senesnė programa

- Kontekstiniai meniu perskaitomi visiškai; ant naudotojo garsumo slankiklio kairė ir dešinė keičia garsumą, aukštyn ir žemyn judama per meniu.
- Serverių sąrašas pats persijungia į fokuso režimą.
- Pakeitus kanalą, fokusas pereina į žinutės lauką, o ne į narių sąrašą.

## Naujinimai

Kartą per dieną priedas patikrina, ar GitHub yra nauja versija, ir paklausia prieš ją įdiegdamas. Pažymėjus „Siūlyti ir išankstines versijas“, jis siūlo ir bandomąsias versijas ir tai pasako savo klausime. Išankstinės versijos mažiau išbandytos ir gali turėti daugiau klaidų nei stabilios versijos. Jei jis įdiegtas iš Priedų parduotuvės, tikrinimo nėra: jį atnaujina parduotuvė.

## Pranešimas apie problemą

Paspauskite NVDA+alt+r ant elemento, kuriame kyla problema. Ataskaita išsaugoma aplanke `%APPDATA%\nvda\discordAppAccess-reports`. Ji anoniminė: žmonių vardai, serverių ir kanalų pavadinimai, žinutės ir skaičiai prieš išsaugant failą pakeičiami neutraliais kodais (m1, m2, 0). Atsiųskite ją su aprašymu per [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Klausimai, idėjos ir atsiliepimai laukiami [diskusijose](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licencija

GNU General Public License version 2. Autorius: Naxedim.

# Discord App Access

Discord App Access este un supliment NVDA care face ambele aplicații Discord pentru calculator mai ușor de folosit cu un cititor de ecran:

- **aplicația nouă**, scrisă în Rust (Discord o numește Phoenix; poate fi aleasă din Setări > Phoenix);
- **aplicația mai veche**, construită pe Chromium.

Funcționează în toate limbile Discord: se bazează pe structura aplicațiilor, niciodată pe textele lor. Mesajele proprii și acest ghid sunt disponibile în cele 30 de limbi ale Discord.

## Instalare

1. Descărcați fișierul `.nvda-addon` din [cea mai recentă versiune](https://github.com/Naxedim/DiscordAppAccess/releases/latest) sau instalați suplimentul din Add-on Store din NVDA.
2. Deschideți fișierul și confirmați: NVDA instalează suplimentul și cere o repornire.
3. Dacă ați folosit suplimentul anterior numit „Discord Phoenix Access” sau „discordAccess”, eliminați-l: Discord App Access face tot ce făceau ele.

Suplimentul necesită NVDA 2025.1 sau o versiune mai nouă.

## Aplicația nouă (Phoenix)

Aplicația nouă nu oferă NVDA nicio pagină web: fără acest supliment nu există deloc mod de navigare. Suplimentul construiește unul, după modelul Discord într-un browser web, cu aceleași titluri, regiuni, liste și roluri.

### Citirea ferestrei

- Modul de navigare funcționează ca pe o pagină web: săgețile citesc fereastra, funcționează tastele de navigare rapidă (H pentru fiecare mesaj, D pentru regiuni, B pentru butoane, K pentru legături, E pentru câmpuri de editare, F pentru câmpuri de formular, I pentru elemente de listă), NVDA+F7 listează elementele, Enter activează, Shift cu săgețile selectează textul.
- NVDA+F5 citește din nou toată fereastra.
- Pagina urmărește Discord: când schimbați canalul și când sosesc mesaje noi, fără să faceți nimic.
- Fiecare mesaj este un element de listă; antetul său (autorul și ora) este un titlu de nivel 3. Un mesaj care urmează după altul de la aceeași persoană începe cu ora.
- Inbox-ul, setările, Soundboard și partajarea ecranului sunt casete de dialog, cu titlurile paginii web.
- Enter pe un server sau pe un mesaj direct îl deschide; Enter pe o categorie de canale o restrânge sau o extinde.
- Escape închide caseta de dialog în care vă aflați, chiar și când Discord a lăsat focalizarea în altă parte. În câmpul de mesaj, Escape revine la modul de navigare.

### Mesaje

- Când ajungeți la primele mesaje ale unui canal, sunt încărcate cele mai vechi.
- După ce ați derulat în sus, un buton „Mergi la mesajele recente” urmează după ultimul mesaj încărcat, iar Ctrl+End în lista de mesaje face același lucru: Discord revine la cele mai recente mesaje, iar cursorul merge la ultimul. În alte locuri, Ctrl+End rămâne tasta NVDA.
- Listele de prieteni, de mesaje directe și de membri încarcă restul elementelor când ajungeți la sfârșitul lor.

### Scriere și ortografie

Aplicația nouă nu spune NVDA ce cuvinte sunt scrise greșit. Suplimentul folosește verificatorul ortografic din Windows (cel folosit de Edge și Word), în limba NVDA sau în limba Windows, dacă cea din NVDA nu are dicționar.

- În câmpul de mesaj, NVDA redă sunetul de eroare de ortografie când tastați un cuvânt scris greșit și citește erorile așa cum o face într-un browser.
- NVDA+alt+f listează erorile de ortografie ale câmpului.
- Tasta Applications pe un cuvânt scris greșit deschide un meniu: corecturile, Ignoră, Adaugă în dicționar și meniul propriu al Discord.

### Meniuri și comutatoare

- Tasta Applications și Shift+F10 deschid meniul elementului pe care vă aflați (aplicația nouă deschide meniul elementului aflat sub mouse).
- În meniuri, săgețile nu se mai blochează pe casetele de selectare; săgeata stânga dintr-un submeniu revine la opțiunea care l-a deschis.
- Microfonul și sunetul sunt comutatoare (tasta X). Ctrl+Shift+M și Ctrl+Shift+D, tastele proprii ale Discord, spun ce s-a schimbat.
- Butoanele pentru cameră, partajarea ecranului și activitate spun ce fac.

### Voce

- Într-un canal vocal, NVDA+alt+p spune latența medie, ultima latență și pierderea de pachete. Suplimentul deschide fereastra cu detaliile vocii, o citește și o închide.

### Servere

- Ctrl+6 deschide al 6-lea element din lista de servere pe tastaturile pe care această tastă dă „-” (AZERTY francez): aplicația nouă nu o face singură.

## Aplicația mai veche

- Meniurile contextuale (tasta Applications pe o persoană, un canal sau un mesaj) sunt citite integral, inclusiv părțile pe care Discord le lasă în afara numelui opțiunii; o opțiune care deschide un submeniu spune acest lucru.
- Pe glisorul de volum al utilizatorului, săgețile stânga și dreapta schimbă volumul, iar săgețile sus și jos trec la celelalte opțiuni ale meniului.
- Când Discord pierde focalizarea pe pagină cât timp un meniu este încă deschis, focalizarea revine la ultima opțiune. NVDA+alt+m o face manual.
- Lista de servere trece singură în modul de focalizare: un server pe linie.
- Butoanele pentru cameră, partajarea ecranului și activitate spun ce fac.

## Taste

Toate aceste taste funcționează numai în Discord. Ele pot fi schimbate în Gesturi de intrare din NVDA, categoria Discord.

| Tastă | Acțiune |
| --- | --- |
| NVDA+F5 | Aplicația nouă: citește din nou toată fereastra |
| NVDA+F7 | Aplicația nouă: lista elementelor (titluri, legături, butoane...) |
| Escape | Aplicația nouă: închide caseta de dialog în care vă aflați; în câmpul de mesaj, înapoi la modul de navigare |
| Ctrl+End | Aplicația nouă, în lista de mesaje după derularea în sus: înapoi la cele mai recente mesaje |
| Applications, Shift+F10 | Aplicația nouă: meniul elementului pe care vă aflați; pe un cuvânt scris greșit, corecturile |
| NVDA+alt+f | Listează erorile de ortografie ale câmpului de mesaj |
| NVDA+alt+p | Aplicația nouă, într-un canal vocal: spune ping-ul conexiunii |
| Ctrl+Shift+M, Ctrl+Shift+D | Aplicația nouă: tastele proprii ale Discord pentru microfon și sunet; NVDA spune ce s-a schimbat |
| Ctrl+6 | Aplicația nouă, tastaturi pe care această tastă dă „-”: deschide al 6-lea element din lista de servere |
| NVDA+alt+m | Aplicația mai veche: înapoi la ultima opțiune din meniu |
| NVDA+alt+r | Scrie un raport despre elementul curent, în ambele aplicații |

## Actualizări

O dată pe zi, suplimentul caută o versiune mai nouă pe GitHub și întreabă înainte de a o instala: Instalează acum, Mâine (și Escape) sau Amintește-mi peste 7 zile. Această verificare este dezactivată când suplimentul a fost instalat din Add-on Store din NVDA, care se ocupă singur de actualizări. O tastă pentru verificarea manuală poate fi atribuită în Gesturi de intrare din NVDA, categoria Discord.

## Ce face suplimentul în locul dumneavoastră

Aplicația nouă nu oferă NVDA nicio modalitate de a face anumite lucruri. Numai în aceste cazuri, suplimentul acționează așa cum ar face-o un utilizator, în fereastra Discord:

- **Rotița mouse-ului**: pentru a încărca mesajele mai vechi, pentru a aduce înapoi mesajele recente, pentru a încărca restul unei liste și pentru a aduce un element al unei liste în câmpul vizual înainte de a se deschide meniul său. Rotița este un mesaj trimis ferestrei Discord: cursorul mouse-ului nu se mișcă.
- **Clic dreapta**: tasta Applications și Shift+F10 deschid meniul elementului pe care vă aflați printr-un clic dreapta în locul său.
- **Taste**: înlocuirea unui cuvânt scris greșit tastează corectura, prin mesaje trimise ferestrei Discord, nu prin apăsări reale de taste. Enter este trimis pentru a deschide un server, un mesaj direct, un buton cu meniu sau o fereastră; Escape este trimis după ce focalizarea a fost readusă într-o casetă de dialog, pentru ca Discord să o închidă.

Oriunde aplicația nouă oferă o cale de a acționa prin UI Automation, suplimentul o folosește și nu trimite nimic. În aplicația mai veche, suplimentul transmite doar tastele dumneavoastră către Discord.

## Confidențialitate și rețea

Singura conexiune este verificarea zilnică a actualizărilor în versiunile GitHub ale acestui supliment (niciuna când a fost instalat din Add-on Store). Nimic nu este colectat sau trimis nicăieri.

## Raportarea unei probleme

1. Mergeți la elementul la care apare problema și apăsați NVDA+alt+r: suplimentul scrie un raport și spune „Raport Discord salvat”.
2. Rapoartele se află în folderul `%APPDATA%\nvda\discordAppAccess-reports`. Pot conține nume de persoane, servere și canale: citiți-le înainte de a le distribui.
3. Deschideți o problemă pe [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) cu raportul și cu ceea ce ați făcut.

## Alte suplimente

Discord App Access funcționează alături de suplimentul Discord Message Hotkeys: NVDA încarcă un singur modul pentru Discord, așa că acest supliment îl pune pe al său primul și se sprijină pe celălalt, ale cărui taste continuă să funcționeze. Nicio altă aplicație și niciun alt supliment nu sunt afectate.

## Licență

GNU General Public License versiunea 2. Autor: Naxedim.

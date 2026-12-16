# Discord App Access

Face utilizabile cu NVDA ambele aplicații Discord pentru desktop: aplicația nouă (Phoenix) și cea mai veche. Funcționează în orice limbă a Discord. Necesită NVDA 2025.1 sau o versiune mai nouă.

## Taste

Aceste taste funcționează doar în Discord. Pot fi schimbate în Gesturi de intrare din NVDA, categoria Discord.

- NVDA+F5: citește din nou întreaga fereastră (aplicația nouă).
- NVDA+F7: lista de titluri, linkuri, butoane și alte elemente (aplicația nouă).
- Escape: închide dialogul în care vă aflați; în câmpul de mesaj, înapoi la modul de navigare.
- Ctrl+End: în lista de mesaje, după ce ați derulat în sus, înapoi la cele mai recente mesaje.
- Applications sau Shift+F10: meniul elementului pe care vă aflați; pe un cuvânt scris greșit, corecturile.
- NVDA+alt+f: listează greșelile de ortografie din câmpul de mesaj.
- NVDA+alt+p: pe un canal vocal, spune ping-ul.
- Ctrl+Shift+M și Ctrl+Shift+D: tastele Discord pentru microfon și sunet; NVDA spune ce s-a schimbat.
- Ctrl+6: deschide al 6-lea server, pe tastaturile la care această tastă dă „-” (AZERTY franțuzesc).
- NVDA+alt+m: înapoi la ultima opțiune din meniu (aplicația veche).
- NVDA+alt+r: salvează un raport despre elementul curent.
- NVDA+alt+n: activează sau dezactivează modul de navigare în Discord.

## Setări

În setările NVDA, categoria Discord App Access are două opțiuni:

- Folosește modul de navigare în Discord (activată implicit). Când este dezactivată, suplimentul nu creează nicio pagină: folosiți accesul propriu de la tastatură al Discord (Tab, săgeți, F6), iar toate tastele Discord ajung la Discord, de exemplu Q, R sau E pe un mesaj. NVDA+alt+n face același lucru.
- Caută actualizări pe GitHub o dată pe zi (nu este afișată când suplimentul provine din Add-on Store).

## Aplicația nouă

- Accesul propriu de la tastatură al Discord funcționează: F6 se mută între zonele sale, Tab între elemente. Suplimentul adaugă deasupra modul de navigare, ca la aplicația veche.
- În ferestrele Discord (mesaje fixate, mesaje primite), mesajul de sub cursorul NVDA este survolat cu mouse-ul, astfel încât butoanele care apar doar sub mouse, precum „Sari”, pot fi atinse. Discord trebuie să fie în prim-plan.
- Modul de navigare funcționează ca pe o pagină web: săgeți, taste de navigare rapidă (H pentru mesaje, D pentru regiuni, B pentru butoane, K pentru linkuri, E pentru câmpuri de editare, I pentru elemente de listă), Enter pentru activare.
- Pagina urmărește singură Discord: mesaje noi, schimbări de canal.
- Mesajele mai vechi se încarcă atunci când ajungeți la începutul unui canal; listele lungi (prieteni, membri) se încarcă atunci când ajungeți la sfârșitul lor.
- Enter pe un server sau pe un mesaj direct îl deschide; pe o categorie de canale, o restrânge sau o extinde.
- Cuvintele scrise greșit redau sunetul de eroare al NVDA pe măsură ce tastați.
- Microfonul și sunetul sunt comutatoare: apăsați X pentru a ajunge la ele.
- Virgula și Shift+virgulă sar la sfârșitul sau la începutul unei liste sau al unui mesaj.
- Dacă Discord îngheață, NVDA spune acest lucru, în loc să înghețe împreună cu el.

## Aplicația veche

- Meniurile contextuale sunt citite integral; pe glisorul de volum al utilizatorului, stânga și dreapta schimbă volumul, iar sus și jos se deplasează prin meniu.
- Lista de servere trece singură în modul de focalizare.

## Actualizări

O dată pe zi, suplimentul verifică pe GitHub dacă există o versiune nouă și întreabă înainte de a o instala. Nu se face nicio verificare dacă a fost instalat din Magazinul de suplimente (Add-on Store).

## Raportarea unei probleme

Apăsați NVDA+alt+r pe elementul la care apare problema. Raportul este salvat în `%APPDATA%\nvda\discordAppAccess-reports`; numele și textele din el sunt mascate, deci nu conține nimic personal. Trimiteți-l cu o descriere pe [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Întrebările, ideile și părerile sunt binevenite în [discuții](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licență

GNU General Public License version 2. Autor: Naxedim.

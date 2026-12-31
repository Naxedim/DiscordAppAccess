# Discord App Access

Face utilizabile cu NVDA ambele aplicații Discord pentru desktop: aplicația nouă (Phoenix) și cea mai veche. Funcționează în orice limbă a Discord. Necesită NVDA 2025.1 sau o versiune mai nouă.

## Două moduri de a folosi Discord

În aplicația nouă, apăsați NVDA+alt+n pentru a trece de la unul la altul, oricând; NVDA spune care este activ. Alegerea se păstrează după repornirea NVDA.

- Modul suplimentului (activat implicit): modul de navigare, ca pe o pagină web, cu toate îmbunătățirile descrise mai jos.
- Modul propriu al Discord: suplimentul nu creează nicio pagină. Vă deplasați cu tastele Discord (Tab, săgeți, F6), iar toate tastele Discord ajung la Discord, de exemplu Q, R sau E pe un mesaj.

Aceeași alegere se găsește în setările NVDA, categoria Discord App Access: „Folosește modul de navigare în noua aplicație Discord”. Aplicația veche este deja o pagină web: păstrează mereu modul de navigare, iar acolo NVDA+spațiu este de ajuns pentru a folosi tastele proprii ale Discord.

## Taste

Aceste taste funcționează doar în Discord. Cele care încep cu NVDA+alt pot fi schimbate: aflându-vă în Discord, deschideți meniul NVDA, Preferințe, Gesturi de intrare, categoria Discord.

- NVDA+F5: citește din nou întreaga fereastră (aplicația nouă).
- NVDA+F7: lista de titluri, linkuri, butoane și alte elemente (aplicația nouă).
- Escape: închide dialogul în care vă aflați; în câmpul de mesaj, înapoi la modul de navigare.
- Ctrl+End: în lista de mesaje, mergi la ultimul mesaj.
- Applications sau Shift+F10: meniul elementului pe care vă aflați; pe un cuvânt scris greșit, corecturile.
- NVDA+alt+f: listează greșelile de ortografie din câmpul de mesaj.
- NVDA+alt+p: pe un canal vocal, spune ping-ul; la două apăsări, și media și pierderea de pachete (aplicația nouă).
- NVDA+alt+i: citește ultimul mesaj, apoi pe cele anterioare; NVDA+alt+o revine spre ultimul. Rămâi unde ești, chiar și în mijlocul unei fraze (aplicația nouă).
- NVDA+alt+a: citește automat mesajele noi sau oprește citirea (aplicația nouă).
- NVDA+alt+e: spune cine scrie (aplicația nouă).
- NVDA+alt+v: pune o ancoră pe canalul sau serverul pe care vă aflați ori o elimină; NVDA+alt+d: lista ancorelor; NVDA+alt+q și NVDA+alt+w: ancora anterioară și următoare (aplicația nouă, experimental, dezactivat implicit).
- Ctrl+Shift+M și Ctrl+Shift+D: tastele Discord pentru microfon și sunet; NVDA spune ce s-a schimbat.
- Ctrl+6: deschide al 6-lea server, pe tastaturile la care această tastă dă „-” (AZERTY franțuzesc).
- NVDA+alt+m: înapoi la ultima opțiune din meniu (aplicația veche).
- NVDA+alt+r: salvează un raport anonim despre elementul curent.
- NVDA+alt+n: trece de la modul suplimentului la modul propriu al Discord și invers, cu modul de navigare activat sau dezactivat (aplicația nouă).

## Setări

În setările NVDA, categoria Discord App Access are douăsprezece opțiuni și două butoane:

- Folosește modul de navigare în noua aplicație Discord (activată implicit). Când este dezactivată, suplimentul nu creează nicio pagină: folosiți accesul propriu de la tastatură al Discord (Tab, săgeți, F6), iar toate tastele Discord ajung la Discord, de exemplu Q, R sau E pe un mesaj. NVDA+alt+n face același lucru. Aplicația veche nu se schimbă.
- Focalizarea la deschiderea unui canal (implicit „În câmpul de mesaj”): în ambele aplicații. Într-un canal în care nu puteți scrie, prima opțiune citește ultimul mesaj.
- Citește automat mesajele noi din canalul deschis (dezactivat implicit): NVDA spune autorul și textul fiecărui mesaj care sosește, în timp ce rămâi în câmpul de mesaj. Pe un canal foarte activ, vorbește des. NVDA+alt+a face același lucru.
- Anunță mesajele noi ca (implicit „Autor și text”): autorul și textul, doar autorul sau doar un sunet scurt.
- Numărul maxim de mesaje noi citite odată (implicit 5, de la 1 la 20): când sosesc mai multe deodată, NVDA spune câte sunt, apoi le citește doar pe ultimele.
- Lungimea mesajelor noi (implicit „Mesajul întreg”): NVDA oprește mesajele lungi după 100, 200, 500 sau 1000 de caractere și spune că mesajul a fost trunchiat. NVDA+alt+i citește întotdeauna mesajul întreg.
- Ora mesajului (implicit „La recitirea mesajelor”): nu este spusă niciodată, este spusă cu NVDA+alt+i și NVDA+alt+o sau este spusă întotdeauna, și când sosește un mesaj.
- Anunță cine scrie în conversația deschisă (activat implicit), ca în aplicația veche.
- Limba verificatorului ortografic (implicit „Automat”, adică limba NVDA): una dintre limbile pentru care Windows are un dicționar.
- Folosește ancore pe canale și servere (experimental, dezactivat implicit): numai în aplicația nouă. O ancoră marchează un canal sau un server, ca să îl regăsiți repede. În listă (NVDA+alt+d), Enter deschide ancora, chiar și pe alt server, iar Delete o elimină. Lista este un arbore: fiecare server, cu canalele lui dedesubt. NVDA+alt+q și NVDA+alt+w doar mută focalizarea între ancorele serverului deschis. Într-un canal vocal nu se intră niciodată automat: focalizarea merge pe el, iar dumneavoastră apăsați Enter. Ancorele sunt salvate numai pe calculatorul dumneavoastră.
- Caută automat actualizări pe GitHub (nu este afișată când suplimentul provine din Add-on Store).
- Oferă și versiuni preliminare (dezactivată implicit; nu este afișată când suplimentul provine din Add-on Store). Versiunile preliminare sunt versiuni de test publicate pe GitHub înaintea celei oficiale. Sunt mai puțin testate și pot avea mai multe erori decât versiunile stabile.
- Caută o versiune stabilă și Caută o versiune preliminară: două butoane care verifică imediat pe GitHub (nu sunt afișate când suplimentul provine din Add-on Store).

## Aplicația nouă

- Accesul propriu de la tastatură al Discord funcționează: F6 se mută între zonele sale, Tab între elemente. Suplimentul adaugă deasupra modul de navigare, ca la aplicația veche.
- În ferestrele Discord (mesaje fixate, mesaje primite), mesajul de sub cursorul NVDA este survolat cu mouse-ul, astfel încât butoanele care apar doar sub mouse, precum „Sari”, pot fi atinse. Discord trebuie să fie în prim-plan.
- Modul de navigare funcționează ca pe o pagină web: săgeți, taste de navigare rapidă (H pentru mesaje, D pentru regiuni, B pentru butoane, K pentru linkuri, E pentru câmpuri de editare, I pentru elemente de listă), Enter pentru activare.
- Pagina urmărește singură Discord: mesaje noi, schimbări de canal.
- Când schimbați canalul, focalizarea trece în câmpul de mesaj; unde nu puteți scrie, cursorul trece la ultimul mesaj.
- Mesajele mai vechi se încarcă atunci când ajungeți la începutul unui canal; listele lungi (prieteni, membri) se încarcă atunci când ajungeți la sfârșitul lor.
- Enter pe un server sau pe un mesaj direct îl deschide; pe o categorie de canale, o restrânge sau o extinde.
- Cuvintele scrise greșit redau sunetul de eroare al NVDA pe măsură ce tastați.
- Microfonul și sunetul sunt comutatoare: apăsați X pentru a ajunge la ele.
- Virgula și Shift+virgulă sar la sfârșitul sau la începutul unei liste sau al unui mesaj.
- Dacă Discord îngheață, NVDA spune acest lucru, în loc să înghețe împreună cu el.

## Aplicația veche

- Meniurile contextuale sunt citite integral; pe glisorul de volum al utilizatorului, stânga și dreapta schimbă volumul, iar sus și jos se deplasează prin meniu.
- Lista de servere trece singură în modul de focalizare.
- Când schimbați canalul, focalizarea trece în câmpul de mesaj, nu în lista de membri, iar modul de navigare rămâne activat: apăsați Enter pentru a scrie.

## Actualizări

La fiecare pornire a NVDA și apoi la fiecare 3 ore, suplimentul verifică pe GitHub dacă există o versiune nouă și întreabă înainte de a o instala: acum, mâine, peste 3 zile sau peste 7 zile. Închiderea întrebării o amână cu o zi. Cu „Oferă și versiuni preliminare” bifat, oferă și versiuni de test și spune acest lucru în întrebarea sa. Versiunile preliminare sunt mai puțin testate și pot avea mai multe erori decât versiunile stabile. Nu se face nicio verificare dacă a fost instalat din Magazinul de suplimente (Add-on Store): îl actualizează magazinul.

## Raportarea unei probleme

Apăsați NVDA+alt+r pe elementul la care apare problema. Raportul este salvat în `%APPDATA%\nvda\discordAppAccess-reports`. Este anonim: numele de persoane, de servere și de canale, mesajele și numerele sunt înlocuite cu coduri neutre (m1, m2, 0) înainte de salvarea fișierului. Trimiteți-l cu o descriere pe [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Întrebările, ideile și părerile sunt binevenite în [discuții](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licență

GNU General Public License version 2. Autor: Naxedim.

## Note de versiune

Cea mai recentă versiune este prima.

### 1.5.1

#### Noutăți

- Aplicația nouă: alegeți cum sunt anunțate mesajele noi (autor și text, doar autorul sau un sunet), câte sunt citite odată și cât de lungi pot fi.
- Aplicația nouă: alegeți când este spusă ora mesajelor.
- Aplicația nouă: alegeți limba verificatorului ortografic.
- Ambele aplicații: alegeți unde merge focalizarea la deschiderea unui canal (câmpul de mesaj, ultimul mesaj sau unde o pune Discord).
- Aplicația nouă, experimental: ancore pe canale și servere, ca să le regăsiți repede. Activați-le în setări.

#### Corecturi

- Aplicația nouă: un cuvânt scris greșit este înlocuit mai repede după ce alegeți corectura.

### 1.5.0

#### Noutăți

- Aplicația nouă: NVDA poate citi mesajele noi din canalul deschis imediat ce sosesc. Dezactivat implicit; NVDA+alt+a activează sau dezactivează acest lucru.
- Aplicația nouă: NVDA+alt+i și NVDA+alt+o recitesc ultimele mesaje fără să părăsești câmpul de mesaj.
- Aplicația nouă: NVDA spune cine scrie, ca în aplicația veche; NVDA+alt+e o spune la cerere.
- Aplicația veche: NVDA+alt+n și NVDA+alt+p spun că sunt pentru aplicația nouă.

#### Corecturi

- Aplicația nouă: după NVDA+alt+n, modul de navigare funcționează imediat.
- Aplicația nouă: când schimbați canalul, focalizarea trece în câmpul de mesaj fără să vă fie luată dacă faceți deja altceva.
- Aplicația nouă: când Discord îngheață, NVDA nu mai așteaptă odată cu el și spune că Discord nu răspunde.
- Aplicația nouă: textul pe care tocmai l-ați trimis nu mai este citit din nou.
- Aplicația nouă: K, B și F pun cursorul chiar pe element, nu chiar înaintea lui.
- Aplicația nouă: NVDA+F7 ordonează titlurile după nivel și acționează asupra elementului ales chiar dacă pagina s-a schimbat.
- Aplicația nouă: Rostește tot nu mai derulează mesajele în timp ce le citește.
- Aplicația nouă: revenirea la mesajele recente se oprește imediat ce faceți altceva.
- Aplicația nouă: la două apăsări, NVDA+alt+p citește doar detaliile despre voce.
- Aplicația nouă: NVDA+alt+r scrie întotdeauna un raport, chiar și când pagina nu poate fi citită.
- Ambele aplicații: actualizările sunt căutate cu adevărat la fiecare 3 ore și din nou după 5 minute când nu există rețea.
- Ambele aplicații: când este propusă o actualizare, focalizarea este pe Mâine, pentru ca un Enter apăsat în acel moment să nu o instaleze; întrebarea este rostită din nou când reveniți în fereastra ei.
- Ambele aplicații: o actualizare deja instalată nu mai este propusă din nou înainte de repornirea NVDA.

### 1.4.2

#### Noutăți

- Aplicația nouă: citire mai rapidă; un mesaj nou sau o reacție reîmprospătează doar partea din fereastră în care apare.
- Aplicația nouă: câmpurile de căutare (căutarea pe server, Ctrl+K, emoji) sunt câmpuri de editare; tasta E duce la ele.
- Aplicația nouă: NVDA+alt+p spune imediat ping-ul; la două apăsări, și media și pierderea de pachete.
- Aplicația nouă: tasta D ajunge la fiecare regiune din Discord, iar canalul deschis este anunțat ca pagina curentă.
- Aplicația nouă: o opțiune de meniu care deschide alte opțiuni este anunțată ca submeniu.
- Aplicația veche: când schimbați canalul, focalizarea trece în câmpul de mesaj, nu în lista de membri.
- Aplicația veche: când schimbați canalul, modul de navigare rămâne activat în câmpul de mesaj; apăsați Enter pentru a scrie.
- Aplicația veche: NVDA+alt+n și setarea modului de navigare nu se mai aplică; ea păstrează mereu modul de navigare.
- Ambele aplicații: unde nu puteți scrie, cursorul trece la ultimul mesaj, iar NVDA îl citește.
- Ambele aplicații: două butoane în setări, pentru a căuta o versiune stabilă sau o versiune preliminară.
- Ambele aplicații: actualizările sunt căutate la fiecare pornire a NVDA și la fiecare 3 ore; întrebarea poate fi amânată cu 1, 3 sau 7 zile, iar închiderea ei o amână cu o zi.
- Ambele aplicații: rapoartele nu păstrează nimic din texte, nici măcar lungimea cuvintelor.
- Acest ghid are note de versiune.

#### Corecturi

- Aplicația nouă: când schimbați canalul, focalizarea trece mai sigur în câmpul de mesaj.
- Aplicația nouă: Ctrl+End în lista de mesaje merge întotdeauna la ultimul mesaj, și mult mai repede.
- Aplicația nouă: niciun cuvânt dintr-un mesaj nu se mai pierde sau nu mai este tăiat.
- Aplicația nouă: mesajele primite sunt citite împreună cu ora lor, iar numele nu mai este citit de două ori.
- Aplicația nouă: când elementul de sub cursor dispare, cursorul rămâne aproape de locul său.
- Aplicația nouă: tasta Applications deschide meniul elementului corect chiar și când acesta este în afara ecranului, apoi revine în același loc.
- Aplicația nouă: activitățile, etichetele de server și cardurile de linkuri sunt citite integral.

### 1.4.0

#### Noutăți

- Ambele aplicații: NVDA+alt+n trece de la modul de navigare al suplimentului la accesul propriu de la tastatură al Discord și invers.
- Ambele aplicații: categoria Discord App Access în setările NVDA.
- Ambele aplicații: acest ghid, în cele 30 de limbi ale Discord.
- Ambele aplicații: rapoartele sunt anonime.
- Aplicația nouă: când schimbați serverul sau canalul, focalizarea trece în câmpul de mesaj.
- Aplicația nouă: după derularea în sus, un buton aflat după lista de mesaje duce înapoi la mesajele recente; Ctrl+End face același lucru.
- Aplicația nouă: virgula și Shift+virgulă sar la sfârșitul sau la începutul unei liste sau al unui mesaj.
- Aplicația nouă: Ctrl+6 deschide al 6-lea server pe tastaturile la care această tastă dă „-”.
- Aplicația nouă: Enter restrânge sau extinde o categorie de canale și deschide butoanele care au un meniu.
- Aplicația nouă: Escape închide mesajele primite, setările și alte dialoguri; în câmpul de mesaj, revine la modul de navigare.
- Aplicația nouă: butoanele care apar doar sub mouse, precum „Sari”, pot fi atinse.
- Aplicația nouă: NVDA+alt+p spune ping-ul pe un canal vocal.
- Aplicația nouă: dacă Discord îngheață, NVDA spune acest lucru, în loc să înghețe împreună cu el.

#### Corecturi

- Aplicația nouă: tastarea în câmpul de mesaj nu mai are întârzieri.
- Aplicația nouă: mesajele pe mai multe rânduri sunt citite integral, rând cu rând.
- Aplicația nouă: un mesaj care urmează după altul de la aceeași persoană își spune ora.
- Aplicația nouă: textul unui mesaj editat nu mai este citit ca titlu.
- Aplicația nouă: mesajele mai vechi și listele lungi (prieteni, membri) se încarcă complet pe măsură ce le citiți.
- Aplicația nouă: mesajele directe necitite din partea de sus a listei de servere sunt câte unul pe rând și fiecare poate fi deschis.
- Aplicația nouă: Enter nu mai poate trimite din greșeală o ciornă.
- Aplicația nouă: după trimiterea unui mesaj, ultimul său cuvânt nu mai este lipit de primul cuvânt al următorului.
- Aplicația nouă: durata apelului nu mai întrerupe vorbirea.
- Aplicația nouă: în setări, butonul radio ales este anunțat ca bifat, iar valorile sunt citite o singură dată.

### 1.3.1

#### Noutăți

- Ambele aplicații: NVDA+alt+f listează greșelile de ortografie din câmpul de mesaj.
- Aplicația nouă: cuvintele scrise greșit redau un sunet pe măsură ce tastați, iar tasta Applications oferă corecturi.
- Aplicația nouă: mesajele mai vechi se încarcă atunci când ajungeți la începutul unui canal.

#### Corecturi

- Aplicația nouă: în câmpul de mesaj, tasta Applications deschide meniul cuvântului de la cursor.
- Aplicația nouă: textul din câmpul de mesaj este citit o singură dată.

### 1.3.0

#### Noutăți

- Suport pentru noua aplicație Discord (Phoenix): mod de navigare ca pe o pagină web, cu taste de navigare rapidă, titluri și regiuni, pe o pagină care urmărește singură Discord.
- Aplicația nouă: Enter pe un server sau pe un mesaj direct îl deschide.
- Aplicația nouă: microfonul și sunetul sunt comutatoare; Ctrl+Shift+M și Ctrl+Shift+D spun ce s-a schimbat.
- Aplicația nouă: tasta Applications deschide meniul elementului pe care vă aflați.

### 1.2.1

#### Corecturi

- Întrebarea despre actualizare nu mai blochează NVDA și este citită înaintea butoanelor ei.

### 1.2.0

#### Corecturi

- Suplimentul funcționează împreună cu suplimentul Discord Message Hotkeys.

### 1.1.0

#### Noutăți

- Suplimentul caută actualizări o dată pe zi; puteți instala imediat sau puteți fi întrebat din nou mâine ori peste 7 zile.

### 1.0.0

Prima versiune publică, pentru aplicația veche.

#### Noutăți

- Meniurile contextuale sunt citite integral; pe glisorul de volum al utilizatorului, sus și jos se deplasează prin meniu.
- Lista de servere trece singură în modul de focalizare.
- Butoanele pentru cameră, partajarea ecranului și activitate spun ce fac.
- Suplimentul vorbește cele 30 de limbi ale Discord și caută actualizări pe GitHub.

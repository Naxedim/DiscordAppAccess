# Discord App Access

Omogućuje korištenje obje Discordove desktop aplikacije s NVDA čitačem: nove aplikacije (Phoenix) i starije. Radi na svim jezicima Discorda. Potreban je NVDA 2025.1 ili noviji.

## Dva načina korištenja Discorda

U novoj aplikaciji pritisnite NVDA+alt+n za prebacivanje između njih, u bilo kojem trenutku; NVDA kaže koji je uključen. Odabir se čuva nakon ponovnog pokretanja NVDA.

- Način dodatka (prema zadanim postavkama uključeno): modus pregleda, kao na web-stranici, sa svim poboljšanjima opisanima u nastavku.
- Discordov vlastiti način: dodatak ne stvara stranicu. Krećete se Discordovim tipkama (Tab, strelice, F6), a sve Discordove tipke stižu do njega, na primjer Q, R ili E na poruci.

Isti se odabir nalazi u NVDA postavkama, kategorija Discord App Access: „Koristi modus pregleda u novoj aplikaciji Discord“. Starija aplikacija već je web-stranica: uvijek zadržava modus pregleda, a za Discordove tipke u njoj dovoljno je NVDA+razmaknica.

## Tipke

Ove tipke rade samo u Discordu. One koje počinju s NVDA+alt mogu se promijeniti: dok ste u Discordu, otvorite NVDA izbornik, Opcije, Ulazne geste, kategorija Discord.

- NVDA+F5: ponovno pročitaj cijeli prozor (nova aplikacija).
- NVDA+F7: popis naslova, poveznica, gumba i drugih elemenata (nova aplikacija).
- Escape: zatvori dijalog u kojem se nalaziš; u polju za poruku, povratak u modus pregleda.
- Ctrl+End: u popisu poruka, idi na posljednju poruku.
- Applications ili Shift+F10: izbornik elementa na kojem se nalaziš; na pogrešno napisanoj riječi, ispravci.
- NVDA+alt+f: popis pravopisnih pogrešaka u polju za poruku.
- NVDA+alt+p: u glasovnom kanalu, izgovori ping; dvaput pritisnuto, i prosjek i gubitak paketa (nova aplikacija).
- NVDA+alt+i: pročitaj zadnju poruku, zatim prethodne; NVDA+alt+o vraća se prema zadnjoj. Ostajete gdje jeste, čak i usred rečenice (nova aplikacija).
- NVDA+alt+a: automatski čitaj nove poruke ili prestani s tim (nova aplikacija).
- NVDA+alt+e: izgovori tko piše (nova aplikacija).
- NVDA+alt+v: postavi oznaku na kanal ili poslužitelj na kojem ste ili je ukloni; NVDA+alt+d: popis oznaka; NVDA+alt+q i NVDA+alt+w: prethodna i sljedeća oznaka (nova aplikacija, eksperimentalno, prema zadanim postavkama isključeno).
- Ctrl+Shift+M i Ctrl+Shift+D: Discordove tipke za mikrofon i zvuk; NVDA kaže što se promijenilo.
- Ctrl+6: otvori 6. poslužitelj, na tipkovnicama na kojima ta tipka daje "-" (francuski AZERTY).
- NVDA+alt+m: povratak na zadnju opciju izbornika (starija aplikacija).
- NVDA+alt+r: spremi anonimno izvješće o trenutnom elementu.
- NVDA+alt+n: prebacivanje između načina dodatka i Discordovog vlastitog načina, modus pregleda uključen ili isključen (nova aplikacija).

## Postavke

U NVDA postavkama kategorija Discord App Access ima dvanaest opcija i dva gumba:

- Koristi modus pregleda u novoj aplikaciji Discord (prema zadanim postavkama uključeno). Kada je isključeno, dodatak ne stvara stranicu: koristite Discordov vlastiti pristup tipkovnicom (Tab, strelice, F6), a sve Discordove tipke stižu do njega, na primjer Q, R ili E na poruci. NVDA+alt+n radi isto. Starija aplikacija se ne mijenja.
- Fokus pri otvaranju kanala (zadano „U polju za poruku”): u obje aplikacije. U kanalu u kojem ne možete pisati prvi izbor čita posljednju poruku.
- Automatski čitaj nove poruke otvorenog kanala (zadano isključeno): NVDA izgovara autora i tekst svake pristigle poruke dok ostajete u polju za poruku. U vrlo aktivnom kanalu govori često. NVDA+alt+a radi isto.
- Nove poruke najavljuj kao (zadano Autor i tekst): autor i tekst, samo autor ili samo kratki zvuk.
- Najveći broj novih poruka pročitanih odjednom (zadano 5, od 1 do 20): kad ih istodobno stigne više, NVDA kaže koliko ih je, a zatim čita samo posljednje.
- Duljina novih poruka (zadano Cijela poruka): NVDA prekida duge poruke nakon 100, 200, 500 ili 1000 znakova i kaže da je poruka skraćena. NVDA+alt+i uvijek čita cijelu poruku.
- Vrijeme poruke (zadano Pri ponovnom čitanju poruka): nikad se ne izgovara, izgovara se uz NVDA+alt+i i NVDA+alt+o ili se uvijek izgovara, i kad poruka stigne.
- Izgovori tko piše u otvorenom razgovoru (zadano uključeno), kao u starijoj aplikaciji.
- Jezik provjere pravopisa (zadano Automatski, jezik NVDA): jedan od jezika za koje Windows ima rječnik.
- Koristi oznake na kanalima i poslužiteljima (eksperimentalno, prema zadanim postavkama isključeno): samo u novoj aplikaciji. Oznaka obilježava kanal ili poslužitelj kako biste ga brzo ponovno pronašli. Na popisu (NVDA+alt+d) Enter otvara oznaku, čak i na drugom poslužitelju, a Delete je uklanja. Popis je stablo: svaki poslužitelj, a ispod njega njegovi kanali. NVDA+alt+q i NVDA+alt+w samo premještaju fokus između oznaka otvorenog poslužitelja. Glasovnom kanalu nikada se ne pridružujete automatski: fokus odlazi na njega, a vi pritisnete Enter. Oznake se spremaju samo na vašem računalu.
- Automatski provjeri ažuriranja na GitHubu (ne prikazuje se kada dodatak dolazi iz trgovine Add-on Store).
- Nudi i probne verzije (prema zadanim postavkama isključeno; ne prikazuje se kada dodatak dolazi iz trgovine Add-on Store). Probne verzije su testne verzije objavljene na GitHubu prije službene. Manje su testirane i mogu imati više pogrešaka od stabilnih verzija.
- Potraži stabilnu verziju i Potraži probnu verziju: dva gumba koja odmah traže na GitHubu (ne prikazuju se kada dodatak dolazi iz trgovine Add-on Store).

## Nova aplikacija

- Discordov vlastiti pristup tipkovnicom radi: F6 se kreće između njegovih područja, Tab između elemenata. Dodatak povrh toga dodaje modus pregleda, kao kod starije aplikacije.
- U Discordovim prozorima (prikvačene poruke, pristigla pošta) poruka pod NVDA kursorom označava se mišem, pa se mogu dosegnuti gumbi koji se pojavljuju samo pod mišem, poput „Idi“. Discord mora biti u prvom planu.
- Modus pregleda radi kao na web stranici: strelice, tipke za brzu navigaciju (H za poruke, D za regije, B za gumbe, K za poveznice, E za polja za uređivanje, I za stavke popisa), Enter za aktiviranje.
- Stranica sama prati Discord: nove poruke, promjene kanala.
- Kad promijenite kanal, fokus ide u polje za poruku; gdje ne možete pisati, kursor ide na posljednju poruku.
- Starije poruke učitavaju se kad stigneš na vrh kanala; dugi popisi (prijatelji, članovi) učitavaju se kad stigneš do njihova kraja.
- Enter na poslužitelju ili izravnoj poruci otvara ga; na kategoriji kanala, sažima je ili proširuje.
- Pogrešno napisane riječi sviraju NVDA-ov zvuk pogreške dok tipkaš.
- Mikrofon i zvuk su prekidači: pritisni X da stigneš do njih.
- Zarez i Shift+zarez skaču na kraj ili početak popisa ili poruke.
- Ako se Discord zamrzne, NVDA to kaže umjesto da se zamrzne s njim.

## Starija aplikacija

- Kontekstni izbornici čitaju se u cijelosti; na klizaču glasnoće korisnika, lijevo i desno mijenjaju glasnoću, gore i dolje kreću se kroz izbornik.
- Popis poslužitelja sam prelazi u način fokusa.
- Kad promijenite kanal, fokus ide u polje za poruku, a ne na popis članova, a modus pregleda ostaje uključen: pritisnite Enter za pisanje.

## Ažuriranja

Pri svakom pokretanju NVDA-a, a zatim svaka 3 sata, dodatak provjerava GitHub za novu verziju i pita prije instalacije: sada, sutra, za 3 dana ili za 7 dana. Zatvaranje pitanja odgađa ga za jedan dan. Kad je uključeno „Nudi i probne verzije“, nudi i testne verzije i to kaže u svom pitanju. Probne verzije su manje testirane i mogu imati više pogrešaka od stabilnih verzija. Provjere nema ako je instaliran iz Add-on Storea: Store ga ažurira.

## Prijava problema

Pritisni NVDA+alt+r na elementu na kojem se problem pojavljuje. Izvješće se sprema u `%APPDATA%\nvda\discordAppAccess-reports`. Anonimno je: imena osoba, poslužitelja i kanala, poruke i brojevi zamjenjuju se neutralnim oznakama (m1, m2, 0) prije spremanja datoteke. Pošalji ga s opisom na [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Pitanja, ideje i povratne informacije dobrodošli su u [raspravama](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licenca

GNU General Public License version 2. Autor: Naxedim.

## Bilješke o izdanjima

Najnovija verzija je prva.

### 1.5.1

#### Novo

- Nova aplikacija: birate kako se najavljuju nove poruke (autor i tekst, samo autor ili zvuk), koliko ih se čita odjednom i koliko mogu biti duge.
- Nova aplikacija: birate kada se izgovara vrijeme poruka.
- Nova aplikacija: birate jezik provjere pravopisa.
- Obje aplikacije: birate kamo ide fokus pri otvaranju kanala (polje za poruku, posljednja poruka ili gdje ga postavi Discord).
- Nova aplikacija, eksperimentalno: oznake na kanalima i poslužiteljima kako biste ih brzo ponovno pronašli. Uključite ih u postavkama.

#### Ispravljeno

- Nova aplikacija: pogrešno napisana riječ brže se zamjenjuje nakon što odaberete ispravak.

### 1.5.0

#### Novo

- Nova aplikacija: NVDA može čitati nove poruke otvorenog kanala čim stignu. Zadano isključeno; NVDA+alt+a to uključuje ili isključuje.
- Nova aplikacija: NVDA+alt+i i NVDA+alt+o ponovno čitaju zadnje poruke bez napuštanja polja za poruku.
- Nova aplikacija: NVDA izgovara tko piše, kao u starijoj aplikaciji; NVDA+alt+e to izgovara na zahtjev.
- Starija aplikacija: NVDA+alt+n i NVDA+alt+p kažu da su namijenjeni novoj aplikaciji.

#### Ispravljeno

- Nova aplikacija: nakon NVDA+alt+n modus pregleda radi odmah.
- Nova aplikacija: kad promijenite kanal, fokus ide u polje za poruku, ali vam se ne oduzima ako već radite nešto drugo.
- Nova aplikacija: kad se Discord zamrzne, NVDA više ne čeka s njim i kaže da Discord ne reagira.
- Nova aplikacija: tekst koji ste upravo poslali više se ne čita ponovno.
- Nova aplikacija: K, B i F postavljaju kursor na sam element, a ne više neposredno ispred njega.
- Nova aplikacija: NVDA+F7 razvrstava naslove po razini i djeluje na odabrani element čak i ako se stranica promijenila.
- Nova aplikacija: Izgovori sve više ne pomiče poruke dok ih čita.
- Nova aplikacija: povratak na nedavne poruke prekida se čim počnete raditi nešto drugo.
- Nova aplikacija: kad se pritisne dvaput, NVDA+alt+p čita samo pojedinosti o glasovnoj vezi.
- Nova aplikacija: NVDA+alt+r uvijek zapisuje izvješće, čak i kad se stranica ne može pročitati.
- Obje aplikacije: ažuriranja se sada doista traže svaka 3 sata, a kad nema mreže, ponovno nakon 5 minuta.
- Obje aplikacije: kad se ponudi ažuriranje, fokus je na gumbu Sutra, tako da ga Enter pritisnut u tom trenutku ne instalira; pitanje se ponovno izgovara kad se vratite u njegov prozor.
- Obje aplikacije: već instalirano ažuriranje više se ne nudi ponovno prije ponovnog pokretanja NVDA-a.

### 1.4.2

#### Novo

- Nova aplikacija: brže čitanje; nova poruka ili reakcija osvježava samo dio prozora u kojem se pojavila.
- Nova aplikacija: polja za pretraživanje (pretraživanje poslužitelja, Ctrl+K, emoji) sada su polja za uređivanje; tipka E vodi do njih.
- Nova aplikacija: NVDA+alt+p odmah izgovara ping; dvaput pritisnuto, i prosjek i gubitak paketa.
- Nova aplikacija: tipka D dolazi do svake regije Discorda, a otvoreni kanal najavljuje se kao trenutna stranica.
- Nova aplikacija: opcija izbornika koja otvara druge opcije najavljuje se kao podizbornik.
- Starija aplikacija: kad promijenite kanal, fokus ide u polje za poruku umjesto na popis članova.
- Starija aplikacija: kad promijenite kanal, modus pregleda ostaje uključen u polju za poruku; pritisnite Enter za pisanje.
- Starija aplikacija: NVDA+alt+n i postavka modusa pregleda više se ne odnose na nju; uvijek zadržava modus pregleda.
- Obje aplikacije: gdje ne možete pisati, kursor ide na posljednju poruku i NVDA je pročita.
- Obje aplikacije: dva gumba u postavkama za traženje stabilnog ažuriranja ili probne verzije.
- Obje aplikacije: ažuriranja se traže pri svakom pokretanju NVDA-a i svaka 3 sata; pitanje se može odgoditi za 1, 3 ili 7 dana, a zatvaranje ga odgađa za jedan dan.
- Obje aplikacije: izvješća ne čuvaju ništa od tekstova, čak ni duljinu riječi.
- Ovaj vodič sadrži bilješke o izdanjima.

#### Ispravljeno

- Nova aplikacija: kad promijenite kanal, fokus pouzdanije ide u polje za poruku.
- Nova aplikacija: Ctrl+End u popisu poruka uvijek ide na posljednju poruku, i to mnogo brže.
- Nova aplikacija: nijedna riječ poruke više se ne gubi niti odsijeca.
- Nova aplikacija: poruke u pristigloj pošti čitaju se s vremenom, a ime se više ne čita dvaput.
- Nova aplikacija: kad element pod kursorom nestane, kursor ostaje blizu njegova mjesta.
- Nova aplikacija: tipka Applications otvara izbornik pravog elementa čak i kad je izvan zaslona, a zatim se vraća na isto mjesto.
- Nova aplikacija: aktivnosti, oznake poslužitelja i kartice poveznica čitaju se u cijelosti.

### 1.4.0

#### Novo

- Obje aplikacije: NVDA+alt+n prebacuje između modusa pregleda dodatka i Discordovog vlastitog pristupa tipkovnicom.
- Obje aplikacije: kategorija Discord App Access u NVDA postavkama.
- Obje aplikacije: ovaj vodič, na 30 jezika Discorda.
- Obje aplikacije: izvješća su anonimna.
- Nova aplikacija: kad promijenite poslužitelj ili kanal, fokus ide u polje za poruku.
- Nova aplikacija: nakon pomicanja prema gore, gumb iza popisa poruka vraća na nedavne poruke; Ctrl+End radi isto.
- Nova aplikacija: zarez i Shift+zarez skaču na kraj ili početak popisa ili poruke.
- Nova aplikacija: Ctrl+6 otvara 6. poslužitelj na tipkovnicama na kojima ta tipka daje "-".
- Nova aplikacija: Enter sažima ili proširuje kategoriju kanala i otvara gumbe koji imaju izbornik.
- Nova aplikacija: Escape zatvara pristiglu poštu, postavke i druge dijaloge; u polju za poruku vraća u modus pregleda.
- Nova aplikacija: mogu se dosegnuti gumbi koji se pojavljuju samo pod mišem, poput „Idi“.
- Nova aplikacija: NVDA+alt+p izgovara ping u glasovnom kanalu.
- Nova aplikacija: ako se Discord zamrzne, NVDA to kaže umjesto da se zamrzne s njim.

#### Ispravljeno

- Nova aplikacija: tipkanje u polju za poruku više ne kasni.
- Nova aplikacija: poruke od više redaka čitaju se u cijelosti, redak po redak.
- Nova aplikacija: poruka koja slijedi drugu poruku iste osobe kaže svoje vrijeme.
- Nova aplikacija: tekst uređene poruke više se ne čita kao naslov.
- Nova aplikacija: starije poruke i dugi popisi (prijatelji, članovi) potpuno se učitavaju dok ih čitate.
- Nova aplikacija: nepročitane izravne poruke na vrhu popisa poslužitelja nalaze se svaka u svom retku i svaka se može otvoriti.
- Nova aplikacija: Enter više ne može greškom poslati skicu.
- Nova aplikacija: nakon slanja poruke njezina se zadnja riječ više ne spaja s prvom riječi sljedeće.
- Nova aplikacija: trajanje poziva više ne prekida govor.
- Nova aplikacija: u postavkama se odabrani izborni gumb najavljuje kao potvrđen, a vrijednosti se čitaju jednom.

### 1.3.1

#### Novo

- Obje aplikacije: NVDA+alt+f daje popis pravopisnih pogrešaka u polju za poruku.
- Nova aplikacija: pogrešno napisane riječi sviraju zvuk dok tipkate, a tipka Applications nudi ispravke.
- Nova aplikacija: starije poruke učitavaju se kad dođete na vrh kanala.

#### Ispravljeno

- Nova aplikacija: u polju za poruku tipka Applications otvara izbornik riječi kod kursora.
- Nova aplikacija: tekst polja za poruku čita se samo jednom.

### 1.3.0

#### Novo

- Podrška za novu Discord aplikaciju (Phoenix): modus pregleda kao na web-stranici, s tipkama za brzu navigaciju, naslovima i regijama, na stranici koja sama prati Discord.
- Nova aplikacija: Enter na poslužitelju ili izravnoj poruci otvara ga.
- Nova aplikacija: mikrofon i zvuk su prekidači; Ctrl+Shift+M i Ctrl+Shift+D kažu što se promijenilo.
- Nova aplikacija: tipka Applications otvara izbornik elementa na kojem se nalazite.

### 1.2.1

#### Ispravljeno

- Pitanje o ažuriranju više ne zamrzava NVDA i čita se prije svojih gumba.

### 1.2.0

#### Ispravljeno

- Dodatak radi zajedno s dodatkom Discord Message Hotkeys.

### 1.1.0

#### Novo

- Dodatak jednom dnevno provjerava ažuriranja; možete odmah instalirati ili tražiti da vas ponovno pita sutra ili za 7 dana.

### 1.0.0

Prva javna verzija, za stariju aplikaciju.

#### Novo

- Kontekstni izbornici čitaju se u cijelosti; na klizaču glasnoće korisnika, gore i dolje kreću se kroz izbornik.
- Popis poslužitelja sam prelazi u način fokusa.
- Gumbi za kameru, dijeljenje zaslona i aktivnosti kažu što rade.
- Dodatak govori 30 jezika Discorda i provjerava ažuriranja na GitHubu.

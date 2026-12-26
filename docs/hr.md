# Discord App Access

Omogućuje korištenje obje Discordove desktop aplikacije s NVDA čitačem: nove aplikacije (Phoenix) i starije. Radi na svim jezicima Discorda. Potreban je NVDA 2025.1 ili noviji.

## Dva načina korištenja Discorda

Pritisnite NVDA+alt+n u Discordu za prebacivanje između njih, u bilo kojem trenutku; NVDA kaže koji je uključen. Odabir se čuva nakon ponovnog pokretanja NVDA.

- Način dodatka (prema zadanim postavkama uključeno): način pregledavanja, kao na web-stranici, sa svim poboljšanjima opisanima u nastavku.
- Discordov vlastiti način: dodatak ne stvara stranicu. Krećete se Discordovim tipkama (Tab, strelice, F6), a sve Discordove tipke stižu do njega, na primjer Q, R ili E na poruci.

Isti se odabir nalazi u NVDA postavkama, kategorija Discord App Access: „Koristi način pregledavanja u Discordu“.

## Tipke

Ove tipke rade samo u Discordu. Mogu se promijeniti u NVDA-inim Input gestures, u kategoriji Discord.

- NVDA+F5: ponovno pročitaj cijeli prozor (nova aplikacija).
- NVDA+F7: popis naslova, poveznica, gumba i drugih elemenata (nova aplikacija).
- Escape: zatvori dijalog u kojem se nalaziš; u polju za poruku, povratak u način pregledavanja.
- Ctrl+End: u popisu poruka, idi na posljednju poruku.
- Applications ili Shift+F10: izbornik elementa na kojem se nalaziš; na pogrešno napisanoj riječi, ispravci.
- NVDA+alt+f: popis pravopisnih pogrešaka u polju za poruku.
- NVDA+alt+p: u glasovnom kanalu, izgovori ping; dvaput pritisnuto, i prosjek i gubitak paketa.
- Ctrl+Shift+M i Ctrl+Shift+D: Discordove tipke za mikrofon i zvuk; NVDA kaže što se promijenilo.
- Ctrl+6: otvori 6. poslužitelj, na tipkovnicama na kojima ta tipka daje "-" (francuski AZERTY).
- NVDA+alt+m: povratak na zadnju opciju izbornika (starija aplikacija).
- NVDA+alt+r: spremi anonimno izvješće o trenutnom elementu.
- NVDA+alt+n: prebacivanje između načina dodatka i Discordovog vlastitog načina (način pregledavanja uključen ili isključen).

## Postavke

U NVDA postavkama kategorija Discord App Access ima tri opcije:

- Koristi način pregledavanja u Discordu (prema zadanim postavkama uključeno). Kada je isključeno, dodatak ne stvara stranicu: koristite Discordov vlastiti pristup tipkovnicom (Tab, strelice, F6), a sve Discordove tipke stižu do njega, na primjer Q, R ili E na poruci. NVDA+alt+n radi isto.
- Provjeri ažuriranja na GitHubu jednom dnevno (ne prikazuje se kada dodatak dolazi iz trgovine Add-on Store).
- Nudi i probne verzije (prema zadanim postavkama isključeno; ne prikazuje se kada dodatak dolazi iz trgovine Add-on Store). Probne verzije su testne verzije objavljene na GitHubu prije službene. Manje su testirane i mogu imati više pogrešaka od stabilnih verzija.

## Nova aplikacija

- Discordov vlastiti pristup tipkovnicom radi: F6 se kreće između njegovih područja, Tab između elemenata. Dodatak povrh toga dodaje način pregledavanja, kao kod starije aplikacije.
- U Discordovim prozorima (prikvačene poruke, pristigla pošta) poruka pod NVDA kursorom označava se mišem, pa se mogu dosegnuti gumbi koji se pojavljuju samo pod mišem, poput „Idi“. Discord mora biti u prvom planu.
- Način pregledavanja radi kao na web stranici: strelice, tipke za brzu navigaciju (H za poruke, D za regije, B za gumbe, K za poveznice, E za polja za uređivanje, I za stavke popisa), Enter za aktiviranje.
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
- Kad promijenite kanal, fokus ide u polje za poruku, a ne na popis članova.

## Ažuriranja

Jednom dnevno dodatak provjerava GitHub za novu verziju i pita prije instalacije. Kad je uključeno „Nudi i probne verzije“, nudi i testne verzije i to kaže u svom pitanju. Probne verzije su manje testirane i mogu imati više pogrešaka od stabilnih verzija. Provjere nema ako je instaliran iz Add-on Storea: Store ga ažurira.

## Prijava problema

Pritisni NVDA+alt+r na elementu na kojem se problem pojavljuje. Izvješće se sprema u `%APPDATA%\nvda\discordAppAccess-reports`. Anonimno je: imena osoba, poslužitelja i kanala, poruke i brojevi zamjenjuju se neutralnim oznakama (m1, m2, 0) prije spremanja datoteke. Pošalji ga s opisom na [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Pitanja, ideje i povratne informacije dobrodošli su u [raspravama](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licenca

GNU General Public License version 2. Autor: Naxedim.

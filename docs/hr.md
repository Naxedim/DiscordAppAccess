# Discord App Access

Omogućuje korištenje obje Discordove desktop aplikacije s NVDA čitačem: nove aplikacije (Phoenix) i starije. Radi na svim jezicima Discorda. Potreban je NVDA 2025.1 ili noviji.

## Tipke

Ove tipke rade samo u Discordu. Mogu se promijeniti u NVDA-inim Input gestures, u kategoriji Discord.

- NVDA+F5: ponovno pročitaj cijeli prozor (nova aplikacija).
- NVDA+F7: popis naslova, poveznica, gumba i drugih elemenata (nova aplikacija).
- Escape: zatvori dijalog u kojem se nalaziš; u polju za poruku, povratak u način pregledavanja.
- Ctrl+End: u popisu poruka, nakon pomicanja prema gore, povratak na najnovije poruke.
- Applications ili Shift+F10: izbornik elementa na kojem se nalaziš; na pogrešno napisanoj riječi, ispravci.
- NVDA+alt+f: popis pravopisnih pogrešaka u polju za poruku.
- NVDA+alt+p: u glasovnom kanalu, izgovori ping.
- Ctrl+Shift+M i Ctrl+Shift+D: Discordove tipke za mikrofon i zvuk; NVDA kaže što se promijenilo.
- Ctrl+6: otvori 6. poslužitelj, na tipkovnicama na kojima ta tipka daje "-" (francuski AZERTY).
- NVDA+alt+m: povratak na zadnju opciju izbornika (starija aplikacija).
- NVDA+alt+r: spremi izvješće o trenutnom elementu.
- NVDA+alt+n: uključi ili isključi način pregledavanja u Discordu.

## Postavke

U NVDA postavkama kategorija Discord App Access ima dvije opcije:

- Koristi način pregledavanja u Discordu (prema zadanim postavkama uključeno). Kada je isključeno, dodatak ne stvara stranicu: koristite Discordov vlastiti pristup tipkovnicom (Tab, strelice, F6), a sve Discordove tipke stižu do njega, na primjer Q, R ili E na poruci. NVDA+alt+n radi isto.
- Provjeri ažuriranja na GitHubu jednom dnevno (ne prikazuje se kada dodatak dolazi iz trgovine Add-on Store).

## Nova aplikacija

- Discordov vlastiti pristup tipkovnicom radi: F6 se kreće između njegovih područja, Tab između elemenata. Dodatak povrh toga dodaje način pregledavanja, kao kod starije aplikacije.
- U Discordovim prozorima (prikvačene poruke, pristigla pošta) poruka pod NVDA kursorom označava se mišem, pa se mogu dosegnuti gumbi koji se pojavljuju samo pod mišem, poput „Idi“. Discord mora biti u prvom planu.
- Način pregledavanja radi kao na web stranici: strelice, tipke za brzu navigaciju (H za poruke, D za regije, B za gumbe, K za poveznice, E za polja za uređivanje, I za stavke popisa), Enter za aktiviranje.
- Stranica sama prati Discord: nove poruke, promjene kanala.
- Starije poruke učitavaju se kad stigneš na vrh kanala; dugi popisi (prijatelji, članovi) učitavaju se kad stigneš do njihova kraja.
- Enter na poslužitelju ili izravnoj poruci otvara ga; na kategoriji kanala, sažima je ili proširuje.
- Pogrešno napisane riječi sviraju NVDA-ov zvuk pogreške dok tipkaš.
- Mikrofon i zvuk su prekidači: pritisni X da stigneš do njih.
- Zarez i Shift+zarez skaču na kraj ili početak popisa ili poruke.
- Ako se Discord zamrzne, NVDA to kaže umjesto da se zamrzne s njim.

## Starija aplikacija

- Kontekstni izbornici čitaju se u cijelosti; na klizaču glasnoće korisnika, lijevo i desno mijenjaju glasnoću, gore i dolje kreću se kroz izbornik.
- Popis poslužitelja sam prelazi u način fokusa.

## Ažuriranja

Jednom dnevno dodatak provjerava GitHub za novu verziju i pita prije instalacije. Provjere nema ako je instaliran iz Add-on Storea.

## Prijava problema

Pritisni NVDA+alt+r na elementu na kojem se problem pojavljuje. Izvješće se sprema u `%APPDATA%\nvda\discordAppAccess-reports`; imena i tekstovi u njemu su maskirani, pa ne sadrži ništa osobno. Pošalji ga s opisom na [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Pitanja, ideje i povratne informacije dobrodošli su u [raspravama](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licenca

GNU General Public License version 2. Autor: Naxedim.

# Discord App Access

Discord App Access je dodatak za NVDA koji olakšava korištenje obiju Discordovih desktop aplikacija s čitačem zaslona:

- **nova aplikacija**, napisana u Rustu (Discord je naziva Phoenix; može se odabrati u Postavke > Phoenix);
- **starija aplikacija**, izgrađena na Chromiumu.

Radi na svim jezicima Discorda: oslanja se na strukturu aplikacija, nikad na njihove tekstove. Njegove poruke i ovaj vodič dostupni su na 30 jezika Discorda.

## Instalacija

1. Preuzmite datoteku `.nvda-addon` s [najnovijeg izdanja](https://github.com/Naxedim/DiscordAppAccess/releases/latest) ili instalirajte dodatak iz NVDA Add-on Storea.
2. Otvorite datoteku i potvrdite: NVDA instalira dodatak i traži ponovno pokretanje.
3. Ako ste koristili raniji dodatak naziva "Discord Phoenix Access" ili "discordAccess", uklonite ga: Discord App Access radi sve što su oni radili.

Dodatak zahtijeva NVDA 2025.1 ili noviji.

## Nova aplikacija (Phoenix)

Nova aplikacija ne daje NVDA-u web stranicu: bez ovog dodatka uopće nema načina pregledavanja. Dodatak ga gradi prema uzoru na Discord u web pregledniku, s istim naslovima, regijama, popisima i ulogama.

### Čitanje prozora

- Način pregledavanja radi kao na web stranici: strelice čitaju prozor, tipke za brzu navigaciju rade (H za svaku poruku, D za regije, B za gumbe, K za poveznice, E za polja za uređivanje, F za polja obrasca, I za stavke popisa), NVDA+F7 prikazuje popis elemenata, Enter aktivira, Shift sa strelicama označava tekst.
- NVDA+F5 ponovno čita cijeli prozor.
- Stranica prati Discord: kad promijenite kanal i kad stignu nove poruke, bez ikakve radnje s vaše strane.
- Svaka poruka je stavka popisa; njezino zaglavlje (autor i vrijeme) je naslov razine 3. Poruka koja slijedi poruku iste osobe počinje svojim vremenom.
- Pristigla pošta, postavke, Soundboard i dijeljenje zaslona su dijalozi, s naslovima web stranice.
- Enter na poslužitelju ili izravnoj poruci otvara ga; Enter na kategoriji kanala sažima je ili proširuje.
- Esc zatvara dijalog u kojem se nalazite, čak i kad je Discord ostavio fokus drugdje. U polju za poruku Esc vraća u način pregledavanja.

### Poruke

- Kad dođete do prvih poruka kanala, učitavaju se starije.
- Nakon pomicanja prema gore, gumb "Idi na najnovije poruke" slijedi posljednju učitanu poruku, a Ctrl+End na popisu poruka radi isto: Discord se vraća na najnovije poruke, a kursor odlazi na posljednju. Drugdje Ctrl+End ostaje tipka NVDA-a.
- Popisi prijatelja, izravnih poruka i članova učitavaju ostatak stavki kad dođete do njihova kraja.

### Pisanje i pravopis

Nova aplikacija ne govori NVDA-u koje su riječi pogrešno napisane. Dodatak koristi Windowsov pravopis (onaj koji koriste Edge i Word), na jeziku NVDA-a ili na jeziku Windowsa ako NVDA-ov jezik nema rječnik.

- U polju za poruku NVDA reproducira svoj zvuk pravopisne pogreške kad upišete pogrešno napisanu riječ i čita pogreške kao u pregledniku.
- NVDA+alt+f prikazuje popis pravopisnih pogrešaka u polju.
- Tipka Applications na pogrešno napisanoj riječi otvara izbornik: ispravci, Zanemari, Dodaj u rječnik i Discordov vlastiti izbornik.

### Izbornici i prekidači

- Tipka Applications i Shift+F10 otvaraju izbornik elementa na kojem se nalazite (nova aplikacija otvara izbornik elementa ispod miša).
- U izbornicima se strelice više ne zaglavljuju na potvrdnim okvirima; lijeva strelica u podizborniku vraća na opciju koja ga je otvorila.
- Mikrofon i zvuk su prekidači (tipka X). Ctrl+Shift+M i Ctrl+Shift+D, Discordove vlastite tipke, govore što se promijenilo.
- Gumbi kamere, dijeljenja zaslona i aktivnosti govore što rade.

### Glas

- U glasovnom kanalu NVDA+alt+p govori prosječno kašnjenje, posljednje kašnjenje i gubitak paketa. Dodatak otvara prozor s pojedinostima o glasu, čita ga i zatvara.

### Poslužitelji

- Ctrl+6 otvara 6. stavku popisa poslužitelja na tipkovnicama na kojima ta tipka daje "-" (francuski AZERTY): nova aplikacija to ne radi sama.

## Starija aplikacija

- Kontekstni izbornici (tipka Applications na osobi, kanalu ili poruci) čitaju se u cijelosti, uključujući dijelove koje Discord izostavlja iz naziva opcije; opcija koja otvara podizbornik to kaže.
- Na klizaču glasnoće korisnika lijeva i desna strelica mijenjaju glasnoću, strelice gore i dolje prelaze na ostale opcije izbornika.
- Kad Discord makne fokus sa stranice dok je izbornik još otvoren, fokus se vraća na posljednju opciju. NVDA+alt+m to radi ručno.
- Popis poslužitelja sam prelazi u način fokusa: jedan poslužitelj po retku.
- Gumbi kamere, dijeljenja zaslona i aktivnosti govore što rade.

## Tipke

Sve ove tipke rade samo u Discordu. Mogu se promijeniti u NVDA-ovim Ulaznim gestama, kategorija Discord.

| Tipka | Radnja |
| --- | --- |
| NVDA+F5 | Nova aplikacija: ponovno čitanje cijelog prozora |
| NVDA+F7 | Nova aplikacija: popis elemenata (naslovi, poveznice, gumbi...) |
| Esc | Nova aplikacija: zatvaranje dijaloga u kojem se nalazite; u polju za poruku, povratak u način pregledavanja |
| Ctrl+End | Nova aplikacija, na popisu poruka nakon pomicanja prema gore: povratak na najnovije poruke |
| Applications, Shift+F10 | Nova aplikacija: izbornik elementa na kojem se nalazite; na pogrešno napisanoj riječi, ispravci |
| NVDA+alt+f | Popis pravopisnih pogrešaka u polju za poruku |
| NVDA+alt+p | Nova aplikacija, u glasovnom kanalu: izgovara ping veze |
| Ctrl+Shift+M, Ctrl+Shift+D | Nova aplikacija: Discordove vlastite tipke za mikrofon i zvuk; NVDA govori što se promijenilo |
| Ctrl+6 | Nova aplikacija, tipkovnice na kojima ova tipka daje "-": otvara 6. stavku popisa poslužitelja |
| NVDA+alt+m | Starija aplikacija: povratak na posljednju opciju izbornika |
| NVDA+alt+r | Zapisuje izvještaj o trenutnom elementu, u obje aplikacije |

## Ažuriranja

Jednom dnevno dodatak traži noviju verziju na GitHubu i pita prije instalacije: Instaliraj sada, Sutra (također Esc) ili Podsjeti me za 7 dana. Ova je provjera isključena kad je dodatak instaliran iz NVDA Add-on Storea, koji sam upravlja ažuriranjima. Tipka za ručnu provjeru može se dodijeliti u NVDA-ovim Ulaznim gestama, kategorija Discord.

## Što dodatak radi umjesto vas

Nova aplikacija ne daje NVDA-u način da obavi neke stvari. Samo u tim slučajevima dodatak djeluje kao korisnik, unutar Discordova prozora:

- **Kotačić miša**: za učitavanje starijih poruka, za vraćanje novijih, za učitavanje ostatka popisa i za prikaz stavke popisa prije otvaranja njezina izbornika. Kotačić je poruka poslana Discordovu prozoru: pokazivač miša se ne pomiče.
- **Desni klik**: tipka Applications i Shift+F10 otvaraju izbornik elementa na kojem se nalazite desnim klikom na njegovu mjestu.
- **Tipke**: zamjena pogrešno napisane riječi upisuje ispravak, putem poruka poslanih Discordovu prozoru, a ne stvarnim pritiscima tipki. Enter se šalje za otvaranje poslužitelja, izravne poruke, gumba s izbornikom ili prozora; Esc se šalje nakon vraćanja fokusa u dijalog, kako bi ga Discord zatvorio.

Gdje god nova aplikacija nudi način djelovanja putem UI Automation, dodatak ga koristi i ne šalje ništa. U starijoj aplikaciji dodatak samo prosljeđuje vaše tipke Discordu.

## Privatnost i mreža

Jedina veza je dnevna provjera ažuriranja na GitHub izdanjima ovog dodatka (nijedna kad je instaliran iz Add-on Storea). Ništa se ne prikuplja niti šalje bilo kamo.

## Prijava problema

1. Dođite do elementa na kojem se problem događa i pritisnite NVDA+alt+r: dodatak zapisuje izvještaj i govori "Izvještaj Discorda spremljen".
2. Izvještaji se nalaze u mapi `%APPDATA%\nvda\discordAppAccess-reports`. Mogu sadržavati imena osoba, poslužitelja i kanala: pročitajte ih prije dijeljenja.
3. Otvorite prijavu na [GitHubu](https://github.com/Naxedim/DiscordAppAccess/issues) s izvještajem i opisom što ste radili.

## Drugi dodaci

Discord App Access radi zajedno s dodatkom Discord Message Hotkeys: NVDA učitava samo jedan modul za Discord, pa ovaj dodatak stavlja svoj na prvo mjesto i nadograđuje se na drugi, čije tipke i dalje rade. Nijedna druga aplikacija ni drugi dodatak nisu zahvaćeni.

## Licenca

GNU General Public License verzija 2. Autor: Naxedim.

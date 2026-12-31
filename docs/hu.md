# Discord App Access

A Discord mindkét asztali alkalmazását használhatóvá teszi NVDA-val: az újat (Phoenix) és a régebbit. A Discord minden nyelvén működik. NVDA 2025.1 vagy újabb szükséges hozzá.

## A Discord használatának két módja

Az új alkalmazásban az NVDA+alt+n billentyűvel bármikor válthat a kettő között; az NVDA bemondja, melyik van bekapcsolva. A választás az NVDA újraindítása után is megmarad.

- A kiegészítő módja (alapértelmezés szerint be van kapcsolva): böngészőmód, mint egy weboldalon, az alább leírt összes fejlesztéssel.
- A Discord saját módja: a kiegészítő nem hoz létre oldalt. A Discord saját billentyűivel mozog (Tab, nyílbillentyűk, F6), és a Discord összes billentyűje eljut hozzá, például a Q, R vagy E egy üzenetnél.

Ugyanez a választás az NVDA beállításaiban, a Discord App Access kategóriában is megvan: „Böngészőmód használata az új Discord alkalmazásban”. A régebbi alkalmazás eleve weboldal: mindig megtartja a böngészőmódot, és ott az NVDA+szóköz elég ahhoz, hogy a Discord saját billentyűit használja.

## Billentyűk

Ezek a billentyűk csak a Discordban működnek. Az NVDA+alt kezdetűek módosíthatók: a Discordban nyissa meg az NVDA menüt, majd Beállítások, Beviteli parancsok, Discord kategória.

- NVDA+F5: az egész ablak újraolvasása (új alkalmazás).
- NVDA+F7: a címsorok, hivatkozások, gombok és más elemek listája (új alkalmazás).
- Escape: bezárja a párbeszédablakot, amelyben vagy; az üzenetmezőben vissza a böngészőmódba.
- Ctrl+End: az üzenetlistában ugrás az utolsó üzenetre.
- Applications vagy Shift+F10: az éppen kijelölt elem menüje; hibásan írt szónál a javítások.
- NVDA+alt+f: az üzenetmező helyesírási hibáinak listája.
- NVDA+alt+p: hangcsatornában a ping bemondása; kétszer megnyomva az átlag és a csomagvesztés is (új alkalmazás).
- NVDA+alt+i: az utolsó, majd a korábbi üzenetek felolvasása; az NVDA+alt+o visszafelé halad az utolsóhoz. A helyén marad, akár egy mondat közepén is (új alkalmazás).
- NVDA+alt+a: az új üzenetek automatikus felolvasásának be- vagy kikapcsolása (új alkalmazás).
- NVDA+alt+e: annak bemondása, hogy ki ír (új alkalmazás).
- NVDA+alt+v: horgonyt tesz arra a csatornára vagy szerverre, ahol van, vagy eltávolítja; NVDA+alt+d: a horgonyok listája; NVDA+alt+q és NVDA+alt+w: előző és következő horgony (új alkalmazás, kísérleti, alapértelmezés szerint kikapcsolva).
- Ctrl+Shift+M és Ctrl+Shift+D: a Discord billentyűi a mikrofonhoz és a hanghoz; az NVDA bemondja, mi változott.
- Ctrl+6: megnyitja a 6. szervert azokon a billentyűzeteken, ahol ez a billentyű "-" jelet ad (francia AZERTY).
- NVDA+alt+m: vissza az utolsó menüponthoz (régebbi alkalmazás).
- NVDA+alt+r: névtelen jelentés mentése az aktuális elemről.
- NVDA+alt+n: váltás a kiegészítő módja és a Discord saját módja között, böngészőmód be- vagy kikapcsolva (új alkalmazás).

## Beállítások

Az NVDA beállításaiban a Discord App Access kategóriának tizenkét beállítása és két gombja van:

- Böngészőmód használata az új Discord alkalmazásban (alapértelmezés szerint be van kapcsolva). Kikapcsolt állapotban a kiegészítő nem hoz létre oldalt: a Discord saját billentyűzetes elérését használja (Tab, nyílbillentyűk, F6), és a Discord összes billentyűje eljut hozzá, például a Q, R vagy E egy üzenetnél. Az NVDA+alt+n ugyanezt teszi. A régebbi alkalmazás nem változik.
- Fókusz egy csatorna megnyitásakor (alapértelmezés szerint „Az üzenetmezőben”): mindkét alkalmazásban. Olyan csatornán, ahol nem lehet írni, az első lehetőség az utolsó üzenetet olvassa fel.
- A megnyitott csatorna új üzeneteinek automatikus felolvasása (alapértelmezés szerint kikapcsolva): az NVDA bemondja minden érkező üzenet szerzőjét és szövegét, miközben az üzenetmezőben marad. Egy nagyon aktív csatornán gyakran beszél. Az NVDA+alt+a ugyanezt teszi.
- Új üzenetek bejelentése így (alapértelmezés szerint „Szerző és szöveg”): a szerző és a szöveg, csak a szerző, vagy csak egy rövid hang.
- Az egyszerre felolvasott új üzenetek legnagyobb száma (alapértelmezés szerint 5, 1 és 20 között): ha ennél több érkezik egyszerre, az NVDA bemondja, hány, majd csak az utolsókat olvassa fel.
- Az új üzenetek hossza (alapértelmezés szerint „Teljes üzenet”): az NVDA a hosszú üzeneteket 100, 200, 500 vagy 1000 karakter után abbahagyja, és bemondja, hogy az üzenet le lett vágva. Az NVDA+alt+i mindig a teljes üzenetet olvassa fel.
- Az üzenet ideje (alapértelmezés szerint „Az üzenetek újraolvasásakor”): soha nem hangzik el, az NVDA+alt+i és az NVDA+alt+o használatakor hangzik el, vagy mindig elhangzik, az üzenet érkezésekor is.
- Annak jelzése, hogy ki ír a megnyitott beszélgetésben (alapértelmezés szerint bekapcsolva), ahogy a régebbi alkalmazásban.
- A helyesírás-ellenőrző nyelve (alapértelmezés szerint „Automatikus”, vagyis az NVDA nyelve): azon nyelvek egyike, amelyekhez a Windows rendelkezik szótárral.
- Horgonyok használata csatornákon és szervereken (kísérleti, alapértelmezés szerint kikapcsolva): csak az új alkalmazásban. A horgony megjelöl egy csatornát vagy szervert, hogy gyorsan újra megtalálja. A listában (NVDA+alt+d) az Enter megnyitja a horgonyt, akár egy másik szerveren is, a Delete pedig eltávolítja. A lista fanézet: minden szerver, alatta a csatornáival. Az NVDA+alt+q és az NVDA+alt+w csak a fókuszt mozgatja a megnyitott szerver horgonyai között. Hangcsatornához soha nem csatlakozik: a fókusz rákerül, és Ön nyomja meg az Entert. A horgonyok csak az Ön számítógépén vannak mentve.
- Frissítések automatikus keresése a GitHubon (nem jelenik meg, ha a kiegészítő a Kiegészítőboltból származik).
- Előzetes verziók felkínálása is (alapértelmezés szerint ki van kapcsolva; nem jelenik meg, ha a kiegészítő a Kiegészítőboltból származik). Az előzetes verziók tesztverziók, amelyeket a GitHubon tesznek közzé a hivatalos verzió előtt. Kevésbé teszteltek, és több hibát tartalmazhatnak, mint a stabil verziók.
- Stabil verzió keresése és Előzetes verzió keresése: két gomb, amely azonnal keres a GitHubon (nem jelenik meg, ha a kiegészítő a Kiegészítőboltból származik).

## Új alkalmazás

- A Discord saját billentyűzetes elérése működik: az F6 a területei között, a Tab az elemek között mozog. A bővítmény ezek fölé hozzáadja a böngészőmódot, mint a régebbi alkalmazásnál.
- A Discord ablakaiban (kitűzött üzenetek, beérkezett üzenetek) az NVDA-kurzor alatti üzenet fölé kerül az egér, így elérhetők azok a gombok, amelyek csak az egér alatt jelennek meg, például az „Ugrás”. A Discordnak előtérben kell lennie.
- A böngészőmód úgy működik, mint egy weboldalon: nyílbillentyűk, gyorsnavigációs billentyűk (H az üzenetekhez, D a régiókhoz, B a gombokhoz, K a hivatkozásokhoz, E a szerkesztőmezőkhöz, I a listaelemekhez), Enter az aktiváláshoz.
- Az oldal magától követi a Discordot: új üzenetek, csatornaváltások.
- Csatornaváltáskor a fókusz az üzenetmezőbe kerül; ahol nem lehet írni, ott a kurzor az utolsó üzenetre kerül.
- A régebbi üzenetek betöltődnek, amikor a csatorna tetejére érsz; a hosszú listák (barátok, tagok) a végükre érve töltődnek be.
- Az Enter egy szerveren vagy közvetlen üzeneten megnyitja azt; egy csatornakategórián összecsukja vagy kinyitja.
- A hibásan írt szavaknál gépelés közben megszólal az NVDA hibahangja.
- A mikrofon és a hang kapcsoló: az X megnyomásával érhetők el.
- A vessző és a Shift+vessző a lista vagy az üzenet végére, illetve elejére ugrik.
- Ha a Discord lefagy, az NVDA ezt közli, ahelyett hogy vele együtt lefagyna.

## Régebbi alkalmazás

- A helyi menük teljes egészében felolvasásra kerülnek; a felhasználói hangerő csúszkán a balra és jobbra nyíl a hangerőt módosítja, a fel és le nyíl a menüben lépked.
- A szerverlista magától fókusz módba vált.
- Csatornaváltáskor a fókusz az üzenetmezőbe kerül, nem a taglistára, és a böngészőmód bekapcsolva marad: az íráshoz nyomja meg az Entert.

## Frissítések

Az NVDA minden indításakor, majd 3 óránként a bővítmény megnézi a GitHubon, van-e új verzió, és telepítés előtt rákérdez: most, holnap, 3 nap múlva vagy 7 nap múlva. A kérdés bezárása egy nappal elhalasztja azt. Ha az „Előzetes verziók felkínálása is” be van jelölve, tesztverziókat is felajánl, és ezt a kérdésében meg is mondja. Az előzetes verziók kevésbé teszteltek, és több hibát tartalmazhatnak, mint a stabil verziók. Ha az Add-on Store-ból telepítették, nincs ellenőrzés: a Store frissíti.

## Hiba jelentése

Nyomd meg az NVDA+alt+r billentyűt azon az elemen, ahol a hiba történik. A jelentés ide kerül: `%APPDATA%\nvda\discordAppAccess-reports`. Névtelen: a személyek, szerverek és csatornák nevét, az üzeneteket és a számokat a fájl mentése előtt semleges kódok (m1, m2, 0) váltják fel. Küldd el leírással a [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) oldalra.

Kérdéseket, ötleteket és visszajelzéseket szívesen fogadunk a [beszélgetésekben](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licenc

GNU General Public License version 2. Szerző: Naxedim.

## Kiadási megjegyzések

A legújabb verzió van elöl.

### 1.5.1

#### Újdonságok

- Új alkalmazás: kiválaszthatja, hogyan legyenek bejelentve az új üzenetek (szerző és szöveg, csak a szerző, vagy egy hang), hányat olvasson fel egyszerre, és milyen hosszúak lehetnek.
- Új alkalmazás: kiválaszthatja, mikor hangozzon el az üzenetek ideje.
- Új alkalmazás: kiválaszthatja a helyesírás-ellenőrző nyelvét.
- Mindkét alkalmazás: kiválaszthatja, hová kerüljön a fókusz egy csatorna megnyitásakor (üzenetmező, utolsó üzenet, vagy ahová a Discord teszi).
- Új alkalmazás, kísérleti: horgonyok a csatornákon és szervereken, hogy gyorsan újra megtalálja őket. A beállításokban kapcsolhatók be.

#### Javítások

- Új alkalmazás: a hibásan írt szó gyorsabban cserélődik le, miután kiválasztotta a javítást.

### 1.5.0

#### Újdonságok

- Új alkalmazás: az NVDA fel tudja olvasni a megnyitott csatorna új üzeneteit, amint megérkeznek. Alapértelmezés szerint kikapcsolva; az NVDA+alt+a be- vagy kikapcsolja.
- Új alkalmazás: az NVDA+alt+i és az NVDA+alt+o újra felolvassa az utolsó üzeneteket az üzenetmező elhagyása nélkül.
- Új alkalmazás: az NVDA bemondja, hogy ki ír, ahogy a régebbi alkalmazásban; az NVDA+alt+e kérésre mondja be.
- Régebbi alkalmazás: az NVDA+alt+n és az NVDA+alt+p bemondja, hogy az új alkalmazáshoz valók.

#### Javítások

- Új alkalmazás: az NVDA+alt+n után a böngészőmód azonnal működik.
- Új alkalmazás: csatornaváltáskor a fókusz az üzenetmezőbe kerül, de nem veszi el öntől, ha már mással foglalkozik.
- Új alkalmazás: ha a Discord lefagy, az NVDA már nem várakozik vele együtt, hanem közli, hogy a Discord nem válaszol.
- Új alkalmazás: az imént elküldött szöveg már nem hangzik el újra.
- Új alkalmazás: a K, B és F a kurzort magára az elemre viszi, már nem közvetlenül elé.
- Új alkalmazás: az NVDA+F7 szint szerint rendezi a címsorokat, és a kiválasztott elemen hajtja végre a műveletet, még ha az oldal meg is változott.
- Új alkalmazás: a folyamatos felolvasás olvasás közben már nem görgeti az üzeneteket.
- Új alkalmazás: a legfrissebb üzenetekhez való visszatérés leáll, amint mást csinál.
- Új alkalmazás: kétszer megnyomva az NVDA+alt+p csak a hangkapcsolat részleteit olvassa fel.
- Új alkalmazás: az NVDA+alt+r mindig ír jelentést, akkor is, ha az oldal nem olvasható.
- Mindkét alkalmazás: a frissítések keresése most már valóban 3 óránként történik, hálózat hiányában pedig 5 perc múlva újra.
- Mindkét alkalmazás: frissítés felkínálásakor a fókusz a Holnap gombon van, így az abban a pillanatban lenyomott Enter nem telepíti; a kérdés újra elhangzik, amikor visszatér az ablakába.
- Mindkét alkalmazás: a már telepített frissítést a program az NVDA újraindítása előtt nem kínálja fel újra.

### 1.4.2

#### Újdonságok

- Új alkalmazás: gyorsabb olvasás; egy új üzenet vagy reakció csak az ablak érintett részét frissíti.
- Új alkalmazás: a keresőmezők (szerverkeresés, Ctrl+K, emoji) szerkesztőmezők; az E billentyű rájuk ugrik.
- Új alkalmazás: az NVDA+alt+p azonnal bemondja a pinget; kétszer megnyomva az átlagot és a csomagvesztést is.
- Új alkalmazás: a D billentyű a Discord minden régióját eléri, a megnyitott csatorna pedig aktuális oldalként hangzik el.
- Új alkalmazás: a további lehetőségeket megnyitó menüpont almenüként hangzik el.
- Régebbi alkalmazás: csatornaváltáskor a fókusz a taglista helyett az üzenetmezőbe kerül.
- Régebbi alkalmazás: csatornaváltáskor a böngészőmód bekapcsolva marad az üzenetmezőben; az íráshoz nyomja meg az Entert.
- Régebbi alkalmazás: az NVDA+alt+n és a böngészőmód beállítása már nem vonatkozik rá; mindig megtartja a böngészőmódot.
- Mindkét alkalmazás: ahol nem lehet írni, ott a kurzor az utolsó üzenetre kerül, és az NVDA felolvassa.
- Mindkét alkalmazás: két gomb a beállításokban stabil frissítés vagy előzetes verzió kereséséhez.
- Mindkét alkalmazás: a frissítések keresése az NVDA minden indításakor és 3 óránként történik; a kérdés 1, 3 vagy 7 nappal elhalasztható, a bezárása pedig egy nappal halasztja el.
- Mindkét alkalmazás: a jelentések semmit sem őriznek meg a szövegekből, még a szavak hosszát sem.
- Ez az útmutató tartalmazza a kiadási megjegyzéseket.

#### Javítások

- Új alkalmazás: csatornaváltáskor a fókusz megbízhatóbban kerül az üzenetmezőbe.
- Új alkalmazás: az üzenetlistában a Ctrl+End mindig az utolsó üzenetre ugrik, és sokkal gyorsabban.
- Új alkalmazás: az üzenetek egyetlen szava sem vész el és nem csonkul többé.
- Új alkalmazás: a beérkezett üzenetek az idejükkel együtt hangzanak el, és a név már nem hangzik el kétszer.
- Új alkalmazás: ha a kurzor alatti elem eltűnik, a kurzor a helye közelében marad.
- Új alkalmazás: az Applications billentyű a megfelelő elem menüjét nyitja meg akkor is, ha az a képernyőn kívül van, majd visszatér ugyanarra a helyre.
- Új alkalmazás: a tevékenységek, a szervercímkék és a hivatkozáskártyák teljes egészében elhangzanak.

### 1.4.0

#### Újdonságok

- Mindkét alkalmazás: az NVDA+alt+n vált a kiegészítő böngészőmódja és a Discord saját billentyűzetes elérése között.
- Mindkét alkalmazás: Discord App Access kategória az NVDA beállításaiban.
- Mindkét alkalmazás: ez az útmutató a Discord 30 nyelvén.
- Mindkét alkalmazás: a jelentések névtelenek.
- Új alkalmazás: szerver- vagy csatornaváltáskor a fókusz az üzenetmezőbe kerül.
- Új alkalmazás: felfelé görgetés után az üzenetlista utáni gomb visszavisz a friss üzenetekhez; a Ctrl+End ugyanezt teszi.
- Új alkalmazás: a vessző és a Shift+vessző a lista vagy az üzenet végére, illetve elejére ugrik.
- Új alkalmazás: a Ctrl+6 megnyitja a 6. szervert azokon a billentyűzeteken, ahol ez a billentyű "-" jelet ad.
- Új alkalmazás: az Enter összecsukja vagy kinyitja a csatornakategóriát, és megnyitja a menüvel rendelkező gombokat.
- Új alkalmazás: az Escape bezárja a beérkezett üzeneteket, a beállításokat és a többi párbeszédablakot; az üzenetmezőben visszatér böngészőmódba.
- Új alkalmazás: elérhetők azok a gombok, amelyek csak az egér alatt jelennek meg, például az „Ugrás”.
- Új alkalmazás: az NVDA+alt+p bemondja a pinget hangcsatornában.
- Új alkalmazás: ha a Discord lefagy, az NVDA ezt közli, ahelyett hogy vele együtt lefagyna.

#### Javítások

- Új alkalmazás: az üzenetmezőbe gépelés már nem akadozik.
- Új alkalmazás: a többsoros üzenetek teljes egészében, soronként hangzanak el.
- Új alkalmazás: az ugyanattól a személytől származó, egymást követő üzenet bemondja az idejét.
- Új alkalmazás: a szerkesztett üzenet szövege már nem címsorként hangzik el.
- Új alkalmazás: a régebbi üzenetek és a hosszú listák (barátok, tagok) olvasás közben teljesen betöltődnek.
- Új alkalmazás: a szerverlista tetején lévő olvasatlan közvetlen üzenetek soronként egyesével jelennek meg, és mindegyik megnyitható.
- Új alkalmazás: az Enter többé nem küldhet el véletlenül egy piszkozatot.
- Új alkalmazás: üzenetküldés után az üzenet utolsó szava már nem olvad össze a következő első szavával.
- Új alkalmazás: a hívás időtartama már nem szakítja meg a beszédet.
- Új alkalmazás: a beállításokban a kiválasztott választógomb bejelöltként hangzik el, az értékek pedig csak egyszer.

### 1.3.1

#### Újdonságok

- Mindkét alkalmazás: az NVDA+alt+f felsorolja az üzenetmező helyesírási hibáit.
- Új alkalmazás: gépelés közben hang szól a hibásan írt szavaknál, az Applications billentyű pedig javításokat kínál.
- Új alkalmazás: a régebbi üzenetek betöltődnek, amikor a csatorna tetejére ér.

#### Javítások

- Új alkalmazás: az üzenetmezőben az Applications billentyű a kurzornál lévő szó menüjét nyitja meg.
- Új alkalmazás: az üzenetmező szövege csak egyszer hangzik el.

### 1.3.0

#### Újdonságok

- Az új Discord alkalmazás (Phoenix) támogatása: böngészőmód, mint egy weboldalon, gyorsnavigációs billentyűkkel, címsorokkal és régiókkal, a Discordot magától követő oldalon.
- Új alkalmazás: az Enter egy szerveren vagy közvetlen üzeneten megnyitja azt.
- Új alkalmazás: a mikrofon és a hang kapcsoló; a Ctrl+Shift+M és a Ctrl+Shift+D bemondja, mi változott.
- Új alkalmazás: az Applications billentyű megnyitja annak az elemnek a menüjét, amelyen éppen áll.

### 1.2.1

#### Javítások

- A frissítésre vonatkozó kérdés már nem fagyasztja le az NVDA-t, és a gombjai előtt hangzik el.

### 1.2.0

#### Javítások

- A kiegészítő együtt működik a Discord Message Hotkeys kiegészítővel.

### 1.1.0

#### Újdonságok

- A kiegészítő naponta egyszer frissítéseket keres; azonnal telepítheti, vagy kérheti, hogy holnap vagy 7 nap múlva kérdezze meg újra.

### 1.0.0

Az első nyilvános verzió, a régebbi alkalmazáshoz.

#### Újdonságok

- A helyi menük teljes egészében felolvasásra kerülnek; a felhasználói hangerő csúszkán a fel és le nyíl a menüben lépked.
- A szerverlista magától fókusz módba vált.
- A kamera, a képernyőmegosztás és a tevékenységek gombjai elmondják, mit csinálnak.
- A kiegészítő a Discord 30 nyelvén beszél, és a GitHubon keres frissítéseket.

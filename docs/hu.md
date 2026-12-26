# Discord App Access

A Discord mindkét asztali alkalmazását használhatóvá teszi NVDA-val: az újat (Phoenix) és a régebbit. A Discord minden nyelvén működik. NVDA 2025.1 vagy újabb szükséges hozzá.

## A Discord használatának két módja

A Discordban az NVDA+alt+n billentyűvel bármikor válthat a kettő között; az NVDA bemondja, melyik van bekapcsolva. A választás az NVDA újraindítása után is megmarad.

- A kiegészítő módja (alapértelmezés szerint be van kapcsolva): böngészési mód, mint egy weboldalon, az alább leírt összes fejlesztéssel.
- A Discord saját módja: a kiegészítő nem hoz létre oldalt. A Discord saját billentyűivel mozog (Tab, nyílbillentyűk, F6), és a Discord összes billentyűje eljut hozzá, például a Q, R vagy E egy üzenetnél.

Ugyanez a választás az NVDA beállításaiban, a Discord App Access kategóriában is megvan: „Böngésző mód használata a Discordban”.

## Billentyűk

Ezek a billentyűk csak a Discordban működnek. Az NVDA Input gestures párbeszédablakában, a Discord kategóriában módosíthatók.

- NVDA+F5: az egész ablak újraolvasása (új alkalmazás).
- NVDA+F7: a címsorok, hivatkozások, gombok és más elemek listája (új alkalmazás).
- Escape: bezárja a párbeszédablakot, amelyben vagy; az üzenetmezőben vissza a böngészési módba.
- Ctrl+End: az üzenetlistában ugrás az utolsó üzenetre.
- Applications vagy Shift+F10: az éppen kijelölt elem menüje; hibásan írt szónál a javítások.
- NVDA+alt+f: az üzenetmező helyesírási hibáinak listája.
- NVDA+alt+p: hangcsatornában a ping bemondása; kétszer megnyomva az átlag és a csomagvesztés is.
- Ctrl+Shift+M és Ctrl+Shift+D: a Discord billentyűi a mikrofonhoz és a hanghoz; az NVDA bemondja, mi változott.
- Ctrl+6: megnyitja a 6. szervert azokon a billentyűzeteken, ahol ez a billentyű "-" jelet ad (francia AZERTY).
- NVDA+alt+m: vissza az utolsó menüponthoz (régebbi alkalmazás).
- NVDA+alt+r: névtelen jelentés mentése az aktuális elemről.
- NVDA+alt+n: váltás a kiegészítő módja és a Discord saját módja között (böngészési mód be- vagy kikapcsolva).

## Beállítások

Az NVDA beállításaiban a Discord App Access kategóriának három beállítása van:

- Böngésző mód használata a Discordban (alapértelmezés szerint be van kapcsolva). Kikapcsolt állapotban a kiegészítő nem hoz létre oldalt: a Discord saját billentyűzetes elérését használja (Tab, nyílbillentyűk, F6), és a Discord összes billentyűje eljut hozzá, például a Q, R vagy E egy üzenetnél. Az NVDA+alt+n ugyanezt teszi.
- Frissítések keresése a GitHubon naponta egyszer (nem jelenik meg, ha a kiegészítő a Kiegészítőboltból származik).
- Előzetes verziók felajánlása is (alapértelmezés szerint ki van kapcsolva; nem jelenik meg, ha a kiegészítő a Kiegészítőboltból származik). Az előzetes verziók tesztverziók, amelyeket a GitHubon tesznek közzé a hivatalos verzió előtt. Kevésbé teszteltek, és több hibát tartalmazhatnak, mint a stabil verziók.

## Új alkalmazás

- A Discord saját billentyűzetes elérése működik: az F6 a területei között, a Tab az elemek között mozog. A bővítmény ezek fölé hozzáadja a böngészési módot, mint a régebbi alkalmazásnál.
- A Discord ablakaiban (kitűzött üzenetek, beérkezett üzenetek) az NVDA-kurzor alatti üzenet fölé kerül az egér, így elérhetők azok a gombok, amelyek csak az egér alatt jelennek meg, például az „Ugrás”. A Discordnak előtérben kell lennie.
- A böngészési mód úgy működik, mint egy weboldalon: nyílbillentyűk, gyorsnavigációs billentyűk (H az üzenetekhez, D a régiókhoz, B a gombokhoz, K a hivatkozásokhoz, E a szerkesztőmezőkhöz, I a listaelemekhez), Enter az aktiváláshoz.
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
- Csatornaváltáskor a fókusz az üzenetmezőbe kerül, nem a taglistára.

## Frissítések

Naponta egyszer a bővítmény megnézi a GitHubon, van-e új verzió, és telepítés előtt rákérdez. Ha az „Előzetes verziók felajánlása is” be van jelölve, tesztverziókat is felajánl, és ezt a kérdésében meg is mondja. Az előzetes verziók kevésbé teszteltek, és több hibát tartalmazhatnak, mint a stabil verziók. Ha az Add-on Store-ból telepítették, nincs ellenőrzés: a Store frissíti.

## Hiba jelentése

Nyomd meg az NVDA+alt+r billentyűt azon az elemen, ahol a hiba történik. A jelentés ide kerül: `%APPDATA%\nvda\discordAppAccess-reports`. Névtelen: a személyek, szerverek és csatornák nevét, az üzeneteket és a számokat a fájl mentése előtt semleges kódok (m1, m2, 0) váltják fel. Küldd el leírással a [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) oldalra.

Kérdéseket, ötleteket és visszajelzéseket szívesen fogadunk a [beszélgetésekben](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licenc

GNU General Public License version 2. Szerző: Naxedim.

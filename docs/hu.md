# Discord App Access

A Discord mindkét asztali alkalmazását használhatóvá teszi NVDA-val: az újat (Phoenix) és a régebbit. A Discord minden nyelvén működik. NVDA 2025.1 vagy újabb szükséges hozzá.

## Billentyűk

Ezek a billentyűk csak a Discordban működnek. Az NVDA Input gestures párbeszédablakában, a Discord kategóriában módosíthatók.

- NVDA+F5: az egész ablak újraolvasása (új alkalmazás).
- NVDA+F7: a címsorok, hivatkozások, gombok és más elemek listája (új alkalmazás).
- Escape: bezárja a párbeszédablakot, amelyben vagy; az üzenetmezőben vissza a böngészési módba.
- Ctrl+End: az üzenetlistában, felfelé görgetés után, vissza a legfrissebb üzenetekhez.
- Applications vagy Shift+F10: az éppen kijelölt elem menüje; hibásan írt szónál a javítások.
- NVDA+alt+f: az üzenetmező helyesírási hibáinak listája.
- NVDA+alt+p: hangcsatornában a ping bemondása.
- Ctrl+Shift+M és Ctrl+Shift+D: a Discord billentyűi a mikrofonhoz és a hanghoz; az NVDA bemondja, mi változott.
- Ctrl+6: megnyitja a 6. szervert azokon a billentyűzeteken, ahol ez a billentyű "-" jelet ad (francia AZERTY).
- NVDA+alt+m: vissza az utolsó menüponthoz (régebbi alkalmazás).
- NVDA+alt+r: jelentés mentése az aktuális elemről.
- NVDA+alt+n: a böngészési mód be- vagy kikapcsolása a Discordban.

## Beállítások

Az NVDA beállításaiban a Discord App Access kategóriának két beállítása van:

- Böngésző mód használata a Discordban (alapértelmezés szerint be van kapcsolva). Kikapcsolt állapotban a kiegészítő nem hoz létre oldalt: a Discord saját billentyűzetes elérését használja (Tab, nyílbillentyűk, F6), és a Discord összes billentyűje eljut hozzá, például a Q, R vagy E egy üzenetnél. Az NVDA+alt+n ugyanezt teszi.
- Frissítések keresése a GitHubon naponta egyszer (nem jelenik meg, ha a kiegészítő a Kiegészítőboltból származik).

## Új alkalmazás

- A Discord saját billentyűzetes elérése működik: az F6 a területei között, a Tab az elemek között mozog. A bővítmény ezek fölé hozzáadja a böngészési módot, mint a régebbi alkalmazásnál.
- A Discord ablakaiban (kitűzött üzenetek, beérkezett üzenetek) az NVDA-kurzor alatti üzenet fölé kerül az egér, így elérhetők azok a gombok, amelyek csak az egér alatt jelennek meg, például az „Ugrás”. A Discordnak előtérben kell lennie.
- A böngészési mód úgy működik, mint egy weboldalon: nyílbillentyűk, gyorsnavigációs billentyűk (H az üzenetekhez, D a régiókhoz, B a gombokhoz, K a hivatkozásokhoz, E a szerkesztőmezőkhöz, I a listaelemekhez), Enter az aktiváláshoz.
- Az oldal magától követi a Discordot: új üzenetek, csatornaváltások.
- A régebbi üzenetek betöltődnek, amikor a csatorna tetejére érsz; a hosszú listák (barátok, tagok) a végükre érve töltődnek be.
- Az Enter egy szerveren vagy közvetlen üzeneten megnyitja azt; egy csatornakategórián összecsukja vagy kinyitja.
- A hibásan írt szavaknál gépelés közben megszólal az NVDA hibahangja.
- A mikrofon és a hang kapcsoló: az X megnyomásával érhetők el.
- A vessző és a Shift+vessző a lista vagy az üzenet végére, illetve elejére ugrik.
- Ha a Discord lefagy, az NVDA ezt közli, ahelyett hogy vele együtt lefagyna.

## Régebbi alkalmazás

- A helyi menük teljes egészében felolvasásra kerülnek; a felhasználói hangerő csúszkán a balra és jobbra nyíl a hangerőt módosítja, a fel és le nyíl a menüben lépked.
- A szerverlista magától fókusz módba vált.

## Frissítések

Naponta egyszer a bővítmény megnézi a GitHubon, van-e új verzió, és telepítés előtt rákérdez. Ha az Add-on Store-ból telepítették, nincs ellenőrzés.

## Hiba jelentése

Nyomd meg az NVDA+alt+r billentyűt azon az elemen, ahol a hiba történik. A jelentés ide kerül: `%APPDATA%\nvda\discordAppAccess-reports`; a benne lévő nevek és szövegek el vannak takarva, így semmi személyes nincs benne. Küldd el leírással a [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) oldalra.

Kérdéseket, ötleteket és visszajelzéseket szívesen fogadunk a [beszélgetésekben](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licenc

GNU General Public License version 2. Szerző: Naxedim.

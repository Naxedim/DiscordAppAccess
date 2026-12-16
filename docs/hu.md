# Discord App Access

A Discord App Access egy NVDA-bővítmény, amely képernyőolvasóval megkönnyíti a Discord mindkét asztali alkalmazásának használatát:

- az **új alkalmazás**, amely Rustban íródott (a Discord Phoenixnek hívja; a Beállítások > Phoenix menüpontban választható);
- a **régebbi alkalmazás**, amely Chromiumra épül.

A Discord minden nyelvén működik: az alkalmazások szerkezetére támaszkodik, soha nem a szövegeikre. Saját üzenetei és ez az útmutató a Discord 30 nyelvén elérhető.

## Telepítés

1. Töltse le a `.nvda-addon` fájlt a [legfrissebb kiadásból](https://github.com/Naxedim/DiscordAppAccess/releases/latest), vagy telepítse a bővítményt az NVDA Kiegészítők áruházából.
2. Nyissa meg a fájlt, és erősítse meg: az NVDA telepíti a bővítményt, és újraindítást kér.
3. Ha a korábbi, „Discord Phoenix Access” vagy „discordAccess” nevű bővítményt használta, távolítsa el: a Discord App Access mindent megtesz, amit azok tettek.

A bővítményhez NVDA 2025.1 vagy újabb szükséges.

## Új alkalmazás (Phoenix)

Az új alkalmazás nem ad az NVDA-nak weboldalt: e bővítmény nélkül egyáltalán nincs tallózó mód. A bővítmény felépít egyet, a böngészőben futó Discord mintájára, ugyanazokkal a címsorokkal, régiókkal, listákkal és szerepekkel.

### Az ablak olvasása

- A tallózó mód úgy működik, mint egy weboldalon: a nyílbillentyűk olvassák az ablakot, a gyorsnavigációs billentyűk működnek (H minden üzenethez, D a régiókhoz, B a gombokhoz, K a hivatkozásokhoz, E a szerkesztőmezőkhöz, F az űrlapmezőkhöz, I a listaelemekhez), az NVDA+F7 felsorolja az elemeket, az Enter aktivál, a Shift a nyílbillentyűkkel szöveget jelöl ki.
- Az NVDA+F5 újra felolvassa az egész ablakot.
- Az oldal követi a Discordot: csatornaváltáskor és új üzenetek érkezésekor, anélkül hogy bármit tennie kellene.
- Minden üzenet egy listaelem; a fejléce (a szerző és az idő) 3. szintű címsor. Az ugyanattól a személytől érkező előző üzenetet követő üzenet az idejével kezdődik.
- A postaláda, a beállítások, a Soundboard és a képernyőmegosztás párbeszédablakok, a weboldal címsoraival.
- Az Enter egy kiszolgálón vagy közvetlen üzeneten megnyitja azt; az Enter egy csatornakategórián összecsukja vagy kibontja.
- Az Escape bezárja a párbeszédablakot, amelyben van, még akkor is, ha a Discord a fókuszt máshol hagyta. Az üzenetmezőben az Escape visszavisz a tallózó módba.

### Üzenetek

- Amikor egy csatorna első üzeneteihez ér, a régebbiek betöltődnek.
- Miután felgörgetett, a „Ugrás a legutóbbi üzenetekre” gomb követi az utolsó betöltött üzenetet, és a Ctrl+End az üzenetlistában ugyanezt teszi: a Discord visszamegy a legutóbbi üzenetekhez, és a kurzor az utolsóra kerül. Máshol a Ctrl+End az NVDA billentyűje marad.
- A barátok, a közvetlen üzenetek és a tagok listái betöltik elemeik többi részét, amikor a végükre ér.

### Írás és helyesírás

Az új alkalmazás nem közli az NVDA-val, mely szavak vannak elírva. A bővítmény a Windows helyesírás-ellenőrzőjét használja (azt, amelyet az Edge és a Word is), az NVDA nyelvén, vagy a Windows nyelvén, ha az NVDA nyelvéhez nincs szótár.

- Az üzenetmezőben az NVDA lejátssza a helyesírási hiba hangját, amikor elírt szót gépel, és a hibákat úgy olvassa fel, mint egy böngészőben.
- Az NVDA+alt+f felsorolja a mező helyesírási hibáit.
- Az Alkalmazás billentyű egy elírt szón menüt nyit: a javításokat, a Kihagyás, a Hozzáadás a szótárhoz és a Discord saját menüjét.

### Menük és kapcsolók

- Az Alkalmazás billentyű és a Shift+F10 megnyitja annak az elemnek a menüjét, amelyen áll (az új alkalmazás az egér alatti elem menüjét nyitja meg).
- A menükben a nyílbillentyűk már nem akadnak el a jelölőnégyzeteken; a bal nyíl egy almenüben visszatér az almenüt megnyitó lehetőségre.
- A mikrofon és a hang kapcsolók (X billentyű). A Ctrl+Shift+M és a Ctrl+Shift+D, a Discord saját billentyűi, megmondják, mi változott.
- A kamera, a képernyőmegosztás és a tevékenység gombjai megmondják, mit csinálnak.

### Hang

- Hangcsatornában az NVDA+alt+p közli az átlagos késleltetést, az utolsó késleltetést és a csomagvesztést. A bővítmény megnyitja a hang részleteit tartalmazó ablakot, felolvassa, és bezárja.

### Kiszolgálók

- A Ctrl+6 megnyitja a kiszolgálólista 6. elemét azokon a billentyűzeteken, ahol ez a billentyű „-” karaktert ad (francia AZERTY): az új alkalmazás ezt maga nem teszi meg.

## Régebbi alkalmazás

- A helyi menüket (az Alkalmazás billentyű egy személyen, csatornán vagy üzeneten) teljes egészében felolvassa, azokat a részeket is, amelyeket a Discord kihagy a lehetőség nevéből; az almenüt megnyitó lehetőség ezt jelzi.
- A felhasználó hangerő-csúszkáján a bal és jobb nyíl a hangerőt változtatja, a fel és le nyíl a menü többi lehetőségére lép.
- Amikor a Discord elveszi a fókuszt az oldalról, miközben egy menü még nyitva van, a fókusz visszatér az utolsó lehetőségre. Az NVDA+alt+m ezt kézzel végzi el.
- A kiszolgálólista magától fókusz módba vált: soronként egy kiszolgáló.
- A kamera, a képernyőmegosztás és a tevékenység gombjai megmondják, mit csinálnak.

## Billentyűk

Mindezek a billentyűk csak a Discordban működnek. Az NVDA Bemeneti mozdulatok párbeszédablakában, a Discord kategóriában módosíthatók.

| Billentyű | Művelet |
| --- | --- |
| NVDA+F5 | Új alkalmazás: az egész ablak újraolvasása |
| NVDA+F7 | Új alkalmazás: elemek listája (címsorok, hivatkozások, gombok...) |
| Escape | Új alkalmazás: a párbeszédablak bezárása, amelyben van; az üzenetmezőben vissza a tallózó módba |
| Ctrl+End | Új alkalmazás, az üzenetlistában felgörgetés után: vissza a legutóbbi üzenetekhez |
| Alkalmazás billentyű, Shift+F10 | Új alkalmazás: annak az elemnek a menüje, amelyen áll; elírt szón a javítások |
| NVDA+alt+f | A hibásan írt szavak listázása az üzenetmezőben |
| NVDA+alt+p | Új alkalmazás, hangcsatornában: a kapcsolat pingjének közlése |
| Ctrl+Shift+M, Ctrl+Shift+D | Új alkalmazás: a Discord saját billentyűi a mikrofonhoz és a hanghoz; az NVDA megmondja, mi változott |
| Ctrl+6 | Új alkalmazás, azokon a billentyűzeteken, ahol ez a billentyű „-” karaktert ad: a kiszolgálólista 6. elemének megnyitása |
| NVDA+alt+m | Régebbi alkalmazás: vissza az utolsó menülehetőségre |
| NVDA+alt+r | Jelentés írása az aktuális elemről, mindkét alkalmazásban |

## Frissítések

Naponta egyszer a bővítmény újabb verziót keres a GitHubon, és telepítés előtt rákérdez: Telepítés most, Holnap (az Escape is) vagy Emlékeztessen 7 nap múlva. Ez az ellenőrzés ki van kapcsolva, ha a bővítményt az NVDA Kiegészítők áruházából telepítették, mert az maga kezeli a frissítéseket. A kézi ellenőrzéshez az NVDA Bemeneti mozdulatok párbeszédablakában, a Discord kategóriában rendelhető billentyű.

## Mit tesz a bővítmény az Ön nevében

Az új alkalmazás bizonyos dolgokra nem ad lehetőséget az NVDA-nak. Csak ezekben az esetekben jár el a bővítmény úgy, mint egy felhasználó, a Discord ablakán belül:

- **Egérgörgő**: régebbi üzenetek betöltéséhez, a legfrissebbek visszahozásához, egy lista többi részének betöltéséhez, és egy listaelem láthatóvá tételéhez a menüje megnyílása előtt. A görgő a Discord ablakának küldött üzenet: az egérmutató nem mozdul.
- **Jobb kattintás**: az Alkalmazás billentyű és a Shift+F10 jobb kattintással nyitja meg annak az elemnek a menüjét, amelyen áll, az elem helyén.
- **Billentyűk**: egy elírt szó cseréjekor a bővítmény beírja a javítást, a Discord ablakának küldött üzenetekkel, nem valódi billentyűleütésekkel. Az Enter egy kiszolgáló, egy közvetlen üzenet, egy menüs gomb vagy egy ablak megnyitásához megy el; az Escape azután, hogy a fókusz visszakerült egy párbeszédablakba, hogy a Discord bezárja azt.

Ahol az új alkalmazás UI Automation útvonalat kínál a cselekvéshez, a bővítmény azt használja, és nem küld semmit. A régebbi alkalmazásban a bővítmény csak továbbítja a saját billentyűit a Discordnak.

## Adatvédelem és hálózat

Az egyetlen kapcsolat a napi frissítésellenőrzés e bővítmény GitHub-kiadásai felé (egy sem, ha a Kiegészítők áruházából telepítették). Semmit nem gyűjt, és semmit nem küld sehová.

## Hiba bejelentése

1. Lépjen arra az elemre, ahol a hiba előfordul, és nyomja meg az NVDA+alt+r billentyűt: a bővítmény jelentést ír, és bemondja: „Discord-jelentés mentve”.
2. A jelentések a `%APPDATA%\nvda\discordAppAccess-reports` mappában vannak. Tartalmazhatnak személyek, kiszolgálók és csatornák neveit: megosztás előtt olvassa el őket.
3. Nyisson hibajegyet a [GitHubon](https://github.com/Naxedim/DiscordAppAccess/issues) a jelentéssel és azzal, amit tett.

## Más bővítmények

A Discord App Access együtt működik a Discord Message Hotkeys bővítménnyel: az NVDA csak egy modult tölt be a Discordhoz, ezért ez a bővítmény a sajátját teszi az első helyre, és a másikra épít, amelynek billentyűi tovább működnek. Más alkalmazást és más bővítményt ez nem érint.

## Licenc

GNU General Public License 2. verzió. Szerző: Naxedim.

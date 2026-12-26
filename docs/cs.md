# Discord App Access

Umožňuje používat obě desktopové aplikace Discordu s NVDA: novou aplikaci (Phoenix) i starší. Funguje ve všech jazycích Discordu. Vyžaduje NVDA 2025.1 nebo novější.

## Dva způsoby používání Discordu

Stisknutím NVDA+alt+n v Discordu mezi nimi můžete kdykoli přepnout; NVDA řekne, který je zapnutý. Volba se po restartu NVDA zachová.

- Způsob doplňku (ve výchozím stavu zapnuto): režim prohlížení jako na webové stránce se všemi vylepšeními popsanými níže.
- Vlastní způsob Discordu: doplněk nevytváří žádnou stránku. Pohybujete se vlastními klávesami Discordu (Tab, šipky, F6) a všechny klávesy Discordu k němu dorazí, například Q, R nebo E na zprávě.

Stejná volba je v nastavení NVDA, kategorie Discord App Access: „Používat režim prohlížení v Discordu“.

## Klávesy

Tyto klávesy fungují pouze v Discordu. Lze je změnit v NVDA v dialogu Vstupní gesta, kategorie Discord.

- NVDA+F5: znovu přečte celé okno (nová aplikace).
- NVDA+F7: seznam nadpisů, odkazů, tlačítek a dalších prvků (nová aplikace).
- Escape: zavře dialog, ve kterém jste; v poli zprávy se vrátí do režimu prohlížení.
- Ctrl+End: v seznamu zpráv přejde na poslední zprávu.
- Applications nebo Shift+F10: nabídka prvku, na kterém jste; na slově s chybou nabídne opravy.
- NVDA+alt+f: vypíše pravopisné chyby v poli zprávy.
- NVDA+alt+p: v hlasovém kanálu oznámí ping; při dvojím stisku také průměr a ztrátu paketů.
- Ctrl+Shift+M a Ctrl+Shift+D: klávesy Discordu pro mikrofon a zvuk; NVDA řekne, co se změnilo.
- Ctrl+6: otevře 6. server na klávesnicích, kde tato klávesa dává „-“ (francouzská AZERTY).
- NVDA+alt+m: zpět na poslední položku nabídky (starší aplikace).
- NVDA+alt+r: uloží anonymní hlášení o aktuálním prvku.
- NVDA+alt+n: přepíná mezi způsobem doplňku a vlastním způsobem Discordu (režim prohlížení zapnutý nebo vypnutý).

## Nastavení

V nastavení NVDA má kategorie Discord App Access tři volby:

- Používat režim prohlížení v Discordu (ve výchozím stavu zapnuto). Když je vypnuto, doplněk nevytváří žádnou stránku: používáte vlastní přístup Discordu z klávesnice (Tab, šipky, F6) a všechny klávesy Discordu k němu dorazí, například Q, R nebo E na zprávě. NVDA+alt+n dělá totéž.
- Jednou denně zkontrolovat aktualizace na GitHubu (nezobrazuje se, když doplněk pochází z Obchodu s doplňky).
- Nabízet také předběžné verze (ve výchozím stavu vypnuto; nezobrazuje se, když doplněk pochází z Obchodu s doplňky). Předběžné verze jsou testovací verze zveřejněné na GitHubu před oficiální verzí. Jsou méně otestované a mohou mít více chyb než stabilní verze.

## Nová aplikace

- Vlastní klávesový přístup Discordu funguje: F6 přepíná mezi jeho oblastmi, Tab mezi prvky. Doplněk přidává navíc režim prohlížení, stejně jako u starší aplikace.
- V oknech Discordu (připnuté zprávy, doručená pošta) se zpráva pod kurzorem NVDA označí myší, takže lze dosáhnout tlačítek, která se zobrazují jen pod myší, například „Přejít“. Discord musí být v popředí.
- Režim prohlížení funguje jako na webové stránce: šipky, klávesy rychlé navigace (H pro zprávy, D pro oblasti, B pro tlačítka, K pro odkazy, E pro editační pole, I pro položky seznamu), Enter pro aktivaci.
- Stránka sleduje Discord sama: nové zprávy, změny kanálů.
- Při změně kanálu přejde fokus do pole pro zprávu; tam, kde nemůžete psát, přejde kurzor na poslední zprávu.
- Starší zprávy se načtou, když dojdete na začátek kanálu; dlouhé seznamy (přátelé, členové) se načtou, když dojdete na jejich konec.
- Enter na serveru nebo přímé zprávě ji otevře; na kategorii kanálů ji sbalí nebo rozbalí.
- Slova s pravopisnou chybou přehrají při psaní chybový zvuk NVDA.
- Mikrofon a zvuk jsou přepínače: dostanete se k nim klávesou X.
- Čárka a Shift+čárka přeskočí na konec nebo začátek seznamu či zprávy.
- Pokud Discord přestane reagovat, NVDA to oznámí, místo aby se zasekl spolu s ním.

## Starší aplikace

- Kontextové nabídky se čtou celé; na posuvníku hlasitosti uživatele šipky vlevo a vpravo mění hlasitost, šipky nahoru a dolů se pohybují v nabídce.
- Seznam serverů se sám přepne do režimu focus.
- Při změně kanálu přejde fokus do pole pro zprávu, ne na seznam členů.

## Aktualizace

Jednou denně doplněk zkontroluje na GitHubu novou verzi a před instalací se zeptá. Je-li zaškrtnuto „Nabízet také předběžné verze“, nabízí i testovací verze a v otázce to uvede. Předběžné verze jsou méně otestované a mohou mít více chyb než stabilní verze. Pokud byl nainstalován z Obchodu s doplňky, kontrola neprobíhá: aktualizuje ho Obchod.

## Hlášení problému

Stiskněte NVDA+alt+r na prvku, kde se problém projevuje. Hlášení se uloží do `%APPDATA%\nvda\discordAppAccess-reports`. Je anonymní: jména osob, serverů a kanálů, zprávy i čísla se před uložením souboru nahradí neutrálními kódy (m1, m2, 0). Pošlete ho s popisem na [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Dotazy, nápady a ohlasy jsou vítány v [diskuzích](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licence

GNU General Public License version 2. Autor: Naxedim.

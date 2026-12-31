# Discord App Access

Umožňuje používat obě desktopové aplikace Discordu s NVDA: novou aplikaci (Phoenix) i starší. Funguje ve všech jazycích Discordu. Vyžaduje NVDA 2025.1 nebo novější.

## Dva způsoby používání Discordu

V nové aplikaci mezi nimi můžete kdykoli přepnout stisknutím NVDA+alt+n; NVDA řekne, který je zapnutý. Volba se po restartu NVDA zachová.

- Způsob doplňku (ve výchozím stavu zapnuto): režim prohlížení jako na webové stránce se všemi vylepšeními popsanými níže.
- Vlastní způsob Discordu: doplněk nevytváří žádnou stránku. Pohybujete se vlastními klávesami Discordu (Tab, šipky, F6) a všechny klávesy Discordu k němu dorazí, například Q, R nebo E na zprávě.

Stejná volba je v nastavení NVDA, kategorie Discord App Access: „Používat režim prohlížení v nové aplikaci Discord“. Starší aplikace už sama je webovou stránkou: režim prohlížení v ní zůstává vždy zapnutý a k použití vlastních kláves Discordu tam stačí NVDA+mezerník.

## Klávesy

Tyto klávesy fungují pouze v Discordu. Ty, které začínají NVDA+alt, lze změnit: přímo v Discordu otevřete nabídku NVDA, Možnosti, Klávesové příkazy, kategorie Discord.

- NVDA+F5: znovu přečte celé okno (nová aplikace).
- NVDA+F7: seznam nadpisů, odkazů, tlačítek a dalších prvků (nová aplikace).
- Escape: zavře dialog, ve kterém jste; v poli zprávy se vrátí do režimu prohlížení.
- Ctrl+End: v seznamu zpráv přejde na poslední zprávu.
- Applications nebo Shift+F10: nabídka prvku, na kterém jste; na slově s chybou nabídne opravy.
- NVDA+alt+f: vypíše pravopisné chyby v poli zprávy.
- NVDA+alt+p: v hlasovém kanálu oznámí ping; při dvojím stisku také průměr a ztrátu paketů (nová aplikace).
- NVDA+alt+i: přečte poslední zprávu a pak předchozí; NVDA+alt+o se vrací směrem k poslední. Zůstanete tam, kde jste, i uprostřed věty (nová aplikace).
- NVDA+alt+a: zapne nebo vypne automatické čtení nových zpráv (nová aplikace).
- NVDA+alt+e: řekne, kdo píše (nová aplikace).
- NVDA+alt+v: přidá záložku na kanál nebo server, na kterém jste, nebo ji odebere; NVDA+alt+d: seznam záložek; NVDA+alt+q a NVDA+alt+w: předchozí a další záložka (nová aplikace, experimentální, ve výchozím stavu vypnuto).
- Ctrl+Shift+M a Ctrl+Shift+D: klávesy Discordu pro mikrofon a zvuk; NVDA řekne, co se změnilo.
- Ctrl+6: otevře 6. server na klávesnicích, kde tato klávesa dává „-“ (francouzská AZERTY).
- NVDA+alt+m: zpět na poslední položku nabídky (starší aplikace).
- NVDA+alt+r: uloží anonymní hlášení o aktuálním prvku.
- NVDA+alt+n: přepíná mezi způsobem doplňku a vlastním způsobem Discordu, režim prohlížení zapnutý nebo vypnutý (nová aplikace).

## Nastavení

V nastavení NVDA má kategorie Discord App Access dvanáct voleb a dvě tlačítka:

- Používat režim prohlížení v nové aplikaci Discord (ve výchozím stavu zapnuto). Když je vypnuto, doplněk nevytváří žádnou stránku: používáte vlastní přístup Discordu z klávesnice (Tab, šipky, F6) a všechny klávesy Discordu k němu dorazí, například Q, R nebo E na zprávě. NVDA+alt+n dělá totéž. Starší aplikace se nemění.
- Fokus při otevření kanálu (ve výchozím nastavení „V poli pro zprávu“): v obou aplikacích. V kanálu, kde nemůžete psát, první volba přečte poslední zprávu.
- Automaticky číst nové zprávy otevřeného kanálu (ve výchozím stavu vypnuto): NVDA řekne autora a text každé příchozí zprávy, zatímco zůstáváte v poli zprávy. Ve velmi aktivním kanálu mluví často. NVDA+alt+a dělá totéž.
- Oznamovat nové zprávy jako (ve výchozím stavu „Autor a text“): autor a text, pouze autor, nebo jen krátký zvuk.
- Maximální počet nových zpráv čtených najednou (ve výchozím stavu 5, od 1 do 20): když jich přijde více najednou, NVDA řekne kolik a pak přečte jen ty poslední.
- Délka nových zpráv (ve výchozím stavu „Celá zpráva“): NVDA ukončí čtení dlouhých zpráv po 100, 200, 500 nebo 1000 znacích a řekne, že zpráva byla zkrácena. NVDA+alt+i vždy přečte celou zprávu.
- Čas zprávy (ve výchozím stavu „Při opětovném čtení zpráv“): neříká se nikdy, říká se s NVDA+alt+i a NVDA+alt+o, nebo se říká vždy, i když zpráva přijde.
- Oznamovat, kdo píše v otevřené konverzaci (ve výchozím stavu zapnuto), jako ve starší aplikaci.
- Jazyk kontroly pravopisu (ve výchozím stavu „Automaticky“, tedy jazyk NVDA): jeden z jazyků, pro které má Windows slovník.
- Používat záložky u kanálů a serverů (experimentální, ve výchozím stavu vypnuto): pouze v nové aplikaci. Záložka označí kanál nebo server, abyste ho rychle znovu našli. V seznamu (NVDA+alt+d) Enter záložku otevře, i na jiném serveru, a Delete ji odebere. Seznam je strom: každý server a pod ním jeho kanály. NVDA+alt+q a NVDA+alt+w jen přesouvají fokus mezi záložkami otevřeného serveru. K hlasovému kanálu se nikdy nepřipojíte automaticky: fokus na něj přejde a vy stisknete Enter. Záložky se ukládají jen ve vašem počítači.
- Automaticky hledat aktualizace na GitHubu (nezobrazuje se, když doplněk pochází z Katalogu doplňků).
- Nabízet také předběžné verze (ve výchozím stavu vypnuto; nezobrazuje se, když doplněk pochází z Katalogu doplňků). Předběžné verze jsou testovací verze zveřejněné na GitHubu před oficiální verzí. Jsou méně otestované a mohou mít více chyb než stabilní verze.
- Vyhledat stabilní verzi a Vyhledat předběžnou verzi: dvě tlačítka, která hned prohledají GitHub (nezobrazují se, když doplněk pochází z Katalogu doplňků).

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
- Při změně kanálu přejde fokus do pole pro zprávu, ne na seznam členů, a režim prohlížení zůstane zapnutý: psát začnete stisknutím Enter.

## Aktualizace

Při každém spuštění NVDA a pak každé 3 hodiny doplněk zkontroluje na GitHubu novou verzi a před instalací se zeptá: nyní, zítra, za 3 dny nebo za 7 dní. Zavření otázky ji odloží o jeden den. Je-li zaškrtnuto „Nabízet také předběžné verze“, nabízí i testovací verze a v otázce to uvede. Předběžné verze jsou méně otestované a mohou mít více chyb než stabilní verze. Pokud byl nainstalován z Katalogu doplňků, kontrola neprobíhá: aktualizuje ho Obchod.

## Hlášení problému

Stiskněte NVDA+alt+r na prvku, kde se problém projevuje. Hlášení se uloží do `%APPDATA%\nvda\discordAppAccess-reports`. Je anonymní: jména osob, serverů a kanálů, zprávy i čísla se před uložením souboru nahradí neutrálními kódy (m1, m2, 0). Pošlete ho s popisem na [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Dotazy, nápady a ohlasy jsou vítány v [diskuzích](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licence

GNU General Public License version 2. Autor: Naxedim.

## Poznámky k verzím

Nejnovější verze je uvedena jako první.

### 1.5.1

#### Novinky

- Nová aplikace: vyberete si, jak se oznamují nové zprávy (autor a text, pouze autor, nebo zvuk), kolik se jich přečte najednou a jak dlouhé mohou být.
- Nová aplikace: vyberete si, kdy se říká čas zpráv.
- Nová aplikace: vyberete si jazyk kontroly pravopisu.
- Obě aplikace: vyberete si, kam přejde fokus při otevření kanálu (pole pro zprávu, poslední zpráva, nebo tam, kam ho umístí Discord).
- Nová aplikace, experimentální: záložky u kanálů a serverů, abyste je rychle znovu našli. Zapněte je v nastavení.

#### Opravy

- Nová aplikace: slovo s chybou se po výběru opravy nahradí rychleji.

### 1.5.0

#### Novinky

- Nová aplikace: NVDA může číst nové zprávy otevřeného kanálu, jakmile přijdou. Ve výchozím stavu vypnuto; NVDA+alt+a to zapne nebo vypne.
- Nová aplikace: NVDA+alt+i a NVDA+alt+o znovu přečtou poslední zprávy bez opuštění pole zprávy.
- Nová aplikace: NVDA řekne, kdo píše, jako ve starší aplikaci; NVDA+alt+e to řekne na vyžádání.
- Starší aplikace: NVDA+alt+n a NVDA+alt+p oznámí, že jsou určeny pro novou aplikaci.

#### Opravy

- Nová aplikace: po NVDA+alt+n funguje režim prohlížení hned.
- Nová aplikace: při změně kanálu přejde fokus do pole pro zprávu, ale nebude vám sebrán, pokud už děláte něco jiného.
- Nová aplikace: když Discord přestane reagovat, NVDA už nečeká s ním a oznámí, že Discord neodpovídá.
- Nová aplikace: právě odeslaný text se už nečte znovu.
- Nová aplikace: K, B a F umístí kurzor přímo na prvek, už ne těsně před něj.
- Nová aplikace: NVDA+F7 řadí nadpisy podle úrovně a provede akci se zvoleným prvkem, i když se stránka změnila.
- Nová aplikace: plynulé čtení už během čtení neposouvá zprávy.
- Nová aplikace: návrat k nejnovějším zprávám se zastaví, jakmile začnete dělat něco jiného.
- Nová aplikace: při dvojím stisku přečte NVDA+alt+p jen podrobnosti o hlasovém spojení.
- Nová aplikace: NVDA+alt+r vždy zapíše hlášení, i když stránku nelze přečíst.
- Obě aplikace: aktualizace se teď opravdu hledají každé 3 hodiny, a když není síť, znovu po 5 minutách.
- Obě aplikace: když je nabídnuta aktualizace, fokus je na tlačítku Zítra, aby ji Enter stisknutý v tu chvíli nenainstaloval; otázka se zopakuje, když se vrátíte do jejího okna.
- Obě aplikace: už nainstalovaná aktualizace se před restartem NVDA znovu nenabízí.

### 1.4.2

#### Novinky

- Nová aplikace: rychlejší čtení; nová zpráva nebo reakce obnoví jen tu část okna, kde se objeví.
- Nová aplikace: vyhledávací pole (hledání na serveru, Ctrl+K, emoji) jsou editační pole; klávesa E na ně přejde.
- Nová aplikace: NVDA+alt+p oznámí ping ihned; při dvojím stisku také průměr a ztrátu paketů.
- Nová aplikace: klávesa D dosáhne na všechny oblasti Discordu a otevřený kanál se ohlašuje jako aktuální stránka.
- Nová aplikace: položka nabídky, která otevírá další položky, se ohlašuje jako podnabídka.
- Starší aplikace: při změně kanálu přejde fokus do pole pro zprávu místo na seznam členů.
- Starší aplikace: při změně kanálu zůstane v poli pro zprávu zapnutý režim prohlížení; psát začnete stisknutím Enter.
- Starší aplikace: NVDA+alt+n a nastavení režimu prohlížení se jí už netýkají; režim prohlížení v ní zůstává vždy zapnutý.
- Obě aplikace: tam, kde nemůžete psát, přejde kurzor na poslední zprávu a NVDA ji přečte.
- Obě aplikace: dvě tlačítka v nastavení pro vyhledání stabilní aktualizace nebo předběžné verze.
- Obě aplikace: aktualizace se hledají při každém spuštění NVDA a každé 3 hodiny; otázku lze odložit o 1, 3 nebo 7 dní a její zavření ji odloží o jeden den.
- Obě aplikace: hlášení nezachovávají z textů nic, ani délku slov.
- Tento průvodce obsahuje poznámky k verzím.

#### Opravy

- Nová aplikace: při změně kanálu přejde fokus do pole pro zprávu spolehlivěji.
- Nová aplikace: Ctrl+End v seznamu zpráv vždy přejde na poslední zprávu, a to mnohem rychleji.
- Nová aplikace: žádné slovo zprávy se už neztratí ani neusekne.
- Nová aplikace: zprávy v doručené poště se čtou s časem a jméno se už nečte dvakrát.
- Nová aplikace: když prvek pod kurzorem zmizí, kurzor zůstane poblíž jeho místa.
- Nová aplikace: klávesa Applications otevře nabídku správného prvku, i když je mimo obrazovku, a pak se vrátí na stejné místo.
- Nová aplikace: aktivity, štítky serverů a karty odkazů se čtou celé.

### 1.4.0

#### Novinky

- Obě aplikace: NVDA+alt+n přepíná mezi režimem prohlížení doplňku a vlastním klávesovým přístupem Discordu.
- Obě aplikace: kategorie Discord App Access v nastavení NVDA.
- Obě aplikace: tento průvodce ve 30 jazycích Discordu.
- Obě aplikace: hlášení jsou anonymní.
- Nová aplikace: při změně serveru nebo kanálu přejde fokus do pole pro zprávu.
- Nová aplikace: po odrolování nahoru vede tlačítko za seznamem zpráv zpět k nedávným zprávám; Ctrl+End dělá totéž.
- Nová aplikace: čárka a Shift+čárka přeskočí na konec nebo začátek seznamu či zprávy.
- Nová aplikace: Ctrl+6 otevře 6. server na klávesnicích, kde tato klávesa dává „-“.
- Nová aplikace: Enter sbalí nebo rozbalí kategorii kanálů a otevře tlačítka, která mají nabídku.
- Nová aplikace: Escape zavře doručenou poštu, nastavení a další dialogy; v poli zprávy se vrátí do režimu prohlížení.
- Nová aplikace: lze dosáhnout tlačítek, která se zobrazují jen pod myší, například „Přejít“.
- Nová aplikace: NVDA+alt+p v hlasovém kanálu oznámí ping.
- Nová aplikace: pokud Discord přestane reagovat, NVDA to oznámí, místo aby se zasekl spolu s ním.

#### Opravy

- Nová aplikace: psaní do pole zprávy se už nezpožďuje.
- Nová aplikace: víceřádkové zprávy se čtou celé, řádek po řádku.
- Nová aplikace: zpráva, která následuje po jiné od stejné osoby, říká svůj čas.
- Nová aplikace: text upravené zprávy se už nečte jako nadpis.
- Nová aplikace: starší zprávy a dlouhé seznamy (přátelé, členové) se při čtení načtou úplně.
- Nová aplikace: nepřečtené přímé zprávy nahoře v seznamu serverů jsou každá na svém řádku a každou lze otevřít.
- Nová aplikace: Enter už nemůže omylem odeslat rozepsanou zprávu.
- Nová aplikace: po odeslání zprávy se její poslední slovo už nespojuje s prvním slovem další zprávy.
- Nová aplikace: délka hovoru už nepřerušuje řeč.
- Nová aplikace: v nastavení se vybraný přepínač ohlašuje jako zaškrtnutý a hodnoty se čtou jen jednou.

### 1.3.1

#### Novinky

- Obě aplikace: NVDA+alt+f vypíše pravopisné chyby v poli zprávy.
- Nová aplikace: slova s pravopisnou chybou při psaní přehrají zvuk a klávesa Applications nabídne opravy.
- Nová aplikace: starší zprávy se načtou, když dojdete na začátek kanálu.

#### Opravy

- Nová aplikace: v poli zprávy otevře klávesa Applications nabídku slova pod kurzorem.
- Nová aplikace: text pole zprávy se čte jen jednou.

### 1.3.0

#### Novinky

- Podpora nové aplikace Discord (Phoenix): režim prohlížení jako na webové stránce, s klávesami rychlé navigace, nadpisy a oblastmi, na stránce, která sleduje Discord sama.
- Nová aplikace: Enter na serveru nebo přímé zprávě ji otevře.
- Nová aplikace: mikrofon a zvuk jsou přepínače; Ctrl+Shift+M a Ctrl+Shift+D řeknou, co se změnilo.
- Nová aplikace: klávesa Applications otevře nabídku prvku, na kterém jste.

### 1.2.1

#### Opravy

- Otázka na aktualizaci už nezasekne NVDA a přečte se před svými tlačítky.

### 1.2.0

#### Opravy

- Doplněk funguje společně s doplňkem Discord Message Hotkeys.

### 1.1.0

#### Novinky

- Doplněk jednou denně kontroluje aktualizace; můžete instalovat hned, nebo se nechat zeptat znovu zítra či za 7 dní.

### 1.0.0

První veřejná verze, pro starší aplikaci.

#### Novinky

- Kontextové nabídky se čtou celé; na posuvníku hlasitosti uživatele se šipkami nahoru a dolů pohybujete v nabídce.
- Seznam serverů se sám přepne do režimu focus.
- Tlačítka kamery, sdílení obrazovky a aktivit říkají, co dělají.
- Doplněk mluví 30 jazyky Discordu a kontroluje aktualizace na GitHubu.

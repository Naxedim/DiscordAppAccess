# Discord App Access

Discord App Access je doplněk NVDA, který usnadňuje práci s oběma desktopovými aplikacemi Discord pomocí odečítače obrazovky:

- **nová aplikace**, napsaná v jazyce Rust (Discord ji nazývá Phoenix; lze ji zvolit v Nastavení > Phoenix);
- **starší aplikace**, postavená na Chromiu (Chromium).

Funguje v každém jazyce Discordu: spoléhá na strukturu aplikací, nikdy na jejich texty. Jeho vlastní hlášení i tato příručka jsou k dispozici ve 30 jazycích Discordu.

## Instalace

1. Stáhněte soubor `.nvda-addon` z [nejnovějšího vydání](https://github.com/Naxedim/DiscordAppAccess/releases/latest) nebo doplněk nainstalujte z obchodu s doplňky NVDA (Add-on Store).
2. Otevřete soubor a potvrďte: NVDA doplněk nainstaluje a požádá o restart.
3. Pokud jste používali dřívější doplněk s názvem "Discord Phoenix Access" nebo "discordAccess", odstraňte jej: Discord App Access dělá vše, co dělaly ony.

Doplněk vyžaduje NVDA 2025.1 nebo novější.

## Nová aplikace (Phoenix)

Nová aplikace NVDA neposkytuje webovou stránku: bez tohoto doplňku není k dispozici vůbec žádný režim prohlížení. Doplněk jej vytvoří podle vzoru Discordu ve webovém prohlížeči, se stejnými nadpisy, oblastmi, seznamy a rolemi.

### Čtení okna

- Režim prohlížení funguje jako na webové stránce: šipky čtou okno, fungují klávesy rychlé navigace (H pro každou zprávu, D pro oblasti, B pro tlačítka, K pro odkazy, E pro editační pole, F pro pole formuláře, I pro položky seznamu), NVDA+F7 zobrazí seznam prvků, Enter aktivuje, Shift se šipkami vybírá text.
- NVDA+F5 přečte celé okno znovu.
- Stránka sleduje Discord: když přepnete kanál a když přijdou nové zprávy, aniž byste cokoli dělali.
- Každá zpráva je položka seznamu; její záhlaví (autor a čas) je nadpis úrovně 3. Zpráva, která následuje po jiné zprávě od stejné osoby, začíná svým časem.
- Doručená pošta, nastavení, Soundboard a sdílení obrazovky jsou dialogy s nadpisy webové stránky.
- Enter na serveru nebo přímé zprávě ji otevře; Enter na kategorii kanálů ji sbalí nebo rozbalí.
- Escape zavře dialog, ve kterém se nacházíte, i když Discord nechal fokus jinde. V poli pro zprávu se Escapem vrátíte do režimu prohlížení.

### Zprávy

- Když se dostanete na první zprávy kanálu, načtou se starší.
- Po posunutí nahoru následuje za poslední načtenou zprávou tlačítko "Přejít na nejnovější zprávy" a totéž dělá Ctrl+End v seznamu zpráv: Discord se vrátí k nejnovějším zprávám a kurzor přejde na poslední. Jinde zůstává Ctrl+End klávesou NVDA.
- Seznamy přátel, přímých zpráv a členů načtou zbývající položky, když dosáhnete jejich konce.

### Psaní a pravopis

Nová aplikace neříká NVDA, která slova jsou napsána chybně. Doplněk používá kontrolu pravopisu Windows (stejnou jako Edge a Word), v jazyce vašeho NVDA, nebo v jazyce Windows, pokud NVDA pro svůj jazyk slovník nemá.

- V poli pro zprávu NVDA přehraje svůj zvuk pravopisné chyby, když napíšete chybně napsané slovo, a chyby čte stejně jako v prohlížeči.
- NVDA+alt+f vypíše pravopisné chyby pole.
- Klávesa Applications na chybně napsaném slově otevře nabídku: opravy, Ignorovat, Přidat do slovníku a vlastní nabídku Discordu.

### Nabídky a přepínače

- Klávesa Applications a Shift+F10 otevřou nabídku prvku, na kterém se nacházíte (nová aplikace otevře nabídku prvku pod myší).
- V nabídkách se šipky již nezasekávají na zaškrtávacích políčkách; šipka doleva v podnabídce vrátí na volbu, která ji otevřela.
- Mikrofon a zvuk jsou přepínače (klávesa X). Ctrl+Shift+M a Ctrl+Shift+D, vlastní klávesy Discordu, oznámí, co se změnilo.
- Tlačítka kamery, sdílení obrazovky a aktivity říkají, co dělají.

### Hlas

- V hlasovém kanálu NVDA+alt+p oznámí průměrnou latenci, poslední latenci a ztrátu paketů. Doplněk otevře okno s podrobnostmi o hlasu, přečte je a zavře.

### Servery

- Ctrl+6 otevře 6. položku seznamu serverů na klávesnicích, kde tato klávesa dává "-" (francouzská AZERTY): nová aplikace to sama neumí.

## Starší aplikace

- Kontextové nabídky (klávesa Applications na osobě, kanálu nebo zprávě) se čtou celé, včetně částí, které Discord vynechává z názvu volby; volba, která otevírá podnabídku, to oznámí.
- Na posuvníku hlasitosti uživatele šipky doleva a doprava mění hlasitost, šipky nahoru a dolů přecházejí na ostatní volby nabídky.
- Když Discord ztratí fokus na stránce, zatímco je nabídka stále otevřená, fokus se vrátí na poslední volbu. NVDA+alt+m to provede ručně.
- Seznam serverů se sám přepne do režimu fokusu: jeden server na řádek.
- Tlačítka kamery, sdílení obrazovky a aktivity říkají, co dělají.

## Klávesy

Všechny tyto klávesy fungují pouze v Discordu. Lze je změnit v dialogu Vstupní gesta NVDA, v kategorii Discord.

| Klávesa | Akce |
| --- | --- |
| NVDA+F5 | Nová aplikace: přečte celé okno znovu |
| NVDA+F7 | Nová aplikace: seznam prvků (nadpisy, odkazy, tlačítka...) |
| Escape | Nová aplikace: zavře dialog, ve kterém se nacházíte; v poli pro zprávu zpět do režimu prohlížení |
| Ctrl+End | Nová aplikace, v seznamu zpráv po posunutí nahoru: zpět k nejnovějším zprávám |
| Applications, Shift+F10 | Nová aplikace: nabídka prvku, na kterém se nacházíte; na chybně napsaném slově opravy |
| NVDA+alt+f | Vypíše pravopisné chyby pole pro zprávu |
| NVDA+alt+p | Nová aplikace, v hlasovém kanálu: oznámí ping připojení |
| Ctrl+Shift+M, Ctrl+Shift+D | Nová aplikace: vlastní klávesy Discordu pro mikrofon a zvuk; NVDA oznámí, co se změnilo |
| Ctrl+6 | Nová aplikace, klávesnice, kde tato klávesa dává "-": otevře 6. položku seznamu serverů |
| NVDA+alt+m | Starší aplikace: zpět na poslední volbu nabídky |
| NVDA+alt+r | Napíše zprávu o aktuálním prvku, v obou aplikacích |

## Aktualizace

Jednou denně doplněk na GitHubu vyhledá novější verzi a před instalací se zeptá: Instalovat nyní, Zítra (také Escape) nebo Připomenout za 7 dní. Tato kontrola je vypnutá, pokud byl doplněk nainstalován z obchodu s doplňky NVDA, který aktualizace řeší sám. Klávesu pro ruční kontrolu lze přiřadit v dialogu Vstupní gesta NVDA, v kategorii Discord.

## Co doplněk dělá vaším jménem

Nová aplikace neposkytuje NVDA způsob, jak některé věci provést. Pouze v těchto případech doplněk jedná jako uživatel, uvnitř okna Discordu:

- **Kolečko myši**: k načtení starších zpráv, k návratu nejnovějších, k načtení zbytku seznamu a k zobrazení položky seznamu před otevřením její nabídky. Kolečko je zpráva poslaná oknu Discordu: ukazatel myši se nehýbe.
- **Pravé tlačítko**: klávesa Applications a Shift+F10 otevřou nabídku prvku, na kterém se nacházíte, kliknutím pravým tlačítkem na jeho místě.
- **Klávesy**: při nahrazení chybně napsaného slova se oprava napíše prostřednictvím zpráv poslaných oknu Discordu, nikoli skutečnými stisky kláves. Enter se posílá k otevření serveru, přímé zprávy, tlačítka s nabídkou nebo okna; Escape se posílá poté, co je fokus vrácen do dialogu, aby jej Discord zavřel.

Všude, kde nová aplikace nabízí způsob jednání přes UI Automation, ho doplněk použije a nic neposílá. Ve starší aplikaci doplněk pouze předává vaše vlastní klávesy Discordu.

## Soukromí a síť

Jediným spojením je každodenní kontrola aktualizací ve vydáních tohoto doplňku na GitHubu (žádná, pokud byl nainstalován z obchodu s doplňky). Nic se neshromažďuje ani nikam neodesílá.

## Nahlášení problému

1. Přejděte na prvek, kde problém nastává, a stiskněte NVDA+alt+r: doplněk napíše zprávu a oznámí "Zpráva Discordu uložena".
2. Zprávy jsou ve složce `%APPDATA%\nvda\discordAppAccess-reports`. Mohou obsahovat jména osob, serverů a kanálů: před sdílením si je přečtěte.
3. Otevřete na [GitHubu](https://github.com/Naxedim/DiscordAppAccess/issues) hlášení (issue) se zprávou a popisem toho, co jste dělali.

## Jiné doplňky

Discord App Access spolupracuje s doplňkem Discord Message Hotkeys: NVDA načítá pro Discord jen jeden modul, proto tento doplněk staví svůj na první místo a navazuje na druhý, jehož klávesy dál fungují. Žádná jiná aplikace ani jiný doplněk není dotčen.

## Licence

GNU General Public License verze 2. Autor: Naxedim.

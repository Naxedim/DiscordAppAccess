# Discord App Access

Umożliwia korzystanie z obu aplikacji Discord na komputer za pomocą NVDA: nowej aplikacji (Phoenix) i starszej. Działa w każdym języku Discorda. Wymaga NVDA 2025.1 lub nowszego.

## Dwa sposoby korzystania z Discorda

W nowej aplikacji naciśnij NVDA+alt+n, aby w dowolnej chwili przełączać się między nimi; NVDA mówi, który jest włączony. Wybór jest zachowywany po ponownym uruchomieniu NVDA.

- Sposób dodatku (domyślnie włączony): tryb przeglądania, jak na stronie internetowej, ze wszystkimi opisanymi niżej ulepszeniami.
- Własny sposób Discorda: dodatek nie tworzy strony. Poruszasz się klawiszami samego Discorda (Tab, strzałki, F6), a wszystkie klawisze Discorda trafiają do niego, na przykład Q, R lub E na wiadomości.

Ten sam wybór jest w ustawieniach NVDA, w kategorii Discord App Access: „Używaj trybu przeglądania w nowej aplikacji Discord”. Starsza aplikacja już jest stroną internetową: zawsze zachowuje tryb przeglądania, a do korzystania w niej z klawiszy samego Discorda wystarczy NVDA+spacja.

## Klawisze

Te klawisze działają tylko w Discordzie. Te, które zaczynają się od NVDA+alt, można zmienić: będąc w Discordzie, otwórz menu NVDA, Opcje, Zdarzenia wejścia, kategoria Discord.

- NVDA+F5: ponownie odczytaj całe okno (nowa aplikacja).
- NVDA+F7: lista nagłówków, odnośników, przycisków i innych elementów (nowa aplikacja).
- Escape: zamknij okno dialogowe, w którym jesteś; w polu wiadomości powrót do trybu przeglądania.
- Ctrl+End: na liście wiadomości przejdź do ostatniej wiadomości.
- Applications lub Shift+F10: menu elementu, na którym jesteś; na błędnie napisanym słowie poprawki.
- NVDA+alt+f: wyświetl listę błędów pisowni w polu wiadomości.
- NVDA+alt+p: na kanale głosowym wypowiedz ping; po dwukrotnym naciśnięciu także średnią i utratę pakietów (nowa aplikacja).
- NVDA+alt+i: przeczytaj ostatnią wiadomość, potem poprzednie; NVDA+alt+o wraca w stronę ostatniej. Zostajesz tam, gdzie jesteś, nawet w połowie zdania (nowa aplikacja).
- NVDA+alt+a: czytaj automatycznie nowe wiadomości lub przestań to robić (nowa aplikacja).
- NVDA+alt+e: powiedz, kto pisze (nowa aplikacja).
- NVDA+alt+v: ustaw kotwicę na kanale lub serwerze, na którym jesteś, albo ją usuń; NVDA+alt+d: lista kotwic; NVDA+alt+q i NVDA+alt+w: poprzednia i następna kotwica (nowa aplikacja, eksperymentalne, domyślnie wyłączone).
- Ctrl+Shift+M i Ctrl+Shift+D: klawisze Discorda dla mikrofonu i dźwięku; NVDA mówi, co się zmieniło.
- Ctrl+6: otwórz 6. serwer na klawiaturach, na których ten klawisz daje „-” (francuski AZERTY).
- NVDA+alt+m: powrót do ostatniej opcji menu (starsza aplikacja).
- NVDA+alt+r: zapisz anonimowy raport o bieżącym elemencie.
- NVDA+alt+n: przełącz między sposobem dodatku a własnym sposobem Discorda, tryb przeglądania włączony lub wyłączony (nowa aplikacja).

## Ustawienia

W ustawieniach NVDA kategoria Discord App Access ma dwanaście opcji i dwa przyciski:

- Używaj trybu przeglądania w nowej aplikacji Discord (domyślnie włączone). Gdy jest wyłączone, dodatek nie tworzy strony: korzystasz z własnego dostępu z klawiatury w Discordzie (Tab, strzałki, F6), a wszystkie klawisze Discorda trafiają do niego, na przykład Q, R lub E na wiadomości. NVDA+alt+n robi to samo. Starsza aplikacja się nie zmienia.
- Fokus po otwarciu kanału (domyślnie „W polu wiadomości”): w obu aplikacjach. Na kanale, na którym nie można pisać, pierwsza opcja odczytuje ostatnią wiadomość.
- Czytaj automatycznie nowe wiadomości z otwartego kanału (domyślnie wyłączone): NVDA podaje autora i treść każdej przychodzącej wiadomości, gdy pozostajesz w polu wiadomości. Na bardzo aktywnym kanale mówi często. NVDA+alt+a robi to samo.
- Zgłaszaj nowe wiadomości jako (domyślnie „Autor i treść”): autor i treść, tylko autor albo tylko krótki dźwięk.
- Maksymalna liczba nowych wiadomości czytanych naraz (domyślnie 5, od 1 do 20): gdy więcej nadejdzie jednocześnie, NVDA mówi, ile ich jest, a potem czyta tylko ostatnie.
- Długość nowych wiadomości (domyślnie „Cała wiadomość”): NVDA przerywa długie wiadomości po 100, 200, 500 lub 1000 znaków i mówi, że wiadomość została ucięta. NVDA+alt+i zawsze czyta całą wiadomość.
- Godzina wiadomości (domyślnie „Przy ponownym czytaniu wiadomości”): nigdy nie jest podawana, jest podawana z NVDA+alt+i i NVDA+alt+o albo jest podawana zawsze, także gdy nadchodzi wiadomość.
- Mów, kto pisze w otwartej rozmowie (domyślnie włączone), jak w starszej aplikacji.
- Język sprawdzania pisowni (domyślnie „Automatycznie”, język NVDA): jeden z języków, dla których system Windows ma słownik.
- Używaj kotwic na kanałach i serwerach (eksperymentalne, domyślnie wyłączone): tylko w nowej aplikacji. Kotwica oznacza kanał lub serwer, aby można go było szybko odnaleźć. Na liście (NVDA+alt+d) Enter otwiera kotwicę, nawet na innym serwerze, a Delete ją usuwa. NVDA+alt+q i NVDA+alt+w przenoszą fokus od kotwicy do kotwicy na wszystkich serwerach: w razie potrzeby serwer jest otwierany, ale kanał nie. Dodatek nigdy nie dołącza do kanału głosowego: fokus przechodzi na niego, a Enter naciskasz samodzielnie. Kotwice są zapisywane tylko na twoim komputerze.
- Automatycznie sprawdzaj aktualizacje na GitHub (nie jest pokazywane, gdy dodatek pochodzi z Add-on Store).
- Oferuj także wersje wstępne (domyślnie wyłączone; nie jest pokazywane, gdy dodatek pochodzi z Add-on Store). Wersje wstępne to wersje testowe publikowane w serwisie GitHub przed oficjalną. Są mniej przetestowane i mogą zawierać więcej błędów niż wersje stabilne.
- Szukaj stabilnej wersji i Szukaj wersji wstępnej: dwa przyciski, które od razu sprawdzają GitHub (nie są pokazywane, gdy dodatek pochodzi z Add-on Store).

## Nowa aplikacja

- Własny dostęp z klawiatury w Discordzie działa: F6 przechodzi między jego obszarami, Tab między elementami. Dodatek dokłada na wierzchu tryb przeglądania, tak jak w starszej aplikacji.
- W oknach Discorda (przypięte wiadomości, skrzynka odbiorcza) wiadomość pod kursorem NVDA jest wskazywana myszą, dzięki czemu można dotrzeć do przycisków pojawiających się tylko pod myszą, takich jak „Przejdź”. Discord musi być na pierwszym planie.
- Tryb przeglądania działa jak na stronie internetowej: strzałki, klawisze szybkiej nawigacji (H dla wiadomości, D dla regionów, B dla przycisków, K dla odnośników, E dla pól edycji, I dla elementów listy), Enter aktywuje.
- Strona sama podąża za Discordem: nowe wiadomości, zmiany kanału.
- Po zmianie kanału fokus przechodzi do pola wiadomości; tam, gdzie nie można pisać, kursor przechodzi do ostatniej wiadomości.
- Starsze wiadomości są wczytywane, gdy dojdziesz do początku kanału; długie listy (znajomi, członkowie) są wczytywane, gdy dojdziesz do ich końca.
- Enter na serwerze lub wiadomości prywatnej otwiera ją; na kategorii kanałów zwija ją lub rozwija.
- Błędnie napisane słowa odtwarzają dźwięk błędu NVDA podczas pisania.
- Mikrofon i dźwięk to przełączniki: naciśnij X, aby do nich przejść.
- Przecinek i Shift+przecinek przechodzą na koniec lub początek listy albo wiadomości.
- Jeśli Discord się zawiesi, NVDA to zgłosi, zamiast zawiesić się razem z nim.

## Starsza aplikacja

- Menu kontekstowe są odczytywane w całości; na suwaku głośności użytkownika strzałki w lewo i w prawo zmieniają głośność, a w górę i w dół przechodzą po menu.
- Lista serwerów sama przełącza się w tryb fokusa.
- Po zmianie kanału fokus przechodzi do pola wiadomości, a nie na listę członków, i tryb przeglądania pozostaje włączony: naciśnij Enter, aby pisać.

## Aktualizacje

Przy każdym uruchomieniu NVDA, a potem co 3 godziny, dodatek sprawdza w serwisie GitHub, czy jest nowa wersja, i pyta przed jej zainstalowaniem: teraz, jutro, za 3 dni lub za 7 dni. Zamknięcie pytania odkłada je o jeden dzień. Gdy zaznaczono „Oferuj także wersje wstępne”, oferuje też wersje testowe i mówi o tym w swoim pytaniu. Wersje wstępne są mniej przetestowane i mogą zawierać więcej błędów niż wersje stabilne. Nie ma sprawdzania, gdy został zainstalowany z Add-on Store: aktualizuje go Sklep.

## Zgłaszanie problemu

Naciśnij NVDA+alt+r na elemencie, na którym występuje problem. Raport jest zapisywany w `%APPDATA%\nvda\discordAppAccess-reports`. Jest anonimowy: nazwy osób, serwerów i kanałów, wiadomości i liczby są przed zapisaniem pliku zastępowane neutralnymi kodami (m1, m2, 0). Wyślij go z opisem na [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Pytania, pomysły i opinie są mile widziane w [dyskusjach](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licencja

GNU General Public License version 2. Autor: Naxedim.

## Informacje o wersjach

Najnowsza wersja jest na początku.

### 1.5.1

#### Nowości

- Nowa aplikacja: wybierasz, jak są zgłaszane nowe wiadomości (autor i treść, tylko autor albo dźwięk), ile jest czytanych naraz i jak długie mogą być.
- Nowa aplikacja: wybierasz, kiedy podawana jest godzina wiadomości.
- Nowa aplikacja: wybierasz język sprawdzania pisowni.
- Obie aplikacje: wybierasz, gdzie trafia fokus po otwarciu kanału (pole wiadomości, ostatnia wiadomość lub tam, gdzie umieszcza go Discord).
- Nowa aplikacja, eksperymentalne: kotwice na kanałach i serwerach, aby szybko je odnaleźć. Włącz je w ustawieniach.

#### Poprawki

- Nowa aplikacja: błędnie napisane słowo jest zastępowane szybciej po wybraniu poprawki.

### 1.5.0

#### Nowości

- Nowa aplikacja: NVDA może czytać nowe wiadomości z otwartego kanału, gdy tylko nadejdą. Domyślnie wyłączone; NVDA+alt+a włącza to lub wyłącza.
- Nowa aplikacja: NVDA+alt+i i NVDA+alt+o ponownie czytają ostatnie wiadomości bez opuszczania pola wiadomości.
- Nowa aplikacja: NVDA mówi, kto pisze, jak w starszej aplikacji; NVDA+alt+e mówi to na żądanie.
- Starsza aplikacja: NVDA+alt+n i NVDA+alt+p mówią, że są przeznaczone dla nowej aplikacji.

#### Poprawki

- Nowa aplikacja: po NVDA+alt+n tryb przeglądania działa od razu.
- Nowa aplikacja: po zmianie kanału fokus przechodzi do pola wiadomości i nie jest ci zabierany, jeśli robisz już coś innego.
- Nowa aplikacja: gdy Discord się zawiesi, NVDA nie czeka już razem z nim i mówi, że Discord nie odpowiada.
- Nowa aplikacja: właśnie wysłany tekst nie jest już czytany ponownie.
- Nowa aplikacja: K, B i F ustawiają kursor na samym elemencie, a nie tuż przed nim.
- Nowa aplikacja: NVDA+F7 porządkuje nagłówki według poziomu i działa na wybranym elemencie, nawet jeśli strona się zmieniła.
- Nowa aplikacja: Czytaj wszystko nie przewija już wiadomości podczas ich czytania.
- Nowa aplikacja: powrót do najnowszych wiadomości zatrzymuje się, gdy tylko zrobisz coś innego.
- Nowa aplikacja: po dwukrotnym naciśnięciu NVDA+alt+p czyta tylko szczegóły połączenia głosowego.
- Nowa aplikacja: NVDA+alt+r zawsze zapisuje raport, nawet gdy nie można odczytać strony.
- Obie aplikacje: aktualizacje są naprawdę sprawdzane co 3 godziny, a przy braku sieci ponownie po 5 minutach.
- Obie aplikacje: gdy proponowana jest aktualizacja, fokus jest na przycisku Jutro, aby Enter wciśnięty w tej chwili jej nie zainstalował; pytanie jest wypowiadane ponownie, gdy wracasz do jego okna.
- Obie aplikacje: zainstalowana już aktualizacja nie jest ponownie proponowana przed ponownym uruchomieniem NVDA.

### 1.4.2

#### Nowości

- Nowa aplikacja: szybsze czytanie; nowa wiadomość lub reakcja odświeża tylko tę część okna, w której się pojawia.
- Nowa aplikacja: pola wyszukiwania (wyszukiwanie na serwerze, Ctrl+K, emoji) to pola edycji; klawisz E przechodzi do nich.
- Nowa aplikacja: NVDA+alt+p od razu wypowiada ping; po dwukrotnym naciśnięciu także średnią i utratę pakietów.
- Nowa aplikacja: klawisz D dociera do każdego regionu Discorda, a otwarty kanał jest zgłaszany jako bieżąca strona.
- Nowa aplikacja: opcja menu, która otwiera inne opcje, jest zgłaszana jako podmenu.
- Starsza aplikacja: po zmianie kanału fokus przechodzi do pola wiadomości zamiast na listę członków.
- Starsza aplikacja: po zmianie kanału tryb przeglądania pozostaje włączony w polu wiadomości; naciśnij Enter, aby pisać.
- Starsza aplikacja: NVDA+alt+n i ustawienie trybu przeglądania już jej nie dotyczą; zawsze zachowuje tryb przeglądania.
- Obie aplikacje: tam, gdzie nie można pisać, kursor przechodzi do ostatniej wiadomości, a NVDA ją czyta.
- Obie aplikacje: dwa przyciski w ustawieniach do szukania stabilnej wersji lub wersji wstępnej.
- Obie aplikacje: aktualizacje są sprawdzane przy każdym uruchomieniu NVDA i co 3 godziny; pytanie można odłożyć o 1, 3 lub 7 dni, a jego zamknięcie odkłada je o jeden dzień.
- Obie aplikacje: raporty nie zachowują niczego z tekstów, nawet długości słów.
- Ten przewodnik zawiera informacje o wersjach.

#### Poprawki

- Nowa aplikacja: po zmianie kanału fokus bardziej niezawodnie przechodzi do pola wiadomości.
- Nowa aplikacja: Ctrl+End na liście wiadomości zawsze przechodzi do ostatniej wiadomości, i to znacznie szybciej.
- Nowa aplikacja: żadne słowo wiadomości nie ginie już ani nie jest ucinane.
- Nowa aplikacja: wiadomości w skrzynce odbiorczej są czytane z godziną, a nazwa nie jest już czytana dwa razy.
- Nowa aplikacja: gdy element pod kursorem znika, kursor pozostaje blisko tego miejsca.
- Nowa aplikacja: klawisz Applications otwiera menu właściwego elementu, nawet gdy jest poza ekranem, a potem wraca w to samo miejsce.
- Nowa aplikacja: aktywności, tagi serwerów i karty odnośników są czytane w całości.

### 1.4.0

#### Nowości

- Obie aplikacje: NVDA+alt+n przełącza między trybem przeglądania dodatku a własnym dostępem z klawiatury w Discordzie.
- Obie aplikacje: kategoria Discord App Access w ustawieniach NVDA.
- Obie aplikacje: ten przewodnik w 30 językach Discorda.
- Obie aplikacje: raporty są anonimowe.
- Nowa aplikacja: po zmianie serwera lub kanału fokus przechodzi do pola wiadomości.
- Nowa aplikacja: po przewinięciu w górę przycisk za listą wiadomości wraca do najnowszych wiadomości; Ctrl+End robi to samo.
- Nowa aplikacja: przecinek i Shift+przecinek przechodzą na koniec lub początek listy albo wiadomości.
- Nowa aplikacja: Ctrl+6 otwiera 6. serwer na klawiaturach, na których ten klawisz daje „-”.
- Nowa aplikacja: Enter zwija lub rozwija kategorię kanałów i otwiera przyciski, które mają menu.
- Nowa aplikacja: Escape zamyka skrzynkę odbiorczą, ustawienia i inne okna dialogowe; w polu wiadomości wraca do trybu przeglądania.
- Nowa aplikacja: można dotrzeć do przycisków pojawiających się tylko pod myszą, takich jak „Przejdź”.
- Nowa aplikacja: NVDA+alt+p wypowiada ping na kanale głosowym.
- Nowa aplikacja: jeśli Discord się zawiesi, NVDA to zgłosi, zamiast zawiesić się razem z nim.

#### Poprawki

- Nowa aplikacja: pisanie w polu wiadomości już się nie opóźnia.
- Nowa aplikacja: wiadomości o kilku wierszach są czytane w całości, wiersz po wierszu.
- Nowa aplikacja: wiadomość następująca po innej od tej samej osoby podaje swoją godzinę.
- Nowa aplikacja: tekst edytowanej wiadomości nie jest już czytany jako nagłówek.
- Nowa aplikacja: starsze wiadomości i długie listy (znajomi, członkowie) wczytują się w całości podczas czytania.
- Nowa aplikacja: nieprzeczytane wiadomości prywatne na górze listy serwerów są po jednej w wierszu i każdą można otworzyć.
- Nowa aplikacja: Enter nie może już przez pomyłkę wysłać wersji roboczej.
- Nowa aplikacja: po wysłaniu wiadomości jej ostatnie słowo nie łączy się już z pierwszym słowem następnej.
- Nowa aplikacja: czas trwania połączenia nie przerywa już mowy.
- Nowa aplikacja: w ustawieniach wybrany przycisk opcji jest zgłaszany jako zaznaczony, a wartości są czytane raz.

### 1.3.1

#### Nowości

- Obie aplikacje: NVDA+alt+f wyświetla listę błędów pisowni w polu wiadomości.
- Nowa aplikacja: błędnie napisane słowa odtwarzają dźwięk podczas pisania, a klawisz Applications proponuje poprawki.
- Nowa aplikacja: starsze wiadomości są wczytywane, gdy dojdziesz do początku kanału.

#### Poprawki

- Nowa aplikacja: w polu wiadomości klawisz Applications otwiera menu słowa przy kursorze.
- Nowa aplikacja: tekst pola wiadomości jest czytany tylko raz.

### 1.3.0

#### Nowości

- Obsługa nowej aplikacji Discord (Phoenix): tryb przeglądania jak na stronie internetowej, z klawiszami szybkiej nawigacji, nagłówkami i regionami, na stronie, która sama podąża za Discordem.
- Nowa aplikacja: Enter na serwerze lub wiadomości prywatnej otwiera ją.
- Nowa aplikacja: mikrofon i dźwięk to przełączniki; Ctrl+Shift+M i Ctrl+Shift+D mówią, co się zmieniło.
- Nowa aplikacja: klawisz Applications otwiera menu elementu, na którym jesteś.

### 1.2.1

#### Poprawki

- Pytanie o aktualizację nie zawiesza już NVDA i jest czytane przed przyciskami.

### 1.2.0

#### Poprawki

- Dodatek działa razem z dodatkiem Discord Message Hotkeys.

### 1.1.0

#### Nowości

- Dodatek raz dziennie sprawdza aktualizacje; możesz zainstalować od razu albo poprosić, aby zapytał ponownie jutro lub za 7 dni.

### 1.0.0

Pierwsza wersja publiczna, dla starszej aplikacji.

#### Nowości

- Menu kontekstowe są odczytywane w całości; na suwaku głośności użytkownika strzałki w górę i w dół przechodzą po menu.
- Lista serwerów sama przełącza się w tryb fokusa.
- Przyciski kamery, udostępniania ekranu i aktywności mówią, do czego służą.
- Dodatek mówi w 30 językach Discorda i sprawdza aktualizacje w serwisie GitHub.

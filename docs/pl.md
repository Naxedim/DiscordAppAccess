# Discord App Access

Umożliwia korzystanie z obu aplikacji Discord na komputer za pomocą NVDA: nowej aplikacji (Phoenix) i starszej. Działa w każdym języku Discorda. Wymaga NVDA 2025.1 lub nowszego.

## Dwa sposoby korzystania z Discorda

Naciśnij NVDA+alt+n w Discordzie, aby w dowolnej chwili przełączać się między nimi; NVDA mówi, który jest włączony. Wybór jest zachowywany po ponownym uruchomieniu NVDA.

- Sposób dodatku (domyślnie włączony): tryb przeglądania, jak na stronie internetowej, ze wszystkimi opisanymi niżej ulepszeniami.
- Własny sposób Discorda: dodatek nie tworzy strony. Poruszasz się klawiszami samego Discorda (Tab, strzałki, F6), a wszystkie klawisze Discorda trafiają do niego, na przykład Q, R lub E na wiadomości.

Ten sam wybór jest w ustawieniach NVDA, w kategorii Discord App Access: „Używaj trybu przeglądania w Discordzie”.

## Klawisze

Te klawisze działają tylko w Discordzie. Można je zmienić w oknie Zdarzenia wejścia NVDA, w kategorii Discord.

- NVDA+F5: ponownie odczytaj całe okno (nowa aplikacja).
- NVDA+F7: lista nagłówków, odnośników, przycisków i innych elementów (nowa aplikacja).
- Escape: zamknij okno dialogowe, w którym jesteś; w polu wiadomości powrót do trybu przeglądania.
- Ctrl+End: na liście wiadomości przejdź do ostatniej wiadomości.
- Applications lub Shift+F10: menu elementu, na którym jesteś; na błędnie napisanym słowie poprawki.
- NVDA+alt+f: wyświetl listę błędów pisowni w polu wiadomości.
- NVDA+alt+p: na kanale głosowym wypowiedz ping; po dwukrotnym naciśnięciu także średnią i utratę pakietów.
- Ctrl+Shift+M i Ctrl+Shift+D: klawisze Discorda dla mikrofonu i dźwięku; NVDA mówi, co się zmieniło.
- Ctrl+6: otwórz 6. serwer na klawiaturach, na których ten klawisz daje „-” (francuski AZERTY).
- NVDA+alt+m: powrót do ostatniej opcji menu (starsza aplikacja).
- NVDA+alt+r: zapisz anonimowy raport o bieżącym elemencie.
- NVDA+alt+n: przełącz między sposobem dodatku a własnym sposobem Discorda (tryb przeglądania włączony lub wyłączony).

## Ustawienia

W ustawieniach NVDA kategoria Discord App Access ma trzy opcje:

- Używaj trybu przeglądania w Discordzie (domyślnie włączone). Gdy jest wyłączone, dodatek nie tworzy strony: korzystasz z własnego dostępu z klawiatury w Discordzie (Tab, strzałki, F6), a wszystkie klawisze Discorda trafiają do niego, na przykład Q, R lub E na wiadomości. NVDA+alt+n robi to samo.
- Sprawdzaj aktualizacje w serwisie GitHub raz dziennie (nie jest pokazywane, gdy dodatek pochodzi ze Sklepu z dodatkami).
- Oferuj także wersje wstępne (domyślnie wyłączone; nie jest pokazywane, gdy dodatek pochodzi ze Sklepu z dodatkami). Wersje wstępne to wersje testowe publikowane w serwisie GitHub przed oficjalną. Są mniej przetestowane i mogą zawierać więcej błędów niż wersje stabilne.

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
- Po zmianie kanału fokus przechodzi do pola wiadomości, a nie na listę członków.

## Aktualizacje

Raz dziennie dodatek sprawdza w serwisie GitHub, czy jest nowa wersja, i pyta przed jej zainstalowaniem. Gdy zaznaczono „Oferuj także wersje wstępne”, oferuje też wersje testowe i mówi o tym w swoim pytaniu. Wersje wstępne są mniej przetestowane i mogą zawierać więcej błędów niż wersje stabilne. Nie ma sprawdzania, gdy został zainstalowany ze Sklepu z dodatkami: aktualizuje go Sklep.

## Zgłaszanie problemu

Naciśnij NVDA+alt+r na elemencie, na którym występuje problem. Raport jest zapisywany w `%APPDATA%\nvda\discordAppAccess-reports`. Jest anonimowy: nazwy osób, serwerów i kanałów, wiadomości i liczby są przed zapisaniem pliku zastępowane neutralnymi kodami (m1, m2, 0). Wyślij go z opisem na [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Pytania, pomysły i opinie są mile widziane w [dyskusjach](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Licencja

GNU General Public License version 2. Autor: Naxedim.

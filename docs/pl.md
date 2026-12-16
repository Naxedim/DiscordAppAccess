# Discord App Access

Discord App Access to dodatek do NVDA, który ułatwia korzystanie z czytnikiem ekranu z obu aplikacji Discord na komputer:

- **nowej aplikacji**, napisanej w języku Rust (Discord nazywa ją Phoenix; można ją wybrać w Ustawienia > Phoenix);
- **starszej aplikacji**, zbudowanej na Chromium.

Dodatek działa w każdym języku Discorda: opiera się na strukturze aplikacji, a nigdy na ich tekstach. Jego własne komunikaty i ten przewodnik są dostępne w 30 językach Discorda.

## Instalacja

1. Pobierz plik `.nvda-addon` z [najnowszego wydania](https://github.com/Naxedim/DiscordAppAccess/releases/latest) albo zainstaluj dodatek ze Sklepu z dodatkami NVDA (Add-on Store).
2. Otwórz plik i potwierdź: NVDA zainstaluje dodatek i poprosi o ponowne uruchomienie.
3. Jeśli używano wcześniejszego dodatku o nazwie „Discord Phoenix Access” lub „discordAccess”, usuń go: Discord App Access robi wszystko, co one robiły.

Dodatek wymaga NVDA w wersji 2025.1 lub nowszej.

## Nowa aplikacja (Phoenix)

Nowa aplikacja nie udostępnia NVDA strony internetowej: bez tego dodatku nie ma w ogóle trybu przeglądania. Dodatek go tworzy, wzorując się na Discordzie w przeglądarce, z takimi samymi nagłówkami, regionami, listami i rolami.

### Czytanie okna

- Tryb przeglądania działa jak na stronie internetowej: strzałki czytają okno, działają klawisze szybkiej nawigacji (H dla każdej wiadomości, D dla regionów, B dla przycisków, K dla odnośników, E dla pól edycji, F dla pól formularza, I dla elementów listy), NVDA+F7 wyświetla listę elementów, Enter aktywuje, Shift ze strzałkami zaznacza tekst.
- NVDA+F5 czyta całe okno od nowa.
- Strona podąża za Discordem: gdy zmieniasz kanał i gdy przychodzą nowe wiadomości, bez żadnych działań z Twojej strony.
- Każda wiadomość jest elementem listy; jej nagłówek (autor i godzina) jest nagłówkiem poziomu 3. Wiadomość następująca po innej od tej samej osoby zaczyna się od godziny.
- Skrzynka odbiorcza, ustawienia, Soundboard i udostępnianie ekranu są oknami dialogowymi, z nagłówkami strony internetowej.
- Enter na serwerze lub wiadomości prywatnej otwiera ją; Enter na kategorii kanałów zwija ją lub rozwija.
- Escape zamyka okno dialogowe, w którym jesteś, nawet gdy Discord zostawił fokus gdzie indziej. W polu wiadomości Escape wraca do trybu przeglądania.

### Wiadomości

- Gdy dojdziesz do pierwszych wiadomości kanału, ładowane są starsze.
- Po przewinięciu w górę za ostatnią załadowaną wiadomością pojawia się przycisk „Przejdź do najnowszych wiadomości”, a Ctrl+End na liście wiadomości robi to samo: Discord wraca do najnowszych wiadomości, a kursor przechodzi do ostatniej. W innych miejscach Ctrl+End pozostaje klawiszem NVDA.
- Listy znajomych, wiadomości prywatnych i członków ładują pozostałe elementy, gdy dojdziesz do ich końca.

### Pisanie i pisownia

Nowa aplikacja nie informuje NVDA, które słowa są błędnie napisane. Dodatek używa sprawdzania pisowni Windows (tego, którego używają Edge i Word), w języku NVDA lub w języku Windows, jeśli język NVDA nie ma słownika.

- W polu wiadomości NVDA odtwarza dźwięk błędu pisowni, gdy wpiszesz błędnie napisane słowo, i odczytuje błędy tak jak w przeglądarce.
- NVDA+alt+f wyświetla listę błędów pisowni w polu.
- Klawisz Applications na błędnie napisanym słowie otwiera menu: poprawki, Ignoruj, Dodaj do słownika oraz własne menu Discorda.

### Menu i przełączniki

- Klawisz Applications i Shift+F10 otwierają menu elementu, na którym jesteś (nowa aplikacja otwiera menu elementu pod myszą).
- W menu strzałki nie zacinają się już na polach wyboru; strzałka w lewo w podmenu wraca do opcji, która je otworzyła.
- Mikrofon i dźwięk są przełącznikami (klawisz X). Ctrl+Shift+M i Ctrl+Shift+D, własne klawisze Discorda, informują, co się zmieniło.
- Przyciski kamery, udostępniania ekranu i aktywności mówią, co robią.

### Głos

- Na kanale głosowym NVDA+alt+p podaje średnie opóźnienie, ostatnie opóźnienie i utratę pakietów. Dodatek otwiera okno ze szczegółami głosu, czyta je i zamyka.

### Serwery

- Ctrl+6 otwiera 6. element listy serwerów na klawiaturach, na których ten klawisz daje „-” (francuski AZERTY): nowa aplikacja sama tego nie robi.

## Starsza aplikacja

- Menu kontekstowe (klawisz Applications na osobie, kanale lub wiadomości) są czytane w całości, łącznie z częściami, które Discord pomija w nazwie opcji; opcja otwierająca podmenu mówi o tym.
- Na suwaku głośności użytkownika strzałki w lewo i w prawo zmieniają głośność, a strzałki w górę i w dół przechodzą do pozostałych opcji menu.
- Gdy Discord zrzuca fokus na stronę, choć menu jest nadal otwarte, fokus wraca do ostatniej opcji. NVDA+alt+m robi to ręcznie.
- Lista serwerów sama przełącza się w tryb fokusu: jeden serwer w wierszu.
- Przyciski kamery, udostępniania ekranu i aktywności mówią, co robią.

## Klawisze

Wszystkie te klawisze działają tylko w Discordzie. Można je zmienić w oknie Zdarzenia wejścia NVDA, w kategorii Discord.

| Klawisz | Działanie |
| --- | --- |
| NVDA+F5 | Nowa aplikacja: przeczytaj całe okno od nowa |
| NVDA+F7 | Nowa aplikacja: lista elementów (nagłówki, odnośniki, przyciski...) |
| Escape | Nowa aplikacja: zamknij okno dialogowe, w którym jesteś; w polu wiadomości powrót do trybu przeglądania |
| Ctrl+End | Nowa aplikacja, na liście wiadomości po przewinięciu w górę: powrót do najnowszych wiadomości |
| Applications, Shift+F10 | Nowa aplikacja: menu elementu, na którym jesteś; na błędnie napisanym słowie poprawki |
| NVDA+alt+f | Wyświetl listę błędów pisowni w polu wiadomości |
| NVDA+alt+p | Nowa aplikacja, na kanale głosowym: podaj ping połączenia |
| Ctrl+Shift+M, Ctrl+Shift+D | Nowa aplikacja: własne klawisze Discorda dla mikrofonu i dźwięku; NVDA mówi, co się zmieniło |
| Ctrl+6 | Nowa aplikacja, klawiatury, na których ten klawisz daje „-”: otwórz 6. element listy serwerów |
| NVDA+alt+m | Starsza aplikacja: powrót do ostatniej opcji menu |
| NVDA+alt+r | Napisz raport o bieżącym elemencie, w obu aplikacjach |

## Aktualizacje

Raz dziennie dodatek szuka nowszej wersji w serwisie GitHub i pyta przed jej zainstalowaniem: Zainstaluj teraz, Jutro (także Escape) lub Przypomnij za 7 dni. To sprawdzanie jest wyłączone, gdy dodatek zainstalowano ze Sklepu z dodatkami NVDA, który sam obsługuje aktualizacje. Klawisz do ręcznego sprawdzania można przypisać w oknie Zdarzenia wejścia NVDA, w kategorii Discord.

## Co dodatek robi w Twoim imieniu

Nowa aplikacja nie daje NVDA możliwości zrobienia niektórych rzeczy. Tylko w takich przypadkach dodatek działa tak, jak działałby użytkownik, wewnątrz okna Discorda:

- **Kółko myszy**: aby załadować starsze wiadomości, aby sprowadzić z powrotem najnowsze, aby załadować resztę listy i aby przywołać element listy do widoku, zanim otworzy się jego menu. Kółko to komunikat wysyłany do okna Discorda: wskaźnik myszy się nie porusza.
- **Kliknięcie prawym przyciskiem**: klawisz Applications i Shift+F10 otwierają menu elementu, na którym jesteś, kliknięciem prawym przyciskiem w jego miejscu.
- **Klawisze**: zastąpienie błędnie napisanego słowa wpisuje poprawkę za pomocą komunikatów wysyłanych do okna Discorda, a nie prawdziwych naciśnięć klawiszy. Enter jest wysyłany, aby otworzyć serwer, wiadomość prywatną, przycisk z menu lub okno; Escape jest wysyłany po przywróceniu fokusu w oknie dialogowym, aby Discord je zamknął.

Wszędzie tam, gdzie nowa aplikacja oferuje sposób działania przez UI Automation, dodatek z niego korzysta i niczego nie wysyła. W starszej aplikacji dodatek tylko przekazuje Discordowi Twoje własne klawisze.

## Prywatność i sieć

Jedynym połączeniem jest codzienne sprawdzanie aktualizacji w wydaniach tego dodatku w serwisie GitHub (żadnego, gdy zainstalowano go ze sklepu z dodatkami). Nic nie jest zbierane ani nigdzie wysyłane.

## Zgłaszanie problemu

1. Przejdź do elementu, na którym występuje problem, i naciśnij NVDA+alt+r: dodatek zapisuje raport i mówi „Raport Discord zapisany”.
2. Raporty znajdują się w folderze `%APPDATA%\nvda\discordAppAccess-reports`. Mogą zawierać nazwy osób, serwerów i kanałów: przeczytaj je przed udostępnieniem.
3. Otwórz zgłoszenie w serwisie [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) z raportem i opisem tego, co zrobiono.

## Inne dodatki

Discord App Access działa obok dodatku Discord Message Hotkeys: NVDA ładuje tylko jeden moduł dla Discorda, więc ten dodatek stawia własny na pierwszym miejscu i opiera się na drugim, którego klawisze nadal działają. Żadna inna aplikacja ani żaden inny dodatek nie są naruszone.

## Licencja

GNU General Public License wersja 2. Autor: Naxedim.

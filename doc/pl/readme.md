# Academic Qualis — Podręcznik użytkownika

**Wersja 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Strona projektu](https://github.com/mpquemel/academicqualis)

## 1. Opis

**Academic Qualis** (`academicqualis`) to dodatek dla programu NVDA, który jednym skrótem klawiszowym sprawdza kategorię **Qualis CAPES** czasopisma naukowego na podstawie jego numeru **ISSN** skopiowanego do schowka.

Za pomocą jednego skrótu możesz:

- Usłyszeć najnowszą kategorię czasopisma oraz okres oceny (na przykład `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`).
- Otworzyć raport historyczny zawierający wszystkie okresy oceny znalezione w bazie danych oraz wszystkie obszary oceny czasopisma.
- Pracować całkowicie **offline**: baza danych jest wbudowana w dodatek; nie jest nawiązywane żadne połączenie sieciowe ani nic nie jest nigdzie wysyłane.

Dodatek jest przeznaczony dla badaczy, studentów, redaktorów i recenzentów, którzy potrzebują poznać kategorię Qualis podczas czytania artykułu, pisania publikacji lub porównywania czasopism do wyboru.

## 2. Wymagania

- **NVDA 2026.1 lub nowszy** (Python 3.13, 64-bit).
- **Windows 10 lub nowszy**.
- **Połączenie z internetem nie jest wymagane** — baza danych jest lokalna i dostępna tylko do odczytu.

## 3. Instalacja

1. Pobierz pakiet `academicqualis-1.0.0.nvda-addon`.
2. Otwórz plik bezpośrednio lub przejdź do **Menu NVDA → Narzędzia → Sklep z dodatkami → Zainstaluj z zewnętrznego źródła** i wybierz pobrany plik.
3. Potwierdź komunikat instalacji i uruchom ponownie NVDA po wyświetleniu monitu.
4. Naciśnij **NVDA+Shift+Q**, aby sprawdzić numer ISSN.

Aby usunąć dodatek później: **Menu NVDA → Narzędzia → Sklep z dodatkami → Zainstalowane dodatki → Academic Qualis → Usuń**.

## 4. Polecenia i skróty klawiszowe

| Skrót | Kategoria | Działanie |
|---|---|---|
| **NVDA+Shift+Q** | Academic Qualis | Sprawdza numer ISSN w schowku. **Pojedyncze naciśnięcie:** ogłasza najnowszą kategorię i okres oceny. **Dwukrotne naciśnięcie:** otwiera raport historyczny Qualis Capes. **Trzecie i kolejne naciśnięcia:** ignorowane (bez otwierania dodatkowego okna). |

Możesz dostosować ten gest w dowolnym momencie w **Menu NVDA → Ustawienia → Zdarzenia wejścia → Academic Qualis**.

> **Wskazówka.** Skrypt jest oznaczony jako „mów na żądanie”: w trybie mowy NVDA *na żądanie* (mowa na żądanie użytkownika) naciśnięcie **NVDA+Shift+Q** nadal odczytuje wynik, ponieważ polecenie jest wyraźnym żądaniem użytkownika.

## 5. Jak odczytywany jest ISSN

1. Skopiuj tekst zawierający numer ISSN — nie musi to być wyłącznie sam ISSN. Możesz na przykład zaznaczyć całe zdanie `Opublikowano w Revista X, ISSN 0004-2749, t. 13` i nacisnąć **Ctrl+C**.
2. Naciśnij **NVDA+Shift+Q**.
3. Dodatek wyodrębnia z tekstu pierwszy **prawidłowy** numer ISSN: akceptuje formaty `1234-5678` (z myślnikiem) oraz `12345678` (bez myślnika), bez rozróżniania wielkości liter dla cyfry kontrolnej `X`.
4. Numer ISSN jest weryfikowany za pomocą **cyfry kontrolnej** (ISO 3297). Liczby, które nie są prawdziwym numerem ISSN — kod pocztowy, data taka jak `20260708`, numer telefonu — są ignorowane, a wyszukiwanie jest kontynuowane w dalszej części tekstu.
5. Dopiero po pozytywnej weryfikacji czasopismo jest wyszukiwane we wbudowanej bazie danych.

> **Uwaga.** Jeśli w skopiowanym tekście znajduje się kilka numerów ISSN, używany jest pierwszy prawidłowy. Aby sprawdzić inny, skopiuj wyłącznie ten numer ISSN lub dostosuj zaznaczenie.

## 6. Użycie krok po kroku

### 6.1 Pojedyncze naciśnięcie — szybki odczyt kategorii

1. Skopiuj numer ISSN, na przykład `0004-2749`.
2. Naciśnij raz **NVDA+Shift+Q**.
3. NVDA ogłosi: `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia (Impresso)`.

Komunikat zawsze zawiera okres oceny, dzięki czemu czasopismo, którego ostatnia ocena jest starsza niż bieżące czterolecie, nie zostanie pomylone z ocenianym obecnie.

### 6.2 Dwukrotne naciśnięcie — pełny raport historyczny

1. Mając ten sam numer ISSN nadal w schowku, naciśnij **NVDA+Shift+Q** ponownie (szybko).
2. NVDA otworzy raport **Historia Qualis Capes** w trybie czytania HTML, zawierający:

- **tytuł czasopisma**;
- **ISSN**;
- **obszary oceny** — gdy czasopismo należy do więcej niż jednego obszaru, wyświetlane są wszystkie (do 50; np. *Arquivos Brasileiros de Oftalmologia* występuje w 20 obszarach);
- **historię ocen**, po jednym wierszu na każdy znaleziony okres: `2010-2012: B1`, `2021-2024: A4`.

3. Poruszaj się po raporcie za pomocą zwykłych klawiszy trybu czytania NVDA: **H** dla nagłówków, **K** dla linków, strzałek do czytania wiersz po wierszu. Raport zawiera przycisk **Zamknij** oraz przycisk **Kopiuj** (do skopiowania tekstu do schowka).
4. Naciśnij **Enter** na przycisku Zamknij (lub **Escape**), aby wrócić.

### 6.3 Co oznaczają okresy

Wbudowana baza danych obejmuje cztery okresy oceny:

| Okres | Zakres |
|---|---|
| 2010-2012 | Częściowy (obejmuje tylko część czasopism) |
| 2013-2016 | Częściowy |
| 2017-2020 | Częściowy |
| 2021-2024 | Pełna ocena (wszystkie czasopisma) |

Gdy czasopismo nie ma oceny w najnowszym okresie, pojedyncze naciśnięcie nadal podaje ostatni znaleziony okres, wyraźnie oznaczony datą — na przykład `Qualis B4 (2010-2012), ...`.

> **Wskazówka.** Aby porównać dwa czasopisma, skopiuj pierwszy ISSN, naciśnij **NVDA+Shift+Q**, następnie skopiuj drugi ISSN i naciśnij ponownie. Jeśli drugie naciśnięcie nastąpi zbyt szybko po pierwszym, dodatek potraktuje je jako dwukrotne naciśnięcie i otworzy raport pierwszego czasopisma; skopiowanie nowego numeru ISSN (Ctrl+C) między dwoma naciśnięciami resetuje tę sekwencję.

### 6.4 Odczytywanie wyniku w innych sytuacjach

| Co się dzieje | Co słyszysz |
|---|---|
| Schowek nie zawiera tekstu lub nie można go odczytać | `Schowek jest pusty lub ma nieprawidłowy format.` |
| Tekst nie zawiera numeru ISSN z prawidłową cyfrą kontrolną | `Nie znaleziono prawidłowego numeru ISSN w schowku.` |
| Prawidłowy numer ISSN, ale nie ma go w bazie danych | `Nie znaleziono numeru ISSN 0000-0000 w bazie danych Qualis.` |
| Znaleziono czasopismo | `Qualis <kategoria> (<okres>), <tytuł>` |
| Nie można odczytać indeksu bazy danych | `Nie udało się odczytać bazy danych.` (szczegóły w logu NVDA) |

## 7. Wskazówki dla użytkowników niewidomych i słabowidzących

- Wynik jest ogłaszany za pośrednictwem mowy NVDA, dzięki czemu działa z dowolnym syntezatorem i przy dowolnej prędkości mowy.
- Raport otwierany po dwukrotnym naciśnięciu to natywne okno HTML NVDA z obsługą trybu czytania: respektuje Twoje ustawienia NVDA (poziom interpunkcji, tryb czytania, odczytywanie linków).
- W raporcie przycisk **Kopiuj** kopiuje cały tekst, dzięki czemu możesz go wkleić do wiadomości e-mail, raportu lub arkusza kalkulacyjnego.
- Nic nie jest zapisywane: dodatek nie przechowuje historii zapytań i nie zapisuje żadnych plików.

## 8. Konfiguracja

Nie ma panelu ustawień: dodatek nie posiada opcji do skonfigurowania. Skrót klawiszowy można zmienić w **Menu NVDA → Ustawienia → Zdarzenia wejścia → Academic Qualis**.

## 9. Rozwiązywanie problemów

- **„Schowek jest pusty lub ma nieprawidłowy format”** — schowek nie zawiera tekstu lub inna aplikacja go blokuje. Skopiuj numer ISSN ponownie i powtórz czynność.
- **„Nie znaleziono prawidłowego numeru ISSN w schowku”** — sprawdź, czy skopiowany tekst zawiera numer ISSN; cyfra kontrolna musi być poprawna (ostatni znak, którym może być `X`). Przykład prawidłowego numeru ISSN: `0004-2749`.
- **„Nie znaleziono numeru ISSN ... w bazie danych Qualis”** — czasopismo nie jest oceniane w Qualis (lub jego ISSN uległ zmianie). Sprawdź numer ISSN podany przez czasopismo albo na stronie CAPES/Plataforma Sucupira.
- **„Nie udało się odczytać bazy danych”** — plik danych dodatku jest uszkodzony; zainstaluj dodatek ponownie. Szczegóły znajdują się w logu NVDA (**Menu NVDA → Narzędzia → Pokaż log**).
- **Dodatek nic nie mówi** — sprawdź przypisany gest w **Zdarzenia wejścia** oraz upewnij się, że dodatek jest włączony w **Sklep z dodatkami → Zainstalowane dodatki**.

## 10. Historia wersji

### 1.0.0

- Pierwsze wydanie.
- Sprawdzanie klasyfikacji Qualis Capes na podstawie ISSN z weryfikacją cyfry kontrolnej według ISO 3297.
- Pojedyncze naciśnięcie dla najnowszej kategorii (z okresem oceny), dwukrotne naciśnięcie dla pełnego raportu historycznego.
- Wbudowana baza danych Qualis 2010-2024 (pełna za lata 2021-2024) z listą obszarów oceny dla każdego czasopisma.
- Interfejs i podręcznik przetłumaczone na 17 języków.

## 11. Prywatność

Dodatek działa całkowicie offline: odczytuje wyłącznie skopiowany przez Ciebie tekst ze schowka oraz lokalną bazę danych dołączoną do pakietu. Nie łączy się z internetem, nie wysyła żadnych danych ani nie zapisuje plików.

## 12. Licencja

GPL v2 — ta sama licencja co NVDA.

## 13. Autorstwo i źródła

- Autor: Melhym Quemel — <mpquemel@gmail.com>
- Dane: CAPES / Plataforma Sucupira.

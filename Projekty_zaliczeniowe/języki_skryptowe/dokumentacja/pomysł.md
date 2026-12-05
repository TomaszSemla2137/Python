# Założenia projektu: SystemDiagnost

## O co chodzi w projekcie?
Narzędzie konsolowe (CLI) w Pythonie do sprawdzania stanu komputera, testowania jego stabilności pod obciążeniem i prostej konserwacji systemu (działa na Windows i Linux). Wszystko sterowane z pliku konfiguracyjnego JSON.

---

## Co program ma robić? (Główne funkcje)

### 1. Raport systemowy (Audyt)
* Wykrywa system operacyjny (Windows / Linux) lub bierze wybór z konfiguracji.
* Zbiera dane o sprzęcie (procesor, RAM, dyski, sieć) w tle (równolegle), odpalając odpowiednie komendy systemowe.
* Przerabia surowe dane na czytelny tekst i zapisuje gotowy raport jako plik `.md`.

### 2. Testy obciążeniowe i diagnostyka
* Odpala krótkie testy obciążające CPU, RAM i dysk, żeby sprawdzić, czy sprzęt się nie sypie.
* Porównuje wyniki z limitami wpisanymi w pliku `config.json` (np. czy nie brakuje miejsca na dysku albo czy RAM nie jest zapchany).
* Wyświetla w konsoli ładną tabelkę z wynikami (`OK` / `BŁĄD`).
* Zapisuje wyniki do pliku `testy_obciazeniowe-DATA.md`. Jeśli coś poszło nie tak, tworzy osobny plik `bledy_w_czasie_testow-DATA.md`.

### 3. Proste naprawy i konserwacja
* Wyświetla w konsoli menu, z którego użytkownik wybiera akcję (wymaga uprawnień administratora/roota):
  * **Optymalizacja dysku** (defragmentacja dla zwykłych dysków HDD, TRIM dla dysków SSD).
  * **Czyszczenie śmieci** (usuwa pliki tymczasowe i cache, a potem pokazuje, ile miejsca udało się odzyskać).
  * **Sprawdzenie aktualizacji** (pokazuje listę dostępnych aktualizacji w systemie).

---

## Dodatkowe wymogi (żeby program był solidny)
* **Konfiguracja w JSON:** Użytkownik ustawia w jednym pliku, co ma być testowane, ile mają trwać testy i jakie są progi błędów. Program przed startem sprawdza, czy ten plik nie ma błędów.
* **Bezpieczne przerywanie (`Ctrl+C`):** Jak użytkownik przerwie testy w trakcie, program nie wywala błędu na pół ekranu, tylko bezpiecznie sprząta po sobie i zapisuje to, co zdążył zebrać.
* **Podział na klasy:** Logika ma być rozbita na osobne klasy (osobno obsługa Windowsa, osobno Linuxa, osobno robienie raportów, osobno testy).
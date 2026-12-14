# Architektura projektu i sposób łączenia modułów (Python + `pygame`)

Niniejszy dokument wyjaśnia strukturę plików projektu, przepływ danych między nimi oraz kolejność implementacji poszczególnych warstw gry, tak aby całość tworzyła spójną, skalowalną aplikację.

---

## 1. Architektura przepływu danych (kto z kim rozmawia)

Aby kod nie zamienił się w jeden ogromny, trudny do debugowania plik, projekt dzielimy na **6 niezależnych modułów**, które komunikują się ze sobą za pomocą prostych obiektów i metod:

```text
                       ┌─────────────────────────────┐
                       │           main.py           │
                       │ (Główna pętla 60 FPS + UI)  │
                       └──────────────┬──────────────┘
                                      │
          ┌───────────────────────────┼───────────────────────────┐
          ▼                           ▼                           ▼
┌───────────────────┐       ┌───────────────────┐       ┌───────────────────┐
│    storage.py     │       │     combat.py     │       │    animator.py    │
│  (Zapis/Odczyt    │       │  (Tury, Rzuty D&D │       │  (Klatki GIF-ów,  │
│   saves.json)     │       │   1k20 vs KP)     │       │  idle/walk/attack)│
└─────────┬─────────┘       └─────────┬─────────┘       └─────────┬─────────┘
          │                           │                           │
          └───────────────────────────┼───────────────────────────┘
                                      ▼
                       ┌─────────────────────────────┐
                       │    models.py + hex_grid.py  │
                       │ (Dane postaci, KP, BFS,     │
                       │  współrzędne heksów)        │
                       └─────────────────────────────┘
```

---

## 2. Kolejność pisania kodu (krok po kroku)

### Krok 1: Fundamenty matematyczne i modele danych (`models.py` oraz `hex_grid.py`)

Zaczynamy od czystej logiki w Pythonie, **bez warstwy graficznej**:

1. W `models.py` tworzymy funkcję `get_modifier(val)` ze wzorem `(val - 10) // 2` oraz parser kości `roll_dice("2k5")`, który dzieli tekst po literze `"k"` i wykonuje pętlę `random.randint()`.
2. Tworzymy klasy `Weapon`, `Armor`, `Character` i `Enemy`. Klasa `Character` posiada metodę `get_ac()`, która dynamicznie wylicza Klasę Pancerza: `10 + get_modifier(self.stats["Zręczność"]) + self.armor.bonus`.
3. W `hex_grid.py` zapisujemy funkcje zamieniające współrzędne siatki `(col, row)` na piksele ekranu `(x, y)` i odwrotnie, oraz algorytm **BFS** (`get_reachable_hexes`), który zwraca słownik dostępnych pól w zasięgu ruchu jednostki.

### Krok 2: System animacji klatkowych (`animator.py`)

Następnie budujemy most między Twoimi plikami `.gif` a ekranem `pygame`:

1. Funkcja `load_gif_frames(path)` otwiera GIF za pomocą biblioteki `Pillow`, wyciąga każdą kolejną klatkę, konwertuje ją do formatu RGBA i zamienia na obiekt `pygame.Surface` za pomocą `pygame.image.fromstring(...)`.
2. Klasa `SpriteAnimator` przechowuje słownik wszystkich animacji danej jednostki:

```python
animations = {
    "idle": [klatka_0, klatka_1, ...],
    "walk": [klatka_0, klatka_1, ...],
    "attack": [klatka_0, klatka_1, ...]
}
```

3. W każdej klatce gry wywoływana jest metoda `animator.update(dt)`, która przesuwa licznik czasu i zmienia numer wyświetlanej klatki. Jeśli animacja `"attack"` dojdzie do końca listy klatek, automatycznie przełącza stan z powrotem na `"idle"`.

### Krok 3: Logika bitwy i sztuczna inteligencja (`combat.py`)

Łączymy modele postaci z siatką heksagonalną i animatorem:

1. Obiekt `CombatManager` przechowuje listę jednostek na planszy, kolejkę inicjatywy posortowaną po **Zręczności** oraz stan aktualnej fali (np. na poziomie trudnym po wyczyszczeniu Fali 1 natychmiast spawnuje Falę 2).
2. **Jak klei się ruch i animacja chodzenia:**
   * Gdy gracz kliknie docelowy heks, `hex_grid.py` zwraca listę kroków, np. `[(2,3), (3,3), (4,4)]`.
   * Jednostka zmienia stan animacji na `unit.animator.play("walk")`.
   * W każdej klatce gry (`update(dt)`) pozycja pikselowa `(unit.px, unit.py)` przesuwa się płynnie w stronę środka kolejnego heksa na liście. Gdy osiągnie ostatni heks, zmienia stan na `unit.animator.play("idle")`.
3. **Jak klei się atak i animacja uderzenia:**
   * Gdy jednostka podejdzie obok celu (lub strzela z łuku/różdżki), ustawia kierunek `unit.facing_left` w stronę wroga i wywołuje `unit.animator.play("attack")`.
   * W momencie wyprowadzenia ciosu `combat.py` wykonuje rzut `1k20 + modyfikator` przeciwko `target.get_ac()`, sprawdza próg krytyka ze **Sprytu** (`20 - mod_sprytu`), odejmuje `target.hp` i dopisuje wynik do dziennika walki na ekranie.

### Krok 4: Zapis i odczyt postępów (`storage.py`)

1. Po utworzeniu nowej postaci (wylosowaniu 2 cech klasowych z przedziału `10–14`) oraz po każdym wygranym lochu (dodaniu stałego PD i wylosowanego przedmiotu), `storage.py` zamienia obiekt `Character` na zwykły słownik Pythona (`to_dict()`) i zapisuje go do pliku `saves.json`.
2. Na ekranie **Wczytaj grę** funkcja `load_characters()` odczytuje ten plik i odtwarza obiekty `Character` wraz z ich aktualnym ekwipunkiem i poziomem doświadczenia.

### Krok 5: Główna pętla i maszyna stanów ekranów (`main.py`)

Plik `main.py` spina wszystko w jedną aplikację za pomocą zmiennej `current_state`:

* `current_state = "MAIN_MENU"` $\rightarrow$ rysuje ekran tytułowy i przyciski **Nowa gra** / **Wczytaj grę**.
* `current_state = "CHAR_SELECT"` $\rightarrow$ rysuje 3 ramki klas z awatarami, statystykami i przyciskiem zatwierdzenia.
* `current_state = "LOAD_GAME"` $\rightarrow$ rysuje listę zapisanych postaci z `storage.py`.
* `current_state = "DUNGEON_SELECT"` $\rightarrow$ pozwala wybrać 1 z 3 lochów oraz poziom trudności (**Łatwy**, **Średni**, **Trudny**).
* `current_state = "COMBAT"` $\rightarrow$ przekazuje sterowanie do `CombatManager`, rysuje siatkę heksów, animowane sprite'y oraz podsumowanie nagród po wygranej bitwie.

---

## 3. Schemat jednej klatki w `main.py` (60 razy na sekundę)

Każda pojedyncza klatka gry wykonuje dokładnie te **4 kroki w tej samej kolejności**:

1. **Pomiar czasu (`dt`):** `dt = clock.tick(60) / 1000.0` (ile sekund minęło od poprzedniej klatki).
2. **Obsługa wejścia (`Events`):** sprawdzenie kliknięć myszą w przyciski UI lub heksy na planszy.
3. **Aktualizacja logiki (`Update`):** przesunięcie jednostek idących po ścieżce heksów, aktualizacja klatek animacji GIF-ów (`animator.update(dt)`), wykonanie ruchu AI przeciwników.
4. **Rysowanie obrazu (`Draw`):**
   * wyczyszczenie ekranu,
   * narysowanie tła i siatki heksów,
   * narysowanie podświetleń zasięgu ruchu i ataku,
   * narysowanie animowanych sprite'ów (posortowanych od góry do dołu po współrzędnej `y`, aby postacie stojące niżej naturalnie zasłaniały te wyżej),
   * narysowanie interfejsu UI i odświeżenie ekranu (`pygame.display.flip()`).
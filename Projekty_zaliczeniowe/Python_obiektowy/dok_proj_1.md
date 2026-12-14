# Dokumentacja wstępna projektu (GDD) – Dungeon Crawler w Pythonie (`pygame`)

## 1. Cel i założenia ogólne

Projekt to turowa gra typu *dungeon crawler* napisana w języku **Python** z wykorzystaniem biblioteki graficznej **`pygame`**. Rozgrywka łączy taktyczną walkę na **siatce heksagonalnej** (wzorowaną na *Heroes of Might and Magic III*), **system animacji klatkowych sprite'ów**, generator liczb pseudolosowych (`random`), rzuty kośćmi w notacji `XkY` oraz mechanikę testów trafienia i modyfikatorów statystyk z systemu *Dungeons & Dragons* (D&D).

---

## 2. Mechanika postaci, statystyk i ekwipunku

### 2.1. Statystyki bazowe i modyfikatory (system D&D)

Każda postać opisana jest przez **6 statystyk**:

1. **Siła (STR)** – modyfikator dodawany do obrażeń zadawanych bronią białą (wręcz).
2. **Zręczność (DEX)** – modyfikator dodawany do testu trafienia (`1k20`), obrażeń bronią dystansową (łuki), kolejności inicjatywy oraz do Klasy Pancerza (KP).
3. **Spryt (CUN)** – modyfikator zwiększający szansę na trafienie krytyczne (obniża próg wyrzucenia krytyka na kości `1k20`, bazowo z `20` w dół).
4. **Wytrzymałość (CON)** – modyfikator wpływający na maksymalną pulę Punktów Życia (HP).
5. **Magia (MAG)** – modyfikator dodawany do trafienia i obrażeń zadawanych bronią magiczną (różdżki, laski).
6. **Siła woli (WIL)** – modyfikator obrony przed zaklęciami i klątwami przeciwników oraz puli Punktów Many (MP).

**Wzór na modyfikator statystyki:**

$$
\text{Modyfikator} = \left\lfloor \frac{\text{Wartość statystyki} - 10}{2} \right\rfloor
$$

*Przykłady przeliczeń:* `8` $\rightarrow$ `-1`, `10` $\rightarrow$ `0`, `12` $\rightarrow$ `+1`, `14` $\rightarrow$ `+2`.

### 2.2. Zasady tworzenia nowej postaci

* Wszystkie 6 statystyk startują z wartością bazową **`10`**.
* Dla wybranej klasy postaci **2 statystyki klasowe** są losowane z przedziału **`10–14`** (`random.randint(10, 14)`).
* Ekwipunek postaci składa się **wyłącznie z broni oraz zbroi** (brak dodatkowych slotów na mikstury, pierścienie itp.).

### 2.3. Klasa Pancerza (KP) i mechanika trafienia

Test trafienia polega na wykonaniu rzutu **`1k20 + modyfikator_ataku`** i porównaniu wyniku z **Klasą Pancerza (KP)** celu. Trafienie następuje, gdy wynik jest **równy lub wyższy** od KP celu. W przypadku trafienia krytycznego (zależnego od modyfikatora ze **Sprytu**) podwajana jest liczba kości obrażeń broni.

$$
\text{KP} = 10 + \text{mod(Zręczność)} + \text{bonus\_zbroi}
$$

### 2.4. Klasy postaci startowych

| Klasa | 2 losowane statystyki (`10–14`) | Pozostałe 4 statystyki | Bonus zbroi do KP | Broń startowa (obrażenia) |
| :--- | :--- | :--- | :--- | :--- |
| **Rycerz** | **Siła**, **Wytrzymałość** | `10` | `+2` ($\text{KP} = 12 + \text{mod(Zr)}$) | **Miecz** (`1k6`, wręcz) |
| **Łotrzyk** | **Zręczność**, **Spryt** | `10` | `+1` ($\text{KP} = 11 + \text{mod(Zr)}$) | **Sztylet** (`1k4`, wręcz) oraz **Łuk** (`1k6`, dystans) |
| **Mag** | **Magia**, **Siła woli** | `10` | `0` ($\text{KP} = 10 + \text{mod(Zr)}$) | **Różdżka** (`1k6`, dystans magiczny) |

---

## 3. Taktyczna siatka heksagonalna i system walki (wzór *Heroes III*)

### 3.1. Struktura planszy heksagonalnej

* Pole bitwy składa się z dwuwymiarowej siatki sześciokątów (np. układ *odd-r* o wymiarach `11x7` lub `13x9` heksów) z przeszkodami terenowymi (kolumny, głazy, ściany lochu).
* Jednostka gracza rozstawiana jest po lewej stronie planszy, a przeciwnicy po prawej.
* Obliczenia odległości między polami oraz wyznaczanie 6 sąsiadów realizowane są za pomocą konwersji na współrzędne sześcienne (*cube coordinates*).

### 3.2. Wyszukiwanie ścieżek i zasięg ruchu (BFS / A*)

* Każda jednostka posiada określoną szybkość ruchu wyrażoną w liczbie heksów na turę (np. `3–4` heksy).
* Na początku tury gracza algorytm przeszukiwania wszerz (**BFS**) wyznacza i podświetla wszystkie dostępne pola w zasięgu ruchu, omijając przeszkody i inne jednostki.
* Po najechaniu kursorem na heks wyświetlana jest najkrótsza trasa krok po kroku.

### 3.3. Zasady starć wręcz i dystansowych na siatce

* **Kolejka inicjatywy:** kolejność ruchów w rundzie ustalana jest na podstawie **Zręczności** (z opcjami taktycznymi gracza: **Czekaj** — przesunięcie tury na koniec rundy, oraz **Broń się** — tymczasowy bonus `+2` do KP).
* **Walka wręcz (zasięg `1` heks):** kliknięcie na przeciwnika będącego w zasięgu ruchu powoduje automatyczne przejście postaci po najkrótszej ścieżce na wolny heks sąsiadujący z wrogiem i natychmiastowe wyprowadzenie ataku.
* **Walka dystansowa i magiczna (zasięg `> 1` heks):** jednostki wyposażone w łuk lub różdżkę atakują cel z odległości bez konieczności podchodzenia. W przypadku Łotrzyka, gdy wróg stoi na sąsiednim heksie, postać automatycznie korzysta ze **Sztyletu (`1k4`)**, a na dystans z **Łuku (`1k6`)**.

---

## 4. System animacji sprite'ów (GIF / klatki)

Aby odwzorować płynność animacji z *Heroes of Might and Magic III* bez blokowania głównej pętli `pygame`, każda jednostka posiada własny kontroler animacji:

1. **Przygotowanie zasobów (ang. *Asset Pipeline*):** własnoręcznie animowane pliki `.gif` są rozbijane na sekwencje klatek (`pygame.Surface` z przezroczystością `.convert_alpha()`) pogrupowane według akcji:
   * `idle` – zapętlona animacja bezczynności (stanie w miejscu),
   * `walk` – zapętlona animacja chodzenia/biegu po kolejnych heksach ścieżki,
   * `attack` – jednorazowa animacja wyprowadzenia ciosu/strzału (po zakończeniu wraca do `idle`),
   * `hurt` / `death` – reakcja na otrzymane obrażenia oraz animacja pokonania.
2. **Wyzwalanie stanów animacji:**
   * Rozpoczęcie ruchu po ścieżce heksów zmienia stan sprite'a na `walk` i przesuwa jednostkę płynnie między środkami heksów z wykorzystaniem delty czasu (`dt`).
   * Wywołanie akcji ataku przełącza sprite na `attack` (z odbiciem lustrzanym `pygame.transform.flip` w zależności od pozycji celu po lewej lub prawej stronie).
   * W klatce kulminacyjnej animacji ataku rozstrzygany jest rzut D&D i aplikowane są obrażenia.

---

## 5. Przepływ ekranów (`pygame` State Machine)

1. **Ekran startowy (`MAIN_MENU`)** – tytuł gry oraz przyciski **Nowa gra** i **Wczytaj grę**.
2. **Ekran tworzenia/wyboru postaci (`CHAR_SELECT`)** – 3 karty klas (**Rycerz**, **Łotrzyk**, **Mag**) w ramkach z awatarem, 6 statystykami + modyfikatorami, bronią i zbroją (KP). Zatwierdzenie zapisuje profil i przenosi do wyboru lochu.
3. **Ekran wczytywania gry (`LOAD_GAME`)** – lista zapisanych postaci gracza z pliku `saves.json`; wybór profilu przenosi bezpośrednio do wyboru lochu.
4. **Ekran wyboru lochu i poziomu trudności (`DUNGEON_SELECT`)** – wybór 1 z 3 lochów oraz poziomu trudności (**Łatwy**, **Średni**, **Trudny**).
5. **Ekran walki taktycznej (`COMBAT`)** – arena heksagonalna z animowanymi sprite'ami, kolejką inicjatywy i dziennikiem rzutów D&D. Po wygranej przyznaje stałe PD oraz losuje 1 nagrodę z puli lochu.

---

## 6. Poziomy trudności i struktura fal przeciwników

* **Poziom Łatwy (łącznie 6 przeciwników):**
  * `3` wojowników (walka wręcz, wyższe KP)
  * `2` rangerów (atak dystansowy z łuku)
  * `1` mag (ataki magiczne)
* **Poziom Średni (łącznie 10 przeciwników):**
  * `5` wojowników
  * `3` rangerów
  * `2` magów
* **Poziom Trudny (system 2 fal):**
  * **Fala 1:** skład jak na poziomie **łatwym** (`3` wojowników, `2` rangerów, `1` mag).
  * **Fala 2:** bezpośrednio po pokonaniu pierwszej fali na planszy odradza się **fala trudna** (`5` wojowników, `3` rangerów, `2` magów ze wzmocnionymi statystykami/KP).

---

## 7. Lochy, przeciwnicy i system nagród

Po ukończeniu lochu gracz otrzymuje **Punkty Doświadczenia (PD) na sztywno** oraz **1 losowy przedmiot** (broń lub zbroję) z puli tematycznej danego lochu.

| Nazwa lochu | Przeciwnicy (role: wojownik / ranger / mag) | PD na sztywno (Łatwy / Średni / Trudny) | Losowana pula nagród (1 przedmiot po ukończeniu) |
| :--- | :--- | :--- | :--- |
| **Krypta sułtana** | **Pustynny trup** (woj), **Szkielet nomad** (ranger, łuk), **Zaklinacz dżinów** (mag) | `100` / `180` / `320` PD | *Bułat sułtana* (`2k5`), *Pustynny łuk* (`1k10`), *Różdżka dżina* (`1k6`), *Skórzana zbroja nomady* (`+2` KP), *Jedwabna szata zaklinacza* (`+1` KP) |
| **Królewskie lochy** | **Szkielet wojownik** (woj), **Szkielet łucznik** (ranger), **Szkielet mag** (mag) | `150` / `260` / `450` PD | *Miecz królewskiej gwardii* (`1k8`), *Łuk refleksyjny strażnika* (`1k8`), *Różdżka dworskiego maga* (`1k6`), *Napierśnik strażnika* (`+3` KP), *Płaszcz zwiadowcy* (`+2` KP) |
| **Nordycki hram** | **Draugr wikinga** (woj), **Draugr myśliwy** (ranger), **Draugr szamanki** (mag) | `220` / `380` / `650` PD | *Topór jarla* (`2k6`), *Łuk mroźnego myśliwego* (`1k10`), *Runiczna różdżka szamanki* (`2k4`), *Kolczuga jarla* (`+4` KP), *Futro z draugra* (`+2` KP) |

---

## 8. Sugerowana struktura plików projektu w Pythonie

```text
projekt_rpg/
├── main.py             # Główna pętla gry (60 FPS), obsługa zdarzeń i maszyna stanów ekranów
├── hex_grid.py         # Matematyka siatki heksagonalnej, współrzędne cube, algorytm ścieżek BFS
├── combat.py           # Logika tur, kolejka inicjatywy, rzuty D&D (1k20 vs KP, krytyki ze Sprytu)
├── animator.py         # Wczytywanie klatek z GIF-ów, stany animacji (idle, walk, attack) i flip
├── models.py           # Klasy danych: Character, Enemy, Weapon, Armor, Dungeon
├── storage.py          # Zapis i odczyt stanu postaci oraz ekwipunku w saves.json
├── saves.json          # Lokalna baza zapisanych postaci gracza
└── assets/
    ├── sprites/        # Animacje jednostek (np. knight/idle.gif, knight/walk.gif, knight/attack.gif)
    ├── avatars/        # Portrety klas na ekran wyboru postaci
    └── fonts/          # Czcionki .ttf
```
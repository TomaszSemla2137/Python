# Kompletny słownik elementów kodu, typów i metod (Python + `pygame`)

Niniejszy dokument zawiera szczegółowy wykaz wszystkich konstrukcji języka Python, typów danych, instrukcji sterujących oraz funkcji bibliotecznych (`pygame`, `random`, `math`, `json`, `collections`, `PIL`) używanych w projekcie gry RPG na siatce heksagonalnej.

---

## 1. Podstawowe typy danych, zmienne i operatory w Pythonie

| Element / Zapis w kodzie | Kategoria | Szczegółowe wyjaśnienie działania | Przykład użycia w naszej grze |
| :--- | :--- | :--- | :--- |
| `hp = 20` | Zmienna typu `int` (liczba całkowita) | Utworzenie zmiennej o nazwie `hp` i przypisanie do niej liczby całkowitej `20`. | Przechowywanie punktów życia, współrzędnych heksa (`col = 1`), obrażeń, PD. |
| `dt = 0.016` | Zmienna typu `float` (liczba zmiennoprzecinkowa) | Przypisanie liczby z ułamkiem dziesiętnym (czas trwania jednej klatki w sekundach). | Płynne przesuwanie animowanego sprite'a między heksami niezależnie od FPS. |
| `name = "Rycerz"` | Zmienna typu `str` (łańcuch znaków / tekst) | Przypisanie ciągu znaków ujętego w cudzysłów. | Nazwy klas, nazwy lochów, klucze stanów animacji (`"idle"`, `"walk"`). |
| `is_alive = True` | Zmienna typu `bool` (wartość logiczna) | Przyjmuje wyłącznie wartość `True` (prawda) lub `False` (fałsz). | Flaga działania pętli gry (`running = True`), sprawdzanie czy jednostka żyje. |
| `target = None` | Wartość pusta `NoneType` | Oznacza brak przypisanej wartości lub pusty obiekt. | Brak wybranego celu ataku na początku tury (`selected_target = None`). |
| `stats = {"Siła": 12}` | Słownik `dict` (klucz: wartość) | Kolekcja przechowująca pary klucz–wartość umożliwiająca szybki odczyt po nazwie. | Przechowywanie 6 statystyk postaci (`stats["Siła"]`) oraz słownika animacji. |
| `frames = [img1, img2]` | Lista `list` (uporządkowana kolekcja) | Modyfikowalna lista elementów indeksowana od zera (`frames[0]`). | Lista klatek animacji z pliku GIF, kolejka inicjatywy jednostek, ścieżka ruchu. |
| `pos = (3, 5)` | Krotka `tuple` (niezmienna lista) | Uporządkowana para lub trójka wartości, której nie można zmienić po utworzeniu. | Współrzędne heksa `(col, row)`, kolory RGB `(255, 215, 0)`, wymiary okna `(1280, 720)`. |
| `visited = set()` | Zbiór `set` (unikalne elementy) | Kolekcja przechowująca wyłącznie niepowtarzające się wartości z błyskawicznym sprawdzaniem przynależności. | Zapamiętywanie odwiedzonych heksów w algorytmie szukania ścieżki BFS. |
| `//` oraz `%` | Dzielenie całkowite i reszta z dzielenia | `a // b` zwraca część całkowitą dzielenia; `a % b` zwraca resztę (modulo). | Obliczanie modyfikatora D&D: `(stat - 10) // 2` oraz parzystości wiersza `row % 2`. |
| `f"KP: {ac}"` | Formatowany ciąg znaków (*f-string*) | Wstawia wartość zmiennej bezpośrednio wewnątrz tekstu w nawiasach klamrowych `{}`. | Generowanie napisów na ekranie, np. `f"Obrażenia: {dmg}"`. |

---

## 2. Instrukcje sterujące, funkcje i programowanie obiektowe (OOP)

| Element / Zapis w kodzie | Kategoria | Szczegółowe wyjaśnienie działania | Przykład użycia w naszej grze |
| :--- | :--- | :--- | :--- |
| `if / elif / else` | Instrukcja warunkowa | Wykonuje blok kodu tylko wtedy, gdy podany warunek logiczny jest spełniony. | Sprawdzanie aktualnego ekranu (`if state == "MAIN_MENU":`) lub trafienia (`if rzut >= kp:`). |
| `while running:` | Pętla warunkowa `while` | Powtarza blok kodu dopóki warunek pozostaje prawdziwy (`True`). | Główna pętla gry (60 klatek na sekundę) oraz pętla przeszukiwania kolejki BFS. |
| `for unit in units:` | Pętla iteracyjna `for` | Przechodzi kolejno przez każdy element listy, słownika lub zakresu `range()`. | Rysowanie wszystkich jednostek na siatce, rzucanie `X` kośćmi w pętli `for _ in range(X):`. |
| `def roll_dice(x, y):` | Definicja funkcji | Wydzielony, wielokrotnego użytku blok kodu przyjmujący parametry i zwracający wynik (`return`). | Funkcja obliczająca rzut kośćmi, funkcja przeliczająca piksele na współrzędne heksa. |
| `class Character:` | Definicja klasy (szablon obiektu) | Łączy dane (atrybuty) i zachowania (metody) w jeden spójny byt. | Klasy `Character`, `Enemy`, `Weapon`, `Armor`, `HexGrid`, `SpriteAnimator`. |
| `def __init__(self, ...):` | Konstruktor klasy | Specjalna metoda uruchamiana automatycznie podczas tworzenia nowego obiektu klasy. | Nadawanie nowej postaci imienia, wylosowanych statystyk i broni startowej. |
| `self.hp = 20` | Atrybut instancji (`self`) | Odwołanie do zmiennej należącej do konkretnego egzemplarza (obiektu) danej klasy. | Każda jednostka na planszy ma własne `self.hp`, `self.col`, `self.row` i `self.animator`. |

---

## 3. Standardowe moduły Pythona (`random`, `math`, `json`, `collections`)

| Funkcja / Metoda | Moduł | Szczegółowe wyjaśnienie działania | Zastosowanie w projekcie |
| :--- | :--- | :--- | :--- |
| `random.randint(a, b)` | `random` | Losuje liczbę całkowitą z przedziału obustronnie domkniętego od `a` do `b`. | Rzut kością `random.randint(1, 20)` oraz losowanie 2 cech klasowych `random.randint(10, 14)`. |
| `random.choice(lista)` | `random` | Wybiera jeden losowy element z podanej listy. | Losowanie 1 nagrody (broni lub zbroi) z puli po ukończeniu lochu. |
| `math.sqrt(x)` | `math` | Oblicza pierwiastek kwadratowy z liczby `x`. | Wyznaczanie szerokości heksa (`math.sqrt(3) * radius`) na ekranie. |
| `math.cos(rad)` / `math.sin(rad)` | `math` | Oblicza cosinus i sinus kąta podanego w radianach. | Wyznaczanie współrzędnych 6 wierzchołków sześciokąta do narysowania na ekranie. |
| `math.hypot(dx, dy)` | `math` | Oblicza odległość euklidesową $\sqrt{dx^2 + dy^2}$ między dwoma punktami. | Sprawdzanie, w środek którego heksa kliknął gracz kursorem myszy. |
| `json.dump(data, file)` | `json` | Zapisuje słownik/listę Pythona do pliku tekstowego w formacie JSON. | Zapisywanie utworzonych postaci, ich PD i zdobytego ekwipunku w `saves.json`. |
| `json.load(file)` | `json` | Odczytuje plik JSON i zamienia go z powrotem na słowniki i listy Pythona. | Wczytywanie listy zapisanych postaci na ekranie **Wczytaj grę**. |
| `collections.deque()` | `collections` | Dwustronna kolejka z szybkim pobieraniem pierwszego elementu (`popleft()`). | Kolejka pól do odwiedzenia w algorytmie wyznaczania zasięgu ruchu (BFS). |

---

## 4. Biblioteka `pygame` oraz `Pillow` (`PIL`) — grafika, animacje i sterowanie

| Funkcja / Metoda | Moduł / Obiekt | Szczegółowe wyjaśnienie działania | Zastosowanie w projekcie |
| :--- | :--- | :--- | :--- |
| `pygame.init()` | `pygame` | Inicjalizuje wszystkie moduły biblioteki `pygame` (ekran, czcionki, dźwięk). | Wywoływane raz na samym początku uruchomienia `main.py`. |
| `pygame.display.set_mode((w, h))` | `pygame.display` | Tworzy główne okno gry o zadanej szerokości i wysokości w pikselach i zwraca główną powierzchnię (`screen`). | Utworzenie okna gry np. `1280x720`. |
| `pygame.time.Clock()` | `pygame.time` | Tworzy obiekt zegara kontrolującego płynność działania gry. | Ograniczenie pętli do 60 FPS (`clock.tick(60)`) i pomiar czasu klatki (`dt`). |
| `pygame.event.get()` | `pygame.event` | Pobiera listę wszystkich zdarzeń (kliknięcia myszą, klawiatura, zamknięcie okna) od ostatniej klatki. | Obsługa kliknięć w przyciski menu, karty postaci oraz heksy na planszy. |
| `event.type == pygame.QUIT` | `pygame.event` | Zdarzenie wywoływane po kliknięciu przycisku „X” (zamknięcie okna). | Bezpieczne zakończenie pętli głównej (`running = False`). |
| `event.type == pygame.MOUSEBUTTONDOWN` | `pygame.event` | Zdarzenie naciśnięcia przycisku myszy (`event.pos` zawiera współrzędne `(x, y)` kliknięcia). | Wybór klasy, kliknięcie w heks ruchu lub wroga do ataku. |
| `pygame.Rect(x, y, w, h)` | `pygame.Rect` | Obiekt prostokąta przechowujący pozycję i wymiary elementu UI; posiada metodę `.collidepoint(pos)`. | Rysowanie ramek kart postaci, przycisków i sprawdzanie, czy gracz w nie kliknął. |
| `pygame.draw.polygon(surf, col, pts, w)` | `pygame.draw` | Rysuje wielokąt na podstawie listy wierzchołków `pts` (wypełniony jeśli `w=0` lub obrys o grubości `w`). | Rysowanie pojedynczych pól heksagonalnych na arenie walki. |
| `pygame.draw.rect(surf, col, rect, w)` | `pygame.draw` | Rysuje prostokąt na ekranie. | Rysowanie ramek statystyk, pasków HP jednostek oraz przycisków interfejsu. |
| `pygame.font.Font(path, size)` | `pygame.font` | Wczytuje czcionkę `.ttf` w podanym rozmiarze. | Renderowanie tekstów statystyk, modyfikatorów D&D i logów z rzutów kośćmi. |
| `font.render(text, True, color)` | `Font` | Zamienia napis tekstowy na obrazek (`Surface`), który można wyświetlić na ekranie. | Tworzenie etykiet np. `"Siła: 14 (+2)"`. |
| `screen.blit(surface, (x, y))` | `Surface` | Kopiuje (rysuje) jeden obrazek (klatkę sprite'a, tekst, tło) na główny ekran gry w punkcie `(x, y)`. | Wyświetlanie animowanych klatek rycerza, potworów, tła lochu i tekstów. |
| `pygame.transform.flip(surf, True, False)` | `pygame.transform` | Odbija obrazek w poziomie (lustrzanie) lub w pionie. | Odwracanie animacji jednostki w lewo lub w prawo w zależności od pozycji celu. |
| `pygame.display.flip()` | `pygame.display` | Odświeża cały ekran, wyświetlając wszystko, co zostało narysowane w bieżącej klatce pętli. | Wywoływane jako ostatnia instrukcja na końcu każdej iteracji pętli głównej. |
| `Image.open("walk.gif")` | `PIL.Image` (*Pillow*) | Otwiera animowany plik `.gif` i pozwala przejść przez wszystkie jego klatki (`seek(i)`). | Rozbicie Twoich własnych plików `.gif` na listę osobnych klatek `pygame.Surface`. |
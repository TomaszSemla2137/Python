#   Podział odpowiedzialności dla poszczególnych klas w wypisywaniu i formatowaniu specyfikacji
## 1. Klasa formatowania danych z `Json` do `Markdown`
### A: zastosowanie metody, biblioteki i opisy syntaxu
#### -Biblioteka:

`typing` -biblioteka pozwalająca na definiowanie przez użytkownika typu zmiennych, nie jest to konieczne gdyż pythob sam dopasowuje rodzaj zmiennej do wpisywanych danych ale w przypadku naszego programu przydałoby się zdefiniować na sztywno pewne dane

`Any` -oznacza że zmienna może przyjąc dowolny typ (używamy tego do surowych danych, gdyż program nie przewidzi z góry czy dany słownik jest pojedyńczą informacją jak ilość rdzeni proceosra czy słownikiem wielu danych jak np. 4 różne kości ramu, każda jako osobny pod-słownik w słowniku)

`Callable[[Any], str]` oznacza przekazywanie (jak przekazywanie wartości do wskaźników do funkcji w C i C++) przekazuje dowolny argument ale zwraca go jako tekst `str`

#### -klasa bazowa i jej opis

`dekoratory metod wewnętrznych`
nasza klasa nie przechowuje żadnych danych więc nie ma sensu pisania konsturktora `__init__` więc używamy metod  które przyjmą pewne argumenty i przerobią nam je w taki sposób abyśmy mogli po prostu używać ich jako pewnego rodzaju kreaotra, zbioru funkcji, np. zaokrąglanie wyników liczbowych do 2 cyfry po przecinku, do tego klasa nie potrzebuje konstruktora obiektu oraz nie potrzebuje zaciągania danych z obiektu bo on po prostu nie istnieje


`@staticmethod`-zwykła metoda statyczna robiąca w praktyce u nas za zwykłą funkcję np:
`normalize_records` pakuję słownik pojedyńcze w listy słowników żeby móc je odczytywać po równo z każdej strony czy przekazywany jest słwonik z jednym z 1 rekordem czy 4-5 reordami

`@classmethod`-metoda klasy, przyjmuje jako argument referencję do swojej własnej klasy, dzięki czemu wewnątrz metody klasy jak np. `render_table` można wywołać inną metodę z tej klasy jak opisana powyżej `normalize_records`
pisząc wewnątrz niej coś takiego jak:

`cls` jest to odwołonie się do własnej klasy

Więc wewnątrz `render_table(cls, ...):` możemy zawrzeć normalizację przez odowłanie się do
`cls.normalize_records`

#### -wykorzystane metody nieelementarne



Refleksja i dynamiczna kontrola typów, u nas jako funkcja `isinstance(obiekt, typ_lub_krotka_typow):` wbudowany mechanizm do sprawdzania czy wywołany obiekt jest instancją wskazanej klasy, służy do odróżniania pojedyńczego słownika od listy, rozwiązując niespójności układu danych generowanych przez PowerShella, a metodach przeliczeniowych sprawdza typ danych odróżniając je na liczbowe i inne przeważnie wartości puste `none/null`

Wstrzykiwanie funkcji niższych rzędów do metod wyższych rzędów (chierarchia funkcyjna)

Pozwala to na wrzucenie np. fukcji przeliczeniowej do metody `render_table` bez jej wywoływania, by zadziałała dopiero na inne dane dodane do tej metody później

Wyrażenia `lambda` funkcja anonimowa, jednowierszowa bez nazwy, tworzy się w miejscu użycia, używamy jej do szybkiego zaokrąglania wyniku czasowego i dopisania na końcu "s", za proste na pełnoprawną funkcję ale niewygodne do wykonania osobno dla każdego elementu przeliczeniowo czasowego
##### -słowniczek zmiennych
w tej klasie jako klasie bezstanowej nie mamy zmiennych trwałych które przewijały by się do samego końca a są to jedynie pomocnicze zmienne zakresowe i znikające bo skończeniu ich wykorzystywania
<<<<<<< HEAD

=======
## B:słowniczek zmiennych skąd pochodzą i czemu mają służyć 
>>>>>>> fb51d13bd01f4042a4210a4dd942fad0a0b163ed
### zmienne zewnętrzne, importowane z plików JSON
| nazwa zmiennej | Co przechowuje|
|---|---|
|zmienne wejściowe|zmienne które są przekazywane do funckji z klas przekazywane z pliku JSON|
| raw_data  |Wycięte dane z jsona do przetworzenia, może to być jeszcze pojedyńczy słownik `dict`lub zaimportowana lista słowników `list[dict]`bądź też wartość pusta `none`   |
|  value | przowuje wartość liczbową, tutaj pamięć w bajtach która później podlega przeliczeniu na gigabajty  |
|   cls| przechowuje referencję (wskaźnik do tej samej klasy w jakiej pracuje dana funkcja)  |
| colums  | (w render_table) przechowuje słownik mapujący nazwy kluczy json-a na polskie nagłówki kolumn w tabeli markdownm np. `capacity`  |
|  transformers|  przepisuje opcjonalne wartości formatowane przez funkcję przeliczającą MB na GB |
###  Zmienne robocze wewnętrzne   zmienne wykorzystywane wewnętrzenie, nie mają zastosowania poza klasą
| nazwa zmiennej | Co przechowuje|
|---|---|
| records  |  przechowuje ujednoliconą listę słowników list[dict] po której można bezpiecznie iterować pętlą |
<<<<<<< HEAD
| header_row  |  przechowuje gotowy ciąg tekstowy pierwsze wiersza tabeli markdown zawierający nazwy nagłówków oddzielone znaczkami `|` |
|  separator_row |   |
|  table_lines |   |
|  record |   |
|  cells |   |
|  json_key |   |
| raw_val  |   |
|  formatted_val |   |
=======
| header_row  |  przechowuje gotowy ciąg tekstowy pierwsze wiersza tabeli markdown zawierający nazwy nagłówków oddzielone znaczkami `pionowej linii` |
|  separator_row | przechowuje schemat który wymusza na parserze Markdown wygenerowanie struktury tabeli `:---`  |
|  table_lines | lista ciągów znakowych `list[str]` która działa jak bufor gromadzący po kolei wszystkie wiersze budowanej tabeli, nagłówki, sepratary i kolejne wiersze tabeli  |
|  record | przechowuje jeden słownik reprezentujący dany obiekt/podzespół, jako zmienna sterująca pętlą |
|  cells |  tymczasowa lista ciągów znakowych tworzona na nowo dla każdego wiersza, gromadząca sformtowane wartości poszczególnych kolumn przed ich sklejeniem w wiersz |
|  json_key |  zmienna sterująca pętlą `for` przechowuje nazwę aktualnie sprawdzanego klucza ze słownika `collumns` |
| raw_val  |  przechowuje surową wartość wyciągniętą z słownika record dla bieżącego json_key |
|  formatted_val |  przechowuje przetworzoną wartość gotową do wrzucienia do komórki (`cells`) |
>>>>>>> fb51d13bd01f4042a4210a4dd942fad0a0b163ed




<<<<<<< HEAD





Konstruktor `__init__(self...)` uruchamia się automatycznie w momencie tworzenie nowej instancji obiektu, czyli wygenerowania raportu, pełny raport jest tutaj obiektem wygenerowanym przez funkcje wywoływane przez konstruktor z klasy


Metody prywatne, to metody zdefiniowane pojedyńczym podkreśleniem np. `_load_json` , jest to metoda enkapsulacji, ukrywania danych przed niepożądanymi modyfikacjami i wywołaniami, u nas ono oddziela mechanizmy otwierania pliku i wyciągania z niego danych do ich formatowania i generowania
=======
## 2. Klasa generowania danych do pliku MarkDown

klasa pierwsza sfortmatowała nam wszystkie dane do ładnego i spójnego układu a druga klasa zajmie się inicjalizacją i przelaniem tych zebranych i usystematyzowanych danych na plik raportu w formacie MarkDown

### A: zastosowanie metody, biblioteki i opisy syntaxu
#### -Biblioteka

`json`-wyciągnięcie danych z pliku tekstowego json do nadywnego słownika Pythona (`json.load`)

`pathlib`-klasa `path` obiektowe zarządzanie ścieżkami plików, sprawdzanie instnienia pliku `.exists()` oraz zapis pliku `.write_text()`

`datetime`-pobranie aktualnej daty i godziny z zegara systemowego (`datetime.now().strftime(...)`) do nagłówka raportu

`formatter`-import klasy `MarkdownFormatter` w celu delegowania jej zadania budowy tabel (to jest klasa z 1 zadania, ta klasa ma wyciągnąć dane z Jsona, wrzucić je do 1 klasy i wygenerować według tego co ona wypracuje gotowy plik raportu)

#### -klasa bazowa i jej opis

`self.json.path` obiekt path przechowujący ścieżkę do źródłowego pliku specyfyikacja.json

`self.data` -główny słownik zawierający całą strukturę wczytanych danych diagnystycznych z powershella

`__init__(self, json_path)`-Konstruktor obiektu, zapisuje ścieżkę oraz uruchamia metodę _load_json() aby wypełnić self.data

(metoda prywatna, w pythonie "`private` metoda "=="`_`metoda")

`_load_json(self)`-sprawdza czy plik `json` istnieje jeśli istnieje otwiera go w menedżerze kontekstu `with open(...)` kodowaniem `utf-8-sig` i parsuje do słownika

`extract_ip(ipv4_obj)`-zwyczajny, prosty parser do odcięcia frazy IPv4Address z powershella

`build_full_markdown(self)`-głowny generator treści raportu, dla każdej sekcji wywołuje `MarkDownFormatter.render_table(...)` a na końcu skleja wszystko w 1 długi string `"\n".join(section)`

`save_to_file(self, output_path)`-wywołuje self.build_full_markdown() i zapisuje wynikowy tekst bezpośrednio na dysk do pliku `.md` z kodowaniem `utf-8`

## B: Słowniczek zmiennych
### Zmienne zewnętrzne (zaimportowane do klasy jako argumenty)
|Nazwa zmiennej|co przechowuje|
|---|---|
|`json_path`||
|`ipv4_obj`||
|`output_path`||
### zmienne obietkowe-dostępne dopóki obiekt instnieje
|Nazwa zmiennej|co przechowuje|
|---|---|
|`self.json_path`|przechowuje lokalizację pliku źródłowego|
|`self.data`|główny słownik, przechowujący całą strukturę wczytanych i sprasowanych danych diagnostycznych z JSON'a|

### zmienne wewnętrzne (operujące wewnątrz klasy stworzone tu i wykorzystywane tu)
|Nazwa zmiennej|co przechowuje|
|---|---|
|`file`|odwołanie do aktualnie otwartego pliku strumienia przekazywany przez funkcję `json.load(file)`|
|`timestamp`|przechowuje sformatowany ciąg tekstowy z aktualną datą i godziną|
|`sections`|lista ciągów znakoów pełniących rolę bufora całego dokumenta gromadzi kolejno główny tytuł, nagłówki,oraz gotowe tabele zwrócone przez `MarkdownFormatter.render_table(...)`|
|`val`|lokalny parametr funkcji anonimowej przechowujący surową awartość czasu procesora, przekazaną do zaokrąglenia i dopisania jednostki " s"|
|`content`|przechowuje gotowy ciąg teksowy markdown gotowy do wklejenia i zapisania w pliku raport.md|
>>>>>>> fb51d13bd01f4042a4210a4dd942fad0a0b163ed

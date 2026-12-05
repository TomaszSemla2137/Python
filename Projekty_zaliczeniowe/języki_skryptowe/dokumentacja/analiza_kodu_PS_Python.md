# analiza skryptów
## Słowniczek pythona:
### MAIN
|Metoda w formie oryginalnej|Metoda w formie ogólnej|Wytłumaczenie|
|:---|---|---:|
|import subprocess|N|importuje bibliotekę podprocesów która pozwala programowi na wykonywanie skryptów, w tym przypadku skryyptu zawartego w pliku specyfikacja.ps1 czyli skryptu wpisującego do Jsona specyfikację komputera|
|from pathlib import path|from biblioteka/klasa import klasa/metoda|Pozwala zaimportować jedną wbraną metodę/klasę z bilioteki, w tym przyypadku interesuje nas klasa path z biblioteki pathlib która pozwala w cywilizowany sposób obsługiwać ścieżki i pliki, zamiast barbarzyńskich operacji na stringach|
|from report import SyystemDiagnosticReport|N|Tutaj importujemmetodę z klasy report, w tym przypadku wywułuje klasę która odpowiada za strukturę i sformatowanie danych z raportu|
|def main()->none|N|w Pythonie main nie jest słowem kluczowym jakim nie można nazwać funkcji, dlatego główna funkcja która wywołuje funkcję może nosić taką nazwę, a "-> none" oznacza tyle że ona nic nie zwraca, jak funckja typu void, nie ma ona returna|
|base_dir=path(__ file __).parent|N|przypisanie do zmiennej base_dir aktualnej ścieżki dzięki wykorzystanie klasy __ file __ z bilbioteki pathlib|
|ps_script=base_dir / "specfikacja.ps1" |nazwa_zmiennej=base_dir /"nazwa pliku"|przypisuje plik, w tym przypadku skrypt do konktretnej ścieżki, po to aby wgodniej się nim posługiwać jako zmienną, jest to właśnie metoda z biblioteki pathlib|
|subprocess.run([..., str(ps_script)]...)|subprocess.run(argumenty flag, str(ścieżka_pliku_z_skryptem))|nadaje odpowiednie flagi, np, odpowiednie uprawnienia skryptowi aby system nam go nie odrzucił, następnie podaje ścieżkę pliku z skryptem jaki chcemy uruchomić|
|check=True|N|sprawdza czy skrypt się uruchomił i czy nie wyrzucił nam jakiegoś błędu, jeśli działa to kod idzie dalej|
||||
||||
||||
||||
||||

### FORMATTER
|Metoda w formie oryginalnej|Metoda w formie ogólnej|Wytłumaczenie|
|:---|---|---:|
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||

### REPORT
|Metoda w formie oryginalnej|Metoda w formie ogólnej|Wytłumaczenie|
|:---|---|---:|
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||
## Słowniczek Skryptu PowerShella:
|Metoda w formie oryginalnej|Metoda w formie ogólnej|Wytłumaczenie|
|:---|---|---:|
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||
||||


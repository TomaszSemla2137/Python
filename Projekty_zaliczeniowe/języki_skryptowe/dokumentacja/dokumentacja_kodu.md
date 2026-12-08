# Etap 1:
## Formatter.py

Improtowana biblioteka typing pozwala na definiowanie odgórnie typów, pozwala to na wymuszenie danego typu

---
W klasie MarkdownFormatter mamy kilka funkcji z statycznych metod:

funkcja `normalize` przyjmuje jako argument surowe dane i zwraca je w spostaci listy słowników, jeśli dane są pusta zwraca lustą listę, a jeśli surowe dane są już przetworzone i są w postaci listy słowników to zostawia je takimi jakimi są

funkcja `format_bytes_to_mb` przyjmuje wartość a zwraca stringa, sprawdza czy nie jest ona zerowa, a jeśli jest liczbą to dziela to przez 1024 bo tyle bajtów mieści się w 1 megabajcie, i zwraca tą wartość w stringu z dopiskiem "MB"

funkcja `render_table` przyjmuje jako argument
własną klasę, słowniki z danymi, i formatuje je do schematu tabeli

## Main.py

## Providers.py

## Report.py

# importuje do kodu bibliotekę podprocesów która pozwala mojemu programowi na komunikację z np. Powershellem
import subprocess
# Importuje klasę Path z wbudowanej biblioteki pathlib do nowoczesnej obsługi ścieżek plików i katalogów (zamiast operacji na zwykłych stringach)
from pathlib import Path 
#importuje klasę SystemDiagnosticReport z własnej klasy report do pobierania struktury pliku jaki będzie później generowany
from report import SystemDiagnosticReport

import tkinter as tk
from tkinter import messagebox

# funkcja główna uruchamiająca skrypty z adnotacją że nie ma zwracać żadnej wartości (void tutaj none)
def sys_report() -> None: 
# Ustalenie ścieżek względem katalogu, w którym znajduje się main.py
    base_dir = Path(__file__).parent
#tworzy ścieżki i zapisuje je pod odpowiednimi zmiennymi
    ps_script = base_dir / "specyfikacja.ps1"
    json_file = base_dir / "specyfikacja.json"
    md_file = base_dir / "raport_systemowy.md" 

# 1. Wywołanie skryptu PowerShell
#sprawdza czy istnienie plik pod wskazaną ścieżką (pamiętajmy że ps_script to tylko zmienna przypisana przez nas do ścieżki skryptu)
    if ps_script.exists():
        print("Zbieranie danych diagnostycznych przez PowerShell...") #
#Uruchamia to nowy proces zewnętrzny, metoda z improtowanej biblioteki, i czeka aż on się zakończy, do tego czasu program jest "zamrożonyy"
        subprocess.run(
#ciąg który nadaje powłoce odpowiednie flagi aby nie wyrzuciło nam w windowsie alertu bezpieczeństwa, a następnie by uruchomiło odpowiedni plik str(...)
            ["powershell", "-ExecutionPolicy", "Bypass", "-File", str(ps_script)], #
# sprawdza czy skrypt się wykonuje bez wyrzucania błędów
            check=True 
        ) 
# 2. Inicjalizacja obiektu raportu i wygenerowanie pliku Markdown
#Inicjalizowanie klasy poprzez instancje i wywołanie konstruktora z argumentem jakim jest ścieżka raportu w json
    raport = SystemDiagnosticReport(json_file)
#wywołanie metody która zapisuje zgromadzone do pliku MD
    raport.save_to_file(md_file)
    print(f"Raport wygenerowany pomyślnie: {md_file}")
root = tk.Tk()
root.title("Narzędzie diagnostyczne PowerShell")
root.geometry("400x200")
def raport_systemowy():
    sys_report()
    messagebox.showinfo("Sukces", "Raport systemowy został wygenerowany pomyślnie.")
button = tk.Button(root, text="Generuj raport systemowy", command=raport_systemowy)
button.pack(pady=20)

#idiom sprawdzający czy program może ruszyć, podczas uruchamiania zmienia name na main, wychodzi true i program rusza w świat
if __name__ == "__main__":
#    # Wywołuje główną funkcję sterującą całym procesem diagnostyki
    root.mainloop()
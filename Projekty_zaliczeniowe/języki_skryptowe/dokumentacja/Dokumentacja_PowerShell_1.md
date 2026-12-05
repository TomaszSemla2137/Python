# PowerShell
  ## 1. Diagonostyka
   ### A: Na co pozwala mi powershell?
   
-Informacje o systemie (jego wersja, jądro i kofniguracji):

`Get-CimInstance -ClassName Win32_OperatingSystem | Select-Object Caption, Version, BuildNumber, OSArchitecture, LastBootUpTime`

-Procesor (liczba rdzeni, wątków, taktowanie bazowe oraz Cache):

`Get-CimInstance -ClassName Win32_Processor | Sekect-Object Name, NumberOfCores, NumberOfLogicalProcessors, MaxClockSpeed, L2CacheSize, L3CacheSize`

-Ram (pojemonść, takotwanie, producent i numer seryjny modułu)

`Get-CimInstance -ClassName Win32_PhysicalMemory | Select-Object DeviceLocator, Capity, Speed, Manufacturer, PartNumber`

-Płyta główna

`Get-CimInstance -ClassName Win32_BaseBoard | Select-Object `

-Karta graficzna oraz monitory

`Get-CimInstance -ClassName Win32_VideoController | Select-Object `

-Dyski 

`Get-PhysicalDisk | Select-Object `

-Karty sieciowe

`Get-CimInstance -ClassName Win32_Battery | Select-Object `

-Adresacja IP, bramy domyślne oraz DNS

`Get-NetAdapter | Select-Object `

-Aktywne połączenia i otwarte porty

`Get-NetTCPConnection -State Established, Listen | Select-Object `

-Tablica Routingu i pamięć podręczna ARP

`Get-NetRouge`

`Get-NetNeighbor`

-Monitor zużycia zasobów

`Get-Process | Sort-Object WorkingSet -Descending | Select-Object -First 15 Name, CPU, WorkingSet`

-Usługi systemowe

`Get-Service | Select-Object Name, DisplayName, Status, StartType`

-Sterowniki

`Get-CimInstance -ClassName Win32_PnPSignedDriver | Select-Object DeviceName, DriverVersion, Manufacturer`

-Programy autostartu

`Get-CimInstance -ClassName Win32_StartupCommand | Select-Object Name, Command, Location`

  ###  B: implementacja w pliku "specyfikacja.ps1"

Aby zapisać dane do pliku odczytu którym operować będzie Węgorz(`Python`), musi najpierw przypisać do każdej zmiennej formułę zapisu jej jako atrybut zmiennej poprzed metodę 

`$zmienna="skrypt..."`


a następnie zapisanie jej do słownika w którym przechowamy masowo wszystkie dane czyli



a potem przekonwertowanie tego na plik Json którym pracować będzie nasz `gad` czyli konwersję na `Json` a następnie tego `json'a` zapisanie do ścieżki względnej z której odczytywać go będzie program w naszym przypadku plik `main.py`

`$jsonOutput |Out-File -FilePath` $sciezka `-Encoding UTF8`

Ścieżka dla uniwersalności programu podawana jest przez skrypt w powershellu jako względnia gdyż nie może bezwzględnie determinować nazw dysków, folderów, struktury użytkowników oraz ich nazw

`$sciezka=Join-Path -Path $PSScriptRoot -ChildPath "nazwa_pliku_do_zapisu.jon"`

# Dokumentacja techniczna: Moduł Windows (`WindowsProvider`) — Komendy PowerShell

## Etap 1: Audyt sprzętowo-systemowy (Zbieranie danych)

Zamiast przestarzałego `Get-WmiObject`, skrypt wykorzystuje nowoczesne i szybsze `Get-CimInstance` (CIM) oraz natywne cmdlety diagnostyczne. Każde polecenie zwraca ustrukturyzowany ciąg JSON (`ConvertTo-Json -Compress`), parsowany bezpośrednio w Pythonie przez `json.loads()`.

### 1. Informacje o systemie operacyjnym (OS)
* **Komenda:**
  ```powershell
  Get-CimInstance Win32_OperatingSystem | Select-Object Caption, Version, OSArchitecture, LastBootUpTime | ConvertTo-Json -Compress
  ```
* **Działanie:** Odpytuje klasę `Win32_OperatingSystem` o pełną nazwę edycji systemu, numer kompilacji (build), architekturę (np. 64-bit) oraz dokładny znacznik czasu ostatniego uruchomienia maszyny (służy w Pythonie do wyliczenia Uptime).

### 2. Procesor (CPU)
* **Komenda:**
  ```powershell
  Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors, MaxClockSpeed, LoadPercentage | ConvertTo-Json -Compress
  ```
* **Działanie:** Pobiera model fizyczny procesora, liczbę rdzeni fizycznych, liczbę wątków logicznych, bazowe maksymalne taktowanie (w MHz) oraz aktualne procentowe obciążenie CPU w momencie wywołania.

### 3. Pamięć operacyjna (RAM)
* **Komenda:**
  ```powershell
  Get-CimInstance Win32_OperatingSystem | Select-Object @{Name="TotalRAM_MB";Expression={[math]::Round($_.TotalVisibleMemorySize/1KB, 2)}}, @{Name="FreeRAM_MB";Expression={[math]::Round($_.FreePhysicalMemory/1KB, 2)}} | ConvertTo-Json -Compress
  ```
* **Działanie:** Pobiera całkowitą widoczną pamięć operacyjną oraz ilość aktualnie wolnej pamięci fizycznej (zwracane domyślnie w kilobajtach) i przelicza je w locie za pomocą właściwości wyliczanych (*Calculated Properties*) na megabajty (MB) z zaokrągleniem do 2 miejsc po przecinku.

### 4. Przestrzeń dyskowa i typ nośników (Storage)
* **Komenda (dyski fizyczne):**
  ```powershell
  Get-PhysicalDisk | Select-Object FriendlyName, MediaType, HealthStatus, @{Name="Size_GB";Expression={[math]::Round($_.Size/1GB, 2)}} | ConvertTo-Json -Compress
  ```
* **Komenda (partycje logiczne):**
  ```powershell
  Get-Volume | Where-Object {$_.DriveLetter -ne $null} | Select-Object DriveLetter, FileSystemLabel, FileSystem, @{Name="SizeRemaining_GB";Expression={[math]::Round($_.SizeRemaining/1GB, 2)}}, @{Name="Size_GB";Expression={[math]::Round($_.Size/1GB, 2)}} | ConvertTo-Json -Compress
  ```
* **Działanie:** Pierwsze polecenie identyfikuje fizyczne nośniki, ich stan zdrowia (SMART) oraz **typ nośnika** (`HDD` vs `SSD` — kluczowe dla Etapu 3). Drugie polecenie pobiera zamontowane litery dysków, system plików (NTFS/FAT32) oraz ilość wolnego miejsca.

### 5. Interfejsy sieciowe (Network)
* **Komenda:**
  ```powershell
  Get-NetAdapter | Where-Object {$_.Status -eq "Up"} | Select-Object Name, InterfaceDescription, LinkSpeed, MacAddress | ConvertTo-Json -Compress
  ```
* **Działanie:** Filtruje wyłącznie aktywne karty sieciowe (pomija wirtualne i wyłączone adaptery), zwracając ich nazwę systemową, model sprzętowy, wynegocjowaną przepustowość łącza (np. `1 Gbps`) oraz adres fizyczny MAC.

---

## Etap 2: Diagnostyka i metryki podczas testów obciążeniowych

W Etapie 2 główne obciążenie CPU/RAM generuje Python, natomiast PowerShell służy do odczytu niskopoziomowych liczników wydajności (*Performance Counters*), do których standardowa biblioteka Pythona nie ma bezpośredniego dostępu.

### 1. Odczyt aktualnego obciążenia i kolejki procesora
* **Komenda:**
  ```powershell
  Get-Counter '\Processor(_Total)\% Processor Time', '\System\Processor Queue Length' | Select-Object -ExpandProperty CounterSamples | Select-Object Path, CookedValue | ConvertTo-Json -Compress
  ```
* **Działanie:** Pobiera precyzyjne próbki bezpośrednio z podsystemu monitorowania wydajności Windows: rzeczywisty procentowy czas pracy wszystkich rdzeni oraz długość kolejki wątków oczekujących na przydział czasu procesora (wartość powyżej 2 na rdzeń oznacza wąskie gardło CPU).

### 2. Odczyt opóźnień operacji dyskowych (I/O Latency)
* **Komenda:**
  ```powershell
  Get-Counter '\PhysicalDisk(_Total)\Avg. Disk sec/Write', '\PhysicalDisk(_Total)\Avg. Disk sec/Read' | Select-Object -ExpandProperty CounterSamples | Select-Object Path, CookedValue | ConvertTo-Json -Compress
  ```
* **Działanie:** Mierzy średni czas (w sekundach) potrzebny na realizację pojedynczej operacji zapisu i odczytu na dysku fizycznym podczas testu obciążeniowego. W Pythonie wartość jest mnożona przez 1000 w celu uzyskania opóźnienia w milisekundach (`ms`) i porównywana z progiem `max_disk_write_latency_ms` z pliku `config.json`.

---

## Etap 3: Konserwacja i naprawa systemu (Wymagane uprawnienia Administratora)

Przed wywołaniem tych komend Python sprawdza uprawnienia procesu (`ctypes.windll.shell32.IsUserAnAdmin()`).

### 1. Inteligentna optymalizacja dysków (HDD vs SSD)
* **Komenda:**
  ```powershell
  $disk = Get-PhysicalDisk | Where-Object {$_.DeviceID -eq 0}; if ($disk.MediaType -eq 'SSD') { Optimize-Volume -DriveLetter C -ReTrim -Verbose } else { Optimize-Volume -DriveLetter C -Defrag -Verbose }
  ```
* **Działanie:** Sprawdza typ fizyczny głównego dysku systemowego (`MediaType`). Jeśli nośnik to dysk półprzewodnikowy (`SSD`), wymusza wysłanie polecenia `TRIM` (`-ReTrim`), które informuje kontroler dysku o nieużywanych blokach danych. Jeśli wykryty zostanie dysk talerzowy (`HDD`), uruchamia klasyczną defragmentację (`-Defrag`).

### 2. Czyszczenie pamięci podręcznej i plików tymczasowych
* **Komenda:**
  ```powershell
  $before = (Get-ChildItem $env:TEMP -Recurse -Force -ErrorAction SilentlyContinue | Measure-Object -Property Length -Sum).Sum; Remove-Item "$env:TEMP\*" -Recurse -Force -ErrorAction SilentlyContinue; $after = (Get-ChildItem $env:TEMP -Recurse -Force -ErrorAction SilentlyContinue | Measure-Object -Property Length -Sum).Sum; @{Freed_MB = [math]::Round(($before - $after)/1MB, 2)} | ConvertTo-Json -Compress
  ```
* **Działanie:** Rekurencyjnie sumuje rozmiar wszystkich plików w katalogu tymczasowym użytkownika (`%TEMP%`), usuwa pliki niebędące aktualnie w użyciu przez zablokowane procesy (flaga `-ErrorAction SilentlyContinue` zapobiega przerwaniu skryptu na plikach zablokowanych przez system), ponownie mierzy rozmiar katalogu i zwraca w JSON dokładną liczbę odzyskanych megabajtów.

### 3. Audyt dostępnych aktualizacji oprogramowania
* **Komenda:**
  ```powershell
  winget upgrade --include-unknown --accept-source-agreements | Out-String
  ```
* **Działanie:** Wywołuje wbudowany menedżer pakietów Windows (`winget`) w celu sprawdzenia listy zainstalowanych aplikacji, dla których dostępne są nowsze wersje w repozytoriach. Flaga `--accept-source-agreements` zapobiega zawieszeniu skryptu na interaktywnym pytaniu o akceptację licencji. Surowy tekst jest następnie parsowany wiersz po wierszu w Pythonie do struktury tabelarycznej.

---

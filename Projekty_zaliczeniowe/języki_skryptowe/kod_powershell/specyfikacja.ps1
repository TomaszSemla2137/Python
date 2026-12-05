#System
$sys=Get-CimInstance -ClassName Win32_OperatingSystem | Select-Object Caption, Version, BuildNumber, OSArchitecture, LastBootUpTime

#Prcoesor
$cpu=Get-CimInstance -ClassName Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors, MaxClockSpeed, L2CacheSize, L3CacheSize

#Ram
$ram=Get-CimInstance -ClassName Win32_PhysicalMemory | Select-Object DeviceLocator, Capacity, Speed, Manufacturer, PartNumber

#Płyta główna
$m_board=Get-CimInstance -ClassName Win32_BaseBoard | Select-Object Manufacturer, SerialNumber, Product, Version

#karta graficzna i monitory
$video=Get-CimInstance -ClassName Win32_VideoController | Select-Object Name, AdapterRAM, DriverVersion, VideoModeDescription

#Dyski
$disks=Get-PhysicalDisk | Select-Object FriendlyName, MediaType, Size, HealthStatus

#Karty sieciowe
$network=Get-NetAdapter | Select-Object Name, InterfaceDescription, Status, MacAddress, LinkSpeed 

#Adresacja IP, bramy domyślne oraz DNS
$ipconfig=Get-NetIPConfiguration | Select-Object InterfaceAlias, IPv4Address, IPv4DefaultGateway, DNSServer 

#Aktywne połączenia
$activ_con=Get-NetTCPConnection -State Established, Listen | Select-Object LocalAddress, LocalPort, RemoteAddress, RemotePort, State, OwningProcess 

#Tablica routingu i pamięć podręczna ARP
$route=Get-NetRoute 
$neighbor=Get-NetNeighbor 

#Monitor zasobów systemowych
$sys_monit=Get-Process | Sort-Object WorkingSet -Descending | Select-Object -First 15 Name, CPU, WorkingSet 

#Usługi systemowe
$sys_ser=Get-Service | Select-Object Name, DisplayName, Status, StartType

#Sterowniki
$driv=Get-CimInstance -ClassName Win32_PnPSignedDriver | Select-Object DeviceName, DriverVersion, Manufacturer 

#Programy autostartu
$startup=Get-CimInstance -ClassName Win32_StartupCommand | Select-Object Name, Command, Location 

#wpisanie wszystkich danych do słownika "raport"
$raport=@{
sys       = $sys
cpu       = $cpu
ram       = $ram
m_board   = $m_board
video     = $video
disks     = $disks
network   = $network
ipconfig  = $ipconfig
route     = $route
activ_con = $activ_con
neighbor  = $neighbor
sys_monit = $sys_monit
sys_ser   = $sys_ser
driv      = $driv
startup   = $startup
}
#Konwersja słownika na plik JSON
$jsonOutput = $raport | ConvertTo-Json -Depth 5
#uzyskanie ścieżki względnej dla katalogu skryptu
$sciezkaPliku = Join-Path -Path $PSScriptRoot -ChildPath "specyfikacja.json"
#Zapisanie rapotu do pliku json w bieżącym katalogu skryptu
$jsonOutput | Out-File -FilePath $sciezkaPliku -Encoding UTF8
 
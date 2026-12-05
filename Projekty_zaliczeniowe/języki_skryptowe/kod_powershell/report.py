import json
from pathlib import Path
from datetime import datetime
from formatter import markdownFormatter
#zapisanie ścieżki dopliku oraz wczytanie danych z pliku JSON do obiektu
class SystemDiagnosticReport:
    def __init__(self, json_path: str | Path):
        self.json_path = Path(json_path)
        self.data = self._load_json()
    def _load_json(self) -> dict:
        if not self.json_path.exists():
            raise FileNotFoundError(f"Plik JSON nie istnieje: {self.json_path}")
        with open(self.json_path, "r", encoding="utf-8-sig") as file:
            return json.load(file)
    @staticmethod
    def _extract_ip(ipv4_obj: dict | list | None) -> str:
        if not ipv4_obj:
            return "Brak danych"
        if isinstance(ipv4_obj, list):
            return ipv4_obj[0].get("IPAddress", "Brak danych")
        return ipv4_obj.get("ipAddress", "Brak danych")
    def build_full_markdown(self)->str:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sections = [f"# Raport diagnostyczny sprzętu i systemu\n*Wygenerowano: {timestamp}*\n"]

        # 1. System operacyjny
        sections.append("## 1. System operacyjny")
        sections.append(markdownFormatter.render_table(
            self.data.get("sys"),
            {"Caption": "System", "Version": "Wersja", "BuildNumber": "Kompilacja", "OSArchitecture": "Architektura"}
        ))

        # 2. Procesor (CPU)
        sections.append("## 2. Procesor (CPU)")
        sections.append(markdownFormatter.render_table(
            self.data.get("cpu"),
            {"Name": "Model", "NumberOfCores": "Rdzenie", "NumberOfLogicalProcessors": "Wątki", "MaxClockSpeed": "Taktowanie (MHz)"}
        ))

        # 3. Pamięć operacyjna (RAM)
        sections.append("## 3. Pamięć operacyjna (RAM)")
        sections.append(markdownFormatter.render_table(
            self.data.get("ram"),
            {"DeviceLocator": "Slot", "Capacity": "Pojemność", "Speed": "Taktowanie (MHz)", "Manufacturer": "Producent", "PartNumber": "Numer katalogowy"},
            transformers={"Capacity": markdownFormatter.format_bytes_to_gb}
        ))

        # 4. Płyta główna
        sections.append("## 4. Płyta główna")
        sections.append(markdownFormatter.render_table(
            self.data.get("m_board"),
            {"Manufacturer": "Producent", "Product": "Model", "Version": "Wersja", "SerialNumber": "Numer seryjny"}
        ))

        # 5. Karta graficzna
        sections.append("## 5. Karta graficzna (GPU)")
        sections.append(markdownFormatter.render_table(
            self.data.get("video"),
            {"Name": "Model", "AdapterRAM": "Pamięć VRAM", "DriverVersion": "Wersja sterownika", "VideoModeDescription": "Tryb wideo"},
            transformers={"AdapterRAM": markdownFormatter.format_bytes_to_gb}
        ))

        # 6. Dyski fizyczne
        sections.append("## 6. Dyski fizyczne")
        sections.append(markdownFormatter.render_table(
            self.data.get("disks"),
            {"FriendlyName": "Model", "MediaType": "Typ", "Size": "Pojemność", "HealthStatus": "Stan zdrowia"},
            transformers={"Size": markdownFormatter.format_bytes_to_gb}
        ))

        # 7. Karty sieciowe
        sections.append("## 7. Karty sieciowe")
        sections.append(markdownFormatter.render_table(
            self.data.get("network"),
            {"Name": "Nazwa", "InterfaceDescription": "Opis interfejsu", "Status": "Status", "MacAddress": "Adres MAC", "LinkSpeed": "Prędkość łącza"}
        ))

        # 8. Konfiguracja IP
        sections.append("## 8. Adresacja IP")
        sections.append(markdownFormatter.render_table(
            self.data.get("ipconfig"),
            {"InterfaceAlias": "Interfejs", "IPv4Address": "Adres IPv4"},
            transformers={"IPv4Address": self._extract_ip}
        ))

        # 9. Aktywne połączenia sieciowe
        sections.append("## 9. Aktywne połączenia TCP")
        sections.append(markdownFormatter.render_table(
            self.data.get("activ_con"),
            {"LocalAddress": "Adres lokalny", "LocalPort": "Port lokalny", "RemoteAddress": "Adres zdalny", "RemotePort": "Port zdalny", "State": "Stan", "OwningProcess": "PID procesu"}
        ))

        # 10. Top 15 procesów
        sections.append("## 10. Najbardziej zasobożerne procesy (Top 15)")
        sections.append(markdownFormatter.render_table(
            self.data.get("sys_monit"),
            {"Name": "Proces", "CPU": "Czas CPU (s)", "WorkingSet": "Zużycie RAM"},
            transformers={
                "WorkingSet": markdownFormatter.format_bytes_to_mb,
                "CPU": lambda val: f"{round(val, 2)} s" if isinstance(val, (int, float)) else "0.0 s"
            }
        ))

        # 11. Programy autostartu
        sections.append("## 11. Programy autostartu")
        sections.append(markdownFormatter.render_table(
            self.data.get("startup"),
            {"Name": "Nazwa", "Command": "Polecenie", "Location": "Lokalizacja"}
        ))

        return "\n".join(sections)
    def save_to_file(self, output_path: str | Path) -> None:
        content=self.build_full_markdown()
        Path(output_path).write_text(content, encoding="utf-8")
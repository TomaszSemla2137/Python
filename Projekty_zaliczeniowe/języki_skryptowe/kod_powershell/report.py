from datetime import datetime
from pathlib import Path
from formatter import MarkdownFormatter


class ReportBuilder:
    def __init__(self, system_data: dict):
        self.data = system_data

    def build_full_markdown(self) -> str:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sections = [f"# Raport diagnostyczny sprzętu i systemu*Wygenerowano: {timestamp}*"]

        sections.append("## 1. System operacyjny")
        sections.append(MarkdownFormatter.render_table(
            self.data.get("sys"),
            {"Caption": "System", "Version": "Wersja", "BuildNumber": "Kompilacja", "OSArchitecture": "Architektura"}))

        sections.append("## 2. Procesor (CPU)")
        sections.append(MarkdownFormatter.render_table(
            self.data.get("cpu"),
            {"Name": "Model", "NumberOfCores": "Rdzenie", "NumberOfLogicalProcessors": "Wątki", "MaxClockSpeed": "Taktowanie (MHz)"}
        ))

        sections.append("## 3. Pamięć operacyjna (RAM)")
        sections.append(MarkdownFormatter.render_table(
            self.data.get("ram"),
            {"DeviceLocator": "Slot", "Capacity": "Pojemność", "Speed": "Taktowanie (MHz)", "Manufacturer": "Producent", "PartNumber": "Numer katalogowy"},
            transformers={"Capacity": MarkdownFormatter.format_bytes_to_gb}
        ))

        sections.append("## 4. Płyta główna")
        sections.append(MarkdownFormatter.render_table(
            self.data.get("m_board"),
            {"Manufacturer": "Producent", "Product": "Model", "Version": "Wersja", "SerialNumber": "Numer seryjny"}
        ))

        sections.append("## 5. Karta graficzna (GPU)")
        sections.append(MarkdownFormatter.render_table(
            self.data.get("video"),
            {"Name": "Model", "AdapterRAM": "Pamięć VRAM", "DriverVersion": "Wersja sterownika", "VideoModeDescription": "Tryb wideo"},
            transformers={"AdapterRAM": MarkdownFormatter.format_bytes_to_gb}
        ))

        sections.append("## 6. Dyski fizyczne")
        sections.append(MarkdownFormatter.render_table(
            self.data.get("disks"),
            {"FriendlyName": "Model", "MediaType": "Typ", "Size": "Pojemność", "HealthStatus": "Stan zdrowia"},
            transformers={"Size": MarkdownFormatter.format_bytes_to_gb}
        ))

        sections.append("## 7. Karty sieciowe")
        sections.append(MarkdownFormatter.render_table(
            self.data.get("network"),
            {"Name": "Nazwa", "InterfaceDescription": "Opis interfejsu", "Status": "Status", "MacAddress": "Adres MAC", "LinkSpeed": "Prędkość łącza"}
        ))

        sections.append("## 8. Adresacja IP")
        sections.append(MarkdownFormatter.render_table(
            self.data.get("ipconfig"),
            {"InterfaceAlias": "Interfejs", "IPv4": "Adres IPv4", "Gateway": "Brama domyślna"}
        ))

        sections.append("## 9. Aktywne połączenia TCP")
        sections.append(MarkdownFormatter.render_table(
            self.data.get("activ_con"),
            {"LocalAddress": "Adres lokalny", "LocalPort": "Port lokalny", "RemoteAddress": "Adres zdalny", "RemotePort": "Port zdalny", "State": "Stan", "OwningProcess": "PID procesu"}
        ))

        sections.append("## 10. Najbardziej zasobożerne procesy (Top 15)")
        sections.append(MarkdownFormatter.render_table(
            self.data.get("sys_monit"),
            {"Name": "Proces", "CPU": "Czas CPU (s)", "WorkingSet": "Zużycie RAM"},
            transformers={
                "WorkingSet": MarkdownFormatter.format_bytes_to_mb,
                "CPU": lambda val: f"{round(val, 2)} s" if isinstance(val, (int, float)) else "0.0 s"
            }
        ))

        sections.append("## 11. Programy autostartu")
        sections.append(MarkdownFormatter.render_table(
            self.data.get("startup"),
            {"Name": "Nazwa", "Command": "Polecenie", "Location": "Lokalizacja"}
        ))

        return "\n".join(sections)


class ReportWriter:
    def __init__(self, output_dir: str | Path):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def save(self, content: str, prefix: str = "raport_systemowy") -> Path:
        date_str = datetime.now().strftime("%Y-%m-%d")
        file_path = self.output_dir / f"{prefix}-{date_str}.md"
        file_path.write_text(content, encoding="utf-8")
        return file_path

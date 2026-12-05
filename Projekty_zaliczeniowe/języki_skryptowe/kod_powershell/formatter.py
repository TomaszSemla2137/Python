from typing import Any, Callable

class markdownFormatter:
    @staticmethod
    def normalize(raw_data: Any) ->list[dict]:
        # Ujednolica pojedyńczy słownik do jednoelementowej listy gdzie raw data to ten słownik czyli surowe dane
        if not raw_data:
            return []
        return raw_data if isinstance(raw_data, list) else [raw_data]
    @staticmethod
    #sprawdza czy podana wartość jest liczbą dodatnią i zwraca ją w GB, jeśli nie to zwraca "N/A"
    def format_bytes_to_gb(value: any) -> str:
        if not isinstance(value, (int,float)) or value <=0:
            return "N/A"
        return f"{value / (1024**3):.2f} GB"
    @staticmethod
    #sprawdza czy podana wartość jest wartością liczbową dodatnią i wtedy przelicza ją na megabajty do 2 miejsca po przecinku
    def format_bytes_to_mb(value: any) -> str:
        if not isinstance(value, (int,float)) or value <=0:
            return "N/A"
        return f"{value / (1024**2):.2f} MB"
    @classmethod
    def render_table(
cls, raw_data: Any, columns: dict[str, str], transformers: dict[str, Callable[[Any], str]] | None = None
    )-> str:
        records = cls.normalize(raw_data)
        if not records:
            return "Brak danych do wyświetlenia."
        transformers= transformers or {}
        header_row = "| " + " | ".join(columns.values()) + " | "
        separator_row = " | "+ " | ".join([":---"] *len(columns)) + " | "
        table_lines = [header_row, separator_row]
        for record in records:
            cells= []
            for json_key in columns.keys():
                raw_val=record.get(json_key)
                if json_key in transformers:
                    formatted_val=transformers[json_key](raw_val)
                else:
                    formatted_val=str(raw_val).replace("|","\\|").replace("\n"," ")
                cells.append(formatted_val)
            table_lines.append("| " + " | ".join(cells) + " |")
        return "\n".join(table_lines)+"\n"
from typing import Any, Callable


class MarkdownFormatter:
    @staticmethod
    def normalize(raw_data: Any) -> list[dict]:
        if not raw_data:
            return []
        return raw_data if isinstance(raw_data, list) else [raw_data]

    @staticmethod
    def format_bytes_to_gb(value: Any) -> str:
        if not isinstance(value, (int, float)) or value <= 0:
            return "N/A"
        return f"{value / (1024**3):.2f} GB"

    @staticmethod
    def format_bytes_to_mb(value: Any) -> str:
        if not isinstance(value, (int, float)) or value <= 0:
            return "N/A"
        return f"{value / (1024**2):.2f} MB"

    @classmethod
    def render_table(
        cls,
        raw_data: Any,
        columns: dict[str, str],
        transformers: dict[str, Callable[[Any], str]] | None = None
    ) -> str:
        records = cls.normalize(raw_data)
        if not records:
            return "Brak danych do wyświetlenia."

        transformers = transformers or {}
        header_row = "| " + " | ".join(columns.values()) + " |"
        separator_row = "| " + " | ".join([":---"] * len(columns)) + " |"
        table_lines = [header_row, separator_row]

        for record in records:
            cells = []
            for json_key in columns.keys():
                raw_val = record.get(json_key)
                if json_key in transformers:
                    formatted_val = transformers[json_key](raw_val)
                else:
                    val_str = "Brak danych" if raw_val is None or raw_val == "" else str(raw_val)
                    formatted_val = val_str.replace("|", "\\|").replace("\n", " ")
                cells.append(formatted_val)
            table_lines.append("| " + " | ".join(cells) + " |")

        return "\n".join(table_lines) + "\n"

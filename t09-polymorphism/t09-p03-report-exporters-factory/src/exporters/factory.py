
from exporters.base import Exporter
from exporters.csv_exporter import CsvExporter
from exporters.html_exporter import HtmlExporter
from exporters.json_exporter import JsonExporter


class UnsupportedFormatError(ValueError):
    pass


def get_exporter(extension: str) -> Exporter:
    exporters: dict[str, type[Exporter]] = {
        "csv": CsvExporter,
        "json": JsonExporter,
        "html": HtmlExporter,
    }

    normalized_extension = extension.lower().lstrip(".")
    exporter_class = exporters.get(normalized_extension)

    if exporter_class is None:
        raise UnsupportedFormatError(
            f"'{extension}' is not supported. Use: csv, json, html"
        )

    return exporter_class()

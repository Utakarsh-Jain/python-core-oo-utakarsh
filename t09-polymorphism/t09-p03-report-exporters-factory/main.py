# Generate reports in different formats using a factory

from exporters import UnsupportedFormatError, get_exporter

rows = [
    {"id": 1, "name": "Asha"},
    {"id": 2, "name": "Ravi"},
]

for extension in ["csv", "json", "pdf"]:
    try:
        exporter = get_exporter(extension)
        print(f"\n{extension.upper()} export:")
        print(exporter.export(rows))

    except UnsupportedFormatError as error:
        print(f"UnsupportedFormatError: {error}")

# 9.3 · Report Exporters Using ABC and a Factory

## Overview
A Python reporting system that exports records into CSV, JSON, and HTML formats using an Abstract Base Class (ABC) and the Factory Design Pattern.

## Features
- Abstract `Exporter` class defines the common `export()` interface.
- `CsvExporter` exports records as CSV.
- `JsonExporter` exports records as JSON.
- `HtmlExporter` exports records as an HTML table.
- `get_exporter()` returns the appropriate exporter based on the requested extension.
- `UnsupportedFormatError` handles unsupported formats.

## Project Structure
```text
t09-p03-report-exporters-factory/
├── src/
│   └── exporters/
│       ├── __init__.py
│       ├── base.py
│       ├── csv_exporter.py
│       ├── json_exporter.py
│       ├── html_exporter.py
│       └── factory.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Run
From the Topic 9 directory:

```powershell
$env:PYTHONPATH = "t09-p03-report-exporters-factory\src"
python .\t09-p03-report-exporters-factory\main.py
```

## Supported Formats
| Extension | Exporter |
|---|---|
| `.csv` | CsvExporter |
| `.json` | JsonExporter |
| `.html` | HtmlExporter |

Unsupported extensions raise `UnsupportedFormatError`.

## Concepts Practiced
- Abstract Base Classes
- Abstract methods
- Method implementation and overriding
- Factory Design Pattern
- Exception handling
- CSV, JSON, and HTML generation

**Author:** Utakarsh Jain
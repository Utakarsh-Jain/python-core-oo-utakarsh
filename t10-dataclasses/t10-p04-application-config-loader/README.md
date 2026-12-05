# Application Configuration Loader

## Overview
A JSON-based application configuration loader using Python dataclasses. It safely handles unknown configuration keys, converts configuration objects to JSON, and creates updated copies without modifying the original object.

## Features
- Uses `@dataclass` to define application configuration.
- Provides default values for host, port, debug, and tags.
- Uses `field(default_factory=list)` for independent tag lists.
- Implements `Config.from_dict()` to load configuration from a dictionary.
- Ignores unknown keys and logs a warning.
- Uses `asdict()` and `json.dumps()` to serialize configuration.
- Uses `dataclasses.replace()` to create updated configuration copies.

## Project Structure
```text
t10-p04-application-config-loader/
├── src/
│   └── config/
│       ├── __init__.py
│       └── models.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Run
```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Sample Input
```json
{"host": "prod.db", "port": 5432, "extra": 1}
```

## Sample Output
```text
WARNING: ignoring unknown config keys: extra
Config(host='prod.db', port=5432, debug=False, tags=[])
JSON: {"host": "prod.db", "port": 5432, "debug": false, "tags": []}
True
```

## Key Concepts
- Dataclasses and default factories
- `fields()` for identifying valid fields
- `__post_init__()` is not required for this loader
- `asdict()` for converting dataclasses into dictionaries
- `dataclasses.replace()` for creating modified copies
- Python logging for handling unknown configuration keys

## Technologies
- Python 3.11+
- JSON
- Dataclasses
- Logging
- Black
- Ruff
- Mypy
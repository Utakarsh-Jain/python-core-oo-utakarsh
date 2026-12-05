import json
import logging
from dataclasses import replace

from config import Config

logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")

text = input("Enter configuration JSON: ")
data = json.loads(text)

cfg = Config.from_dict(data)

print(cfg)
print("JSON:", cfg.to_json())

debug_input = input("Enter new debug value (true/false): ").strip().lower()

if debug_input not in ("true", "false"):
    raise ValueError("debug must be true or false")

updated_cfg = replace(cfg, debug=debug_input == "true")

print(updated_cfg.debug)

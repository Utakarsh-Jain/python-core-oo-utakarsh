# Export report data as JSON

import json

from exporters.base import Exporter


class JsonExporter(Exporter):
    def export(self, rows: list[dict[str, object]]) -> str:
        return json.dumps(rows)

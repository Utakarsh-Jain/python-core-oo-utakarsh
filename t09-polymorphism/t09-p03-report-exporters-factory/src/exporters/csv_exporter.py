# Export report data as CSV

import csv
from io import StringIO

from exporters.base import Exporter


class CsvExporter(Exporter):
    def export(self, rows: list[dict[str, object]]) -> str:
        if not rows:
            return ""

        output = StringIO()
        writer = csv.DictWriter(output, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

        return output.getvalue().strip()

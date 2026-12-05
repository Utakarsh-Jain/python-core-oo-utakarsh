# Export report data as HTML table

from html import escape

from exporters.base import Exporter


class HtmlExporter(Exporter):
    def export(self, rows: list[dict[str, object]]) -> str:
        if not rows:
            return "<table></table>"

        headers = rows[0].keys()

        header_html = "".join(f"<th>{escape(str(header))}</th>" for header in headers)

        body_html = ""

        for row in rows:
            cells = "".join(
                f"<td>{escape(str(row.get(header, '')))}</td>" for header in headers
            )
            body_html += f"<tr>{cells}</tr>"

        return f"<table><thead><tr>{header_html}</tr></thead><tbody>{body_html}</tbody></table>"

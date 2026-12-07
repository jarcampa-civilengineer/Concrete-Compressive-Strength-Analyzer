import csv
import html
import os
from datetime import datetime

class ReportGenerator:
    def __init__(self, manager):
        self.manager = manager
        self.report_dir = os.path.join(os.path.dirname(__file__), "reports")
        os.makedirs(self.report_dir, exist_ok=True)

    def export(self):
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_path = os.path.join(self.report_dir, f"strength_tests_{stamp}.csv")
        html_path = os.path.join(self.report_dir, f"strength_summary_{stamp}.html")
        records = self.manager.list_tests()

        fields = list(records[0].keys()) if records else [
            "project", "sample_id", "mix_id", "pour_location", "test_age_days",
            "specimen_diameter_in", "failure_load_lbf", "specified_strength_psi",
            "test_date", "testing_lab", "calculated_strength_psi",
            "strength_percent", "screening_status"
        ]
        with open(csv_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(records)

        rows = ""
        for r in records:
            cells = "".join(f"<td>{html.escape(str(r.get(k, '')))}</td>" for k in fields)
            rows += f"<tr>{cells}</tr>"
        headers = "".join(f"<th>{html.escape(k.replace('_', ' ').title())}</th>" for k in fields)
        page = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Concrete Strength Report</title>
<style>body{{font-family:Arial,sans-serif;margin:28px}}table{{border-collapse:collapse;width:100%;font-size:12px}}
th,td{{border:1px solid #ccc;padding:7px;text-align:left}}th{{background:#eee}}h1{{font-size:22px}}</style>
</head><body><h1>Concrete Compressive Strength Test Report</h1>
<p>Generated: {datetime.now().isoformat(timespec='seconds')}</p>
<table><thead><tr>{headers}</tr></thead><tbody>{rows}</tbody></table>
</body></html>"""
        with open(html_path, "w", encoding="utf-8") as file:
            file.write(page)
        return csv_path, html_path

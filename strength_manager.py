import math
from models import StrengthTest
from validators import validate_test
from storage import load_records, save_records

class StrengthManager:
    def __init__(self):
        self.records = load_records()

    @staticmethod
    def calculate_strength(failure_load_lbf, diameter_in):
        # Nominal compressive stress = maximum load / circular cross-sectional area.
        area_in2 = math.pi * (diameter_in ** 2) / 4.0
        return failure_load_lbf / area_in2

    def add_test(self, data):
        validate_test(data)
        strength = self.calculate_strength(
            float(data["failure_load_lbf"]),
            float(data["specimen_diameter_in"])
        )
        specified = float(data["specified_strength_psi"])
        percent = (strength / specified) * 100.0

        # This is an individual-result screening flag only, not acceptance under a code.
        status = "At/Above Specified" if strength >= specified else "Below Specified"

        test = StrengthTest(
            project=data["project"].strip(),
            sample_id=data["sample_id"].strip(),
            mix_id=data["mix_id"].strip(),
            pour_location=data["pour_location"].strip(),
            test_age_days=int(data["test_age_days"]),
            specimen_diameter_in=float(data["specimen_diameter_in"]),
            failure_load_lbf=float(data["failure_load_lbf"]),
            specified_strength_psi=specified,
            test_date=data["test_date"].strip(),
            testing_lab=data["testing_lab"].strip(),
            calculated_strength_psi=round(strength, 2),
            strength_percent=round(percent, 2),
            screening_status=status
        )
        self.records.append(test.to_dict())
        save_records(self.records)
        return test.to_dict()

    def list_tests(self):
        return list(self.records)

    def analyze(self, mix_id=None):
        selected = [
            r for r in self.records
            if mix_id is None or r["mix_id"].lower() == mix_id.lower()
        ]
        if not selected:
            return {"count": 0, "status_counts": {}}

        values = [float(r["calculated_strength_psi"]) for r in selected]
        percentages = [float(r["strength_percent"]) for r in selected]
        counts = {}
        for item in selected:
            status = item["screening_status"]
            counts[status] = counts.get(status, 0) + 1

        return {
            "count": len(selected),
            "average_psi": sum(values) / len(values),
            "minimum_psi": min(values),
            "maximum_psi": max(values),
            "average_percent": sum(percentages) / len(percentages),
            "status_counts": counts
        }

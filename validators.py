from datetime import date

def validate_test(data):
    required_text = ("project", "sample_id", "mix_id", "pour_location", "test_date", "testing_lab")
    for field in required_text:
        if not str(data.get(field, "")).strip():
            raise ValueError(f"{field.replace('_', ' ').title()} is required.")

    try:
        date.fromisoformat(data["test_date"])
    except (TypeError, ValueError):
        raise ValueError("Test date must use YYYY-MM-DD format.")

    if int(data["test_age_days"]) <= 0:
        raise ValueError("Test age must be greater than zero.")
    if float(data["specimen_diameter_in"]) <= 0:
        raise ValueError("Specimen diameter must be greater than zero.")
    if float(data["failure_load_lbf"]) <= 0:
        raise ValueError("Failure load must be greater than zero.")
    if float(data["specified_strength_psi"]) <= 0:
        raise ValueError("Specified strength must be greater than zero.")

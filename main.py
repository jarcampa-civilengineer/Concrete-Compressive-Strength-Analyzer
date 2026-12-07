from strength_manager import StrengthManager
from report_generator import ReportGenerator

def prompt_float(label):
    while True:
        try:
            return float(input(label))
        except ValueError:
            print("Enter a valid number.")

def main():
    manager = StrengthManager()
    reports = ReportGenerator(manager)

    while True:
        print("\n=== CONCRETE COMPRESSIVE STRENGTH ANALYZER ===")
        print("1. Add test result")
        print("2. List test results")
        print("3. Analyze mix performance")
        print("4. Export CSV and HTML reports")
        print("5. Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            record = {
                "project": input("Project: ").strip(),
                "sample_id": input("Sample/cylinder ID: ").strip(),
                "mix_id": input("Concrete mix ID: ").strip(),
                "pour_location": input("Pour location/element: ").strip(),
                "test_age_days": int(prompt_float("Test age (days): ")),
                "specimen_diameter_in": prompt_float("Specimen diameter (in): "),
                "failure_load_lbf": prompt_float("Maximum failure load (lbf): "),
                "specified_strength_psi": prompt_float("Specified strength f'c (psi): "),
                "test_date": input("Test date (YYYY-MM-DD): ").strip(),
                "testing_lab": input("Testing laboratory: ").strip(),
            }
            try:
                saved = manager.add_test(record)
                print(f"Saved. Calculated strength: {saved['calculated_strength_psi']:.1f} psi")
            except ValueError as exc:
                print(f"Could not save: {exc}")

        elif choice == "2":
            records = manager.list_tests()
            if not records:
                print("No test records found.")
            for item in records:
                print(
                    f"{item['sample_id']} | {item['mix_id']} | {item['test_age_days']} days | "
                    f"{item['calculated_strength_psi']:.1f} psi | {item['screening_status']}"
                )

        elif choice == "3":
            mix_id = input("Mix ID to analyze (blank = all mixes): ").strip() or None
            summary = manager.analyze(mix_id)
            if summary["count"] == 0:
                print("No matching results.")
            else:
                print(f"Number of tests: {summary['count']}")
                print(f"Average strength: {summary['average_psi']:.1f} psi")
                print(f"Minimum / maximum: {summary['minimum_psi']:.1f} / {summary['maximum_psi']:.1f} psi")
                print(f"Average as % of specified strength: {summary['average_percent']:.1f}%")
                print("Screening counts:", summary["status_counts"])

        elif choice == "4":
            csv_path, html_path = reports.export()
            print(f"CSV report: {csv_path}")
            print(f"HTML report: {html_path}")

        elif choice == "5":
            break
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main()

# Concrete Compressive Strength Analyzer

A small command-line Python application for recording concrete cylinder compression-test data, calculating nominal compressive stress, screening individual results against the entered specified strength, and exporting CSV/HTML reports.

## Features
- Record project, mix, sample/cylinder ID, pour location, test age, test date, testing laboratory, specimen diameter, maximum failure load, and specified strength.
- Calculate compressive strength using `f = P / A`, where `A = πd²/4`.
- Calculate strength as a percentage of the entered specified strength.
- Flag an individual result as `At/Above Specified` or `Below Specified` for preliminary review.
- Summarize average, minimum, maximum, and average percentage by mix ID or across all records.
- Store records locally in `data/strength_tests.json`.
- Export timestamped CSV and HTML reports to `reports/`.

## Requirements
- Python 3.9 or later
- No third-party packages required

## Run
From this directory:

```bash
python main.py
```

## Calculation notes and limitations
The calculation assumes the entered specimen diameter represents the tested specimen's cross-section and uses the maximum load supplied by the user. Confirm specimen dimensions, capping/grinding, loading rate, test age, specimen type, and laboratory procedures against the governing project specifications and applicable test standards (for example, ASTM C39/C39M where specified).

The comparison to specified strength is an individual-result screening indicator only. It is **not** a formal acceptance/rejection determination and does not implement acceptance criteria based on strength-test averages, sample sets, statistical provisions, cylinder correction factors, or project-specific requirements. Results must be reviewed by the responsible engineer and qualified testing personnel. This tool does not replace approved specifications, laboratory reports, or professional engineering judgment.

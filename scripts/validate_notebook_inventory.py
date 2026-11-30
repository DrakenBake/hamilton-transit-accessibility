
"""
Validate the authoritative Hamilton Transit Accessibility
analytical notebook inventory.

The active pipeline consists of numbered notebooks 01–13.
Historical and archived notebooks are excluded from the
active dependency audit but remain preserved in the project.

This script does not execute or modify any notebook.
"""

import csv
import hashlib
import re
from collections import Counter
from pathlib import Path


# Resolve the project root independently of the working directory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]

NOTEBOOK_DIR = PROJECT_ROOT / "notebooks"
OUTPUT_DIR = PROJECT_ROOT / "docs" / "environment"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

EXPECTED_NUMBERS = set(range(1, 14))

KNOWN_EXCLUSIONS = {
    "Milestone_3_Technical_Analysis.ipynb":
        "Historical supplementary notebook"
}


def calculate_sha256(path):
    """Calculate a file checksum without modifying its contents."""
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for block in iter(lambda: file.read(65536), b""):
            digest.update(block)

    return digest.hexdigest()


def write_csv(path, rows, fieldnames):
    """Export reproducible CSV files using consistent LF endings."""
    with path.open(
        "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def main():

    if not NOTEBOOK_DIR.is_dir():
        raise FileNotFoundError(
            f"Notebook directory not found: {NOTEBOOK_DIR}"
        )

    # Non-recursive discovery prevents archived notebooks
    # from entering the active analytical pipeline.
    notebooks = sorted(
        NOTEBOOK_DIR.glob("*.ipynb"),
        key=lambda path: path.name.lower()
    )

    inventory = []
    active_numbers = []
    unknown_exclusions = []

    for notebook in notebooks:

        match = re.match(
            r"^(\d{2})[_\s-]",
            notebook.name
        )

        if match:
            number = int(match.group(1))
            active_numbers.append(number)

            classification = "Numbered analytical notebook"
            audit_scope = "Included"
            reason = "Active numbered pipeline candidate"

        elif notebook.name in KNOWN_EXCLUSIONS:
            number = ""
            classification = "Historical supplementary notebook"
            audit_scope = "Excluded"
            reason = KNOWN_EXCLUSIONS[notebook.name]

        else:
            number = ""
            classification = "Unclassified notebook"
            audit_scope = "Review"
            reason = "Notebook scope requires manual confirmation"

            unknown_exclusions.append(notebook.name)

        inventory.append({
            "notebook_number": number,
            "notebook_name": notebook.name,
            "relative_path": notebook.relative_to(
                PROJECT_ROOT
            ).as_posix(),
            "classification": classification,
            "audit_scope": audit_scope,
            "reason": reason,
            "file_size_bytes": notebook.stat().st_size,
            "sha256": calculate_sha256(notebook)
        })

    observed_numbers = set(active_numbers)

    missing_numbers = sorted(
        EXPECTED_NUMBERS - observed_numbers
    )

    unexpected_numbers = sorted(
        observed_numbers - EXPECTED_NUMBERS
    )

    duplicate_numbers = sorted(
        number
        for number, count in Counter(active_numbers).items()
        if count > 1
    )

    included_count = sum(
        row["audit_scope"] == "Included"
        for row in inventory
    )

    excluded_count = sum(
        row["audit_scope"] == "Excluded"
        for row in inventory
    )

    review_count = sum(
        row["audit_scope"] == "Review"
        for row in inventory
    )

    checks = [
        {
            "validation_check": "Active notebook count",
            "observed": included_count,
            "expected": 13,
            "status": "PASS" if included_count == 13 else "FAIL"
        },
        {
            "validation_check": "Missing notebook numbers",
            "observed": len(missing_numbers),
            "expected": 0,
            "status": "PASS" if not missing_numbers else "FAIL"
        },
        {
            "validation_check": "Unexpected notebook numbers",
            "observed": len(unexpected_numbers),
            "expected": 0,
            "status": "PASS" if not unexpected_numbers else "FAIL"
        },
        {
            "validation_check": "Duplicate notebook numbers",
            "observed": len(duplicate_numbers),
            "expected": 0,
            "status": "PASS" if not duplicate_numbers else "FAIL"
        },
        {
            "validation_check": "Unclassified notebooks",
            "observed": review_count,
            "expected": 0,
            "status": "PASS" if review_count == 0 else "REVIEW"
        }
    ]

    inventory_pass = all(
        check["status"] == "PASS"
        for check in checks
    )

    inventory_path = OUTPUT_DIR / "notebook_inventory.csv"

    validation_path = (
        OUTPUT_DIR / "notebook_inventory_validation.csv"
    )

    write_csv(
        inventory_path,
        inventory,
        [
            "notebook_number",
            "notebook_name",
            "relative_path",
            "classification",
            "audit_scope",
            "reason",
            "file_size_bytes",
            "sha256"
        ]
    )

    write_csv(
        validation_path,
        checks,
        [
            "validation_check",
            "observed",
            "expected",
            "status"
        ]
    )

    print("AUTHORITATIVE NOTEBOOK INVENTORY")
    print("=" * 80)

    for row in inventory:
        print(
            f"{row['audit_scope']:<10} "
            f"{row['notebook_name']}"
        )

    print("=" * 80)
    print("Total notebooks:", len(notebooks))
    print("Active analytical notebooks:", included_count)
    print("Excluded supplementary notebooks:", excluded_count)
    print("Unclassified notebooks:", review_count)
    print("Missing notebook numbers:", missing_numbers)
    print("Unexpected notebook numbers:", unexpected_numbers)
    print("Duplicate notebook numbers:", duplicate_numbers)
    print("Unknown exclusions:", unknown_exclusions)

    print(
        "Notebook inventory validation:",
        "PASS" if inventory_pass else "REVIEW"
    )

    print("\nGenerated documentation:")
    print(inventory_path.relative_to(PROJECT_ROOT))
    print(validation_path.relative_to(PROJECT_ROOT))

    return 0 if inventory_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())


"""
Hamilton Transit Accessibility Capstone
Step 0.6.7 — Environment Dependency Classification

Classify dependencies using the existing notebook audit,
installed package inventory and geospatial approval evidence.

No packages are installed, removed or upgraded.
"""

import csv
import json
import re
import hashlib

from pathlib import Path
from datetime import datetime, timezone


# ============================================================
# 1. Project configuration
# ============================================================

ROOT = Path(__file__).resolve().parents[1]
ENV = ROOT / "docs" / "environment"

OUTPUT = ENV / "dependency_classification.csv"
SUMMARY = ENV / "dependency_classification_summary.json"

SOURCE_NAMES = [
    "installed_packages.csv",
    "notebook_dependency_summary.csv",
    "notebook_dependency_inventory.csv",
    "notebook_runtime_dependencies.csv",
    "notebook_dependency_validation.csv",
    "geospatial_environment_summary.json",
    "geospatial_readiness_approval.json",
]


# ============================================================
# 2. Classification policy
# ============================================================

DIRECT = {
    "pandas": "Tabular data processing",
    "numpy": "Numerical operations",
    "matplotlib": "Data visualization",
    "geopandas": "Spatial processing",
    "scipy": "Statistical analysis",
    "scikit-learn": "Machine learning",
    "seaborn": "Statistical visualization",
    "joblib": "Model serialization",
    "pillow": "Image processing",
    "pyarrow": "Columnar data and Arrow support",
    "pyproj": "Coordinate transformations",
    "shapely": "Geometry operations",
}

IMPLICIT = {
    "pyogrio": "Validated spatial I/O backend",
}

NOTEBOOK = {
    "ipython": "Interactive execution and display",
    "ipykernel": "Notebook kernel",
    "jupyterlab": "Alternative notebook interface",
    "nbformat": "Notebook structure and inspection",
    "nbclient": "Programmatic notebook execution",
    "nbconvert": "Notebook execution and export",
    "ipywidgets": "Interactive notebook components",
    "notebook": "Alternative notebook interface",
}

OPTIONAL = {
    "fg-data-profiling": "Supplementary exploratory profiling",
}

SUPPORTING = {
    "threadpoolctl": "Numerical thread management",
    "statsmodels": "Supporting statistical functionality",
    "psutil": "System and process monitoring",
}

EXCLUDED = {
    "fiona": "Pyogrio is the validated spatial I/O backend",
    "gdal": "Native GDAL supplied through Pyogrio",
    "rtree": "Separate spatial index package not established",
    "ydata-profiling": "FG Data Profiling is used",
    "sweetviz": "No established notebook requirement",
    "openpyxl": "No established Excel-processing requirement",
}

NATIVE = {
    "gdal": "Native spatial file processing library",
    "geos": "Native geometry processing library",
    "proj": "Native coordinate transformation library",
}


# ============================================================
# 3. Evidence loading utilities
# ============================================================

def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower().strip()


def read_csv(name):
    with (ENV / name).open(
        encoding="utf-8-sig",
        newline=""
    ) as file:
        return list(csv.DictReader(file))


def read_json(name):
    return json.loads(
        (ENV / name).read_text(encoding="utf-8-sig")
    )


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_csv(path, rows):
    with path.open(
        "w",
        encoding="utf-8",
        newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0]),
            lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


# ============================================================
# 4. Main classification
# ============================================================

def main():

    missing = [
        name for name in SOURCE_NAMES
        if not (ENV / name).is_file()
    ]

    if missing:
        raise FileNotFoundError(
            f"Missing source documents: {missing}"
        )

    fingerprints = {
        name: sha256(ENV / name)
        for name in SOURCE_NAMES
    }

    installed_rows = read_csv("installed_packages.csv")

    dependency_rows = read_csv(
        "notebook_dependency_summary.csv"
    )

    inventory = read_csv(
        "notebook_dependency_inventory.csv"
    )

    runtime = read_csv(
        "notebook_runtime_dependencies.csv"
    )

    notebook_validation = read_csv(
        "notebook_dependency_validation.csv"
    )

    geospatial = read_json(
        "geospatial_environment_summary.json"
    )

    approval = read_json(
        "geospatial_readiness_approval.json"
    )

    if approval["environment_readiness"] != "APPROVED":
        raise RuntimeError(
            "Geospatial readiness approval is required."
        )

    # Accept capitalization differences in the package
    # inventory headers, but do not guess unknown fields.

    installed = {}

    for row in installed_rows:

        fields = {
            key.lower().strip(): value
            for key, value in row.items()
        }

        name = fields.get("name") or fields.get("package")
        version = fields.get("version")

        if not name or not version:
            raise ValueError(
                "Unexpected installed package inventory schema."
            )

        key = normalize(name)

        if key in installed:
            raise ValueError(
                f"Duplicate installed package: {key}"
            )

        installed[key] = version

    audited = {}

    for row in dependency_rows:

        name = row.get("distribution")

        if not name:
            raise ValueError(
                "Dependency summary missing distribution."
            )

        key = normalize(name)

        if key in audited:
            raise ValueError(
                f"Duplicate audited distribution: {key}"
            )

        audited[key] = row

    # ========================================================
    # 5. Classify every installed distribution
    # ========================================================

    register = []

    for name, version in sorted(installed.items()):

        direct_import = name in audited
        audit = audited.get(name, {})

        if name in DIRECT:
            category = "REQUIRED_DIRECT"
            purpose = DIRECT[name]
            treatment = "CORE_REQUIREMENTS"
            decision = "ACCEPTED"

        elif name in IMPLICIT:
            category = "REQUIRED_IMPLICIT"
            purpose = IMPLICIT[name]
            treatment = "CORE_REQUIREMENTS"
            decision = "ACCEPTED"

        elif name in NOTEBOOK:
            category = "SUPPORTING_NOTEBOOK"
            purpose = NOTEBOOK[name]
            treatment = "NOTEBOOK_REQUIREMENTS"
            decision = "ACCEPTED"

        elif name in OPTIONAL:
            category = "OPTIONAL_PROFILING"
            purpose = OPTIONAL[name]
            treatment = "FULL_NOTEBOOK_REPRODUCTION"
            decision = "ACCEPTED"

        elif direct_import:
            category = "UNCLASSIFIED_DIRECT"
            purpose = "Direct import requires classification"
            treatment = "REVIEW"
            decision = "REVIEW_REQUIRED"

        elif name in SUPPORTING:
            category = "SUPPORTING_CANDIDATE"
            purpose = SUPPORTING[name]
            treatment = "ENVIRONMENT_SNAPSHOT"
            decision = "ACCEPTED"

        elif name in EXCLUDED:
            category = "NOT_REQUIRED_EXPLICITLY"
            purpose = EXCLUDED[name]
            treatment = "ENVIRONMENT_SNAPSHOT"
            decision = "ACCEPTED"

        else:
            category = "INSTALLED_NOT_DIRECTLY_IDENTIFIED"
            purpose = (
                "Installed distribution without an "
                "established direct project requirement"
            )
            treatment = "ENVIRONMENT_SNAPSHOT"
            decision = "ACCEPTED"

        register.append({
            "dependency": name,
            "dependency_type": "PYTHON_DISTRIBUTION",
            "version": version,
            "installed": "YES",
            "direct_notebook_import": (
                "YES" if direct_import else "NO"
            ),
            "notebook_count": audit.get("notebook_count", ""),
            "import_occurrences": audit.get(
                "import_occurrences", ""
            ),
            "classification": category,
            "purpose": purpose,
            "requirements_treatment": treatment,
            "decision": decision,
        })

    # Explicitly record unavailable alternatives.

    for name, reason in EXCLUDED.items():

        if name in installed:
            continue

        register.append({
            "dependency": name,
            "dependency_type": "PYTHON_DISTRIBUTION",
            "version": "",
            "installed": "NO",
            "direct_notebook_import": (
                "YES" if name in audited else "NO"
            ),
            "notebook_count": "",
            "import_occurrences": "",
            "classification": "NOT_REQUIRED",
            "purpose": reason,
            "requirements_treatment": "EXCLUDE",
            "decision": (
                "REVIEW_REQUIRED"
                if name in audited else "ACCEPTED"
            ),
        })

    # Record native libraries separately from pip packages.

    version_evidence = geospatial[
        "software_version_reconciliation"
    ]

    for name, purpose in NATIVE.items():

        evidence = version_evidence[name]
        versions = evidence["observed_versions"]

        register.append({
            "dependency": name,
            "dependency_type": "NATIVE_LIBRARY",
            "version": "; ".join(versions),
            "installed": "AVAILABLE_VIA_PYTHON",
            "direct_notebook_import": "NOT_APPLICABLE",
            "notebook_count": "",
            "import_occurrences": "",
            "classification": "NATIVE_REQUIRED",
            "purpose": purpose,
            "requirements_treatment": "DOCUMENT_SEPARATELY",
            "decision": (
                "ACCEPTED"
                if evidence["status"] == "PASS"
                else "REVIEW_REQUIRED"
            ),
        })

    # ========================================================
    # 6. Reconcile dependency evidence
    # ========================================================

    planned_direct = (
        set(DIRECT)
        | {"ipython"}
        | set(OPTIONAL)
    )

    missing_audited = sorted(
        set(audited) - set(installed)
    )

    unexpected_direct = sorted(
        set(audited) - planned_direct
    )

    missing_planned_direct = sorted(
        planned_direct - set(audited)
    )

    version_mismatches = []

    for name, audit in audited.items():

        audited_version = audit.get("installed_version")

        if (
            name in installed
            and audited_version != installed[name]
        ):
            version_mismatches.append(name)

    # Reconcile the direct dependency summary with the
    # individual import inventory.

    inventory_distributions = {
        normalize(row["distribution"])
        for row in inventory
        if row.get("distribution")
        and row.get("classification", "").upper()
        not in {"STANDARD_LIBRARY", "STDLIB"}
    }

    # Runtime candidates are retained as evidence rather
    # than assuming that every listed alternative is needed.

    runtime_operations = sorted({
        row["operation"]
        for row in runtime
        if row.get("operation")
    })

    identifiers = [
        (row["dependency_type"], row["dependency"])
        for row in register
    ]

    source_unchanged = all(
        sha256(ENV / name) == fingerprint
        for name, fingerprint in fingerprints.items()
    )

    required_installed = (
        set(DIRECT)
        | set(IMPLICIT)
        | {"ipython", "ipykernel"}
        | set(OPTIONAL)
    )

    checks = {
        "DEP-01_source_documents_complete":
            len(fingerprints) == 7,

        "DEP-02_installed_inventory_complete":
            len(installed) == 146,

        "DEP-03_direct_dependencies_complete":
            len(audited) == 14
            and not unexpected_direct
            and not missing_planned_direct,

        "DEP-04_audited_dependencies_installed":
            not missing_audited,

        "DEP-05_required_dependencies_installed":
            required_installed <= set(installed),

        "DEP-06_audited_versions_consistent":
            not version_mismatches,

        "DEP-07_notebook_audit_passed":
            len(notebook_validation) == 13
            and all(
                row["status"] == "PASS"
                for row in notebook_validation
            ),

        "DEP-08_runtime_candidates_preserved":
            len(runtime) == 36,

        "DEP-09_geospatial_approval":
            approval["environment_readiness"] == "APPROVED"
            and approval["formal_requirements_passed"] == 32,

        "DEP-10_no_duplicate_classification_records":
            len(identifiers) == len(set(identifiers)),

        "DEP-11_no_unclassified_direct_dependencies":
            all(
                row["decision"] == "ACCEPTED"
                for row in register
            ),

        "DEP-12_source_documents_unchanged":
            source_unchanged,
    }

    # ========================================================
    # 7. Export and verify classification
    # ========================================================

    register.sort(
        key=lambda row: (
            row["classification"],
            row["dependency_type"],
            row["dependency"]
        )
    )

    write_csv(OUTPUT, register)

    recovered = read_csv(OUTPUT.name)

    expected_rows = [
        {key: str(value) for key, value in row.items()}
        for row in register
    ]

    checks["DEP-13_classification_readback"] = (
        recovered == expected_rows
    )

    counts = {}

    for row in register:
        category = row["classification"]
        counts[category] = counts.get(category, 0) + 1

    status = (
        "PASS" if all(checks.values())
        else "REVIEW_REQUIRED"
    )

    summary = {
        "project": "Hamilton Transit Accessibility",
        "validation_step": "0.6.7",
        "captured_at_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_document_checksums": fingerprints,

        "installed_distributions": len(installed),
        "audited_direct_distributions": len(audited),
        "runtime_dependency_candidates": len(runtime),

        "classification_records": len(register),
        "classification_counts": counts,

        "core_requirements_candidates": [
            f"{row['dependency']}=={row['version']}"
            for row in register
            if row["requirements_treatment"]
            == "CORE_REQUIREMENTS"
        ],

        "notebook_requirements_candidates": [
            f"{row['dependency']}=={row['version']}"
            for row in register
            if row["requirements_treatment"]
            == "NOTEBOOK_REQUIREMENTS"
        ],

        "profiling_requirements_candidates": [
            f"{row['dependency']}=={row['version']}"
            for row in register
            if row["requirements_treatment"]
            == "FULL_NOTEBOOK_REPRODUCTION"
        ],

        "runtime_operations": runtime_operations,

        "inventory_distributions_observed":
            sorted(inventory_distributions),

        "missing_audited_dependencies": missing_audited,
        "unexpected_direct_dependencies": unexpected_direct,
        "missing_planned_direct_dependencies":
            missing_planned_direct,

        "version_mismatches": version_mismatches,

        "classification_file": OUTPUT.name,
        "classification_sha256": sha256(OUTPUT),

        "validation_checks": {
            name: "PASS" if result else "FAIL"
            for name, result in checks.items()
        },

        "validation_summary": {
            "checks_total": len(checks),
            "checks_passed": sum(checks.values()),
            "overall_status": status,
        },

        "limitations": [
            "Classification reflects the pre-correction environment.",
            "Static imports do not establish that every import is used.",
            "Runtime candidates may include alternative backends.",
            "Installed packages are not automatically required.",
            "Transitive dependency relationships are not fully resolved.",
            "Minimal environment reproducibility has not been tested.",
            "Final requirements must be reassessed after notebook corrections."
        ]
    }

    SUMMARY.write_text(
        json.dumps(
            summary,
            indent=4,
            ensure_ascii=False,
            allow_nan=False
        ) + "\n",
        encoding="utf-8",
        newline="\n"
    )

    if read_json(SUMMARY.name) != summary:
        raise RuntimeError("Summary JSON readback failed.")

    # ========================================================
    # 8. Compact terminal output
    # ========================================================

    print("ENVIRONMENT DEPENDENCY CLASSIFICATION")
    print("=" * 60)

    print("Installed distributions:", len(installed))
    print("Audited direct distributions:", len(audited))
    print("Runtime dependency candidates:", len(runtime))
    print("Classification records:", len(register))

    print("-" * 60)

    for category, count in sorted(counts.items()):
        print(f"{category:<42} {count}")

    print("-" * 60)

    for name, result in checks.items():
        print(f"{name}: {'PASS' if result else 'FAIL'}")

    if missing_audited:
        print("Missing audited:", missing_audited)

    if unexpected_direct:
        print("Unexpected direct:", unexpected_direct)

    if missing_planned_direct:
        print("Missing planned:", missing_planned_direct)

    if version_mismatches:
        print("Version mismatches:", version_mismatches)

    print("=" * 60)
    print(f"Checks passed: {sum(checks.values())}/{len(checks)}")
    print("Overall:", status)
    print("Generated:", OUTPUT.name)
    print("Generated:", SUMMARY.name)

    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

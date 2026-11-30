
"""
Hamilton Transit Accessibility Capstone
Step 0.6.6.9 — Geospatial Validation Documentation

Consolidate previously generated geospatial validation evidence
without repeating functional tests or modifying analytical data.

Outputs:
    docs/environment/geospatial_dependency_validation.csv
    docs/environment/geospatial_environment_summary.json
"""

import csv
import hashlib
import json
import re

from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path


# ============================================================
# 1. Project configuration
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ENV_DIR = PROJECT_ROOT / "docs" / "environment"

CSV_OUTPUT = ENV_DIR / "geospatial_dependency_validation.csv"
JSON_OUTPUT = ENV_DIR / "geospatial_environment_summary.json"

SOURCE_FILES = {
    "imports": "geospatial_package_import_validation.csv",
    "libraries": "geospatial_library_versions.json",
    "backend": "geospatial_io_backend_validation.json",
    "crs": "geospatial_crs_validation.json",
    "geometry": "geospatial_geometry_validation.json",
    "shapefile": "geospatial_shapefile_validation.json",
    "geopackage": "geospatial_geopackage_validation.json",
}

REQUIREMENTS = [
    (1, "GeoPandas import and version", "imports"),
    (2, "Shapely import and version", "imports"),
    (3, "PyProj import and version", "imports"),
    (4, "Pyogrio import and version", "imports"),
    (5, "Supporting package imports and versions", "imports"),
    (6, "GDAL runtime version", "libraries"),
    (7, "GEOS runtime version", "libraries"),
    (8, "PROJ runtime version", "libraries"),
    (9, "Effective spatial I/O backend", "backend"),
    (10, "CRS identification", "crs"),
    (11, "Projected CRS units", "crs"),
    (12, "Forward CRS transformation", "crs"),
    (13, "Reverse CRS transformation", "crs"),
    (14, "Point geometry operations", "geometry"),
    (15, "Polygon geometry operations", "geometry"),
    (16, "Distance calculation", "geometry"),
    (17, "Buffer generation", "geometry"),
    (18, "Area calculation", "geometry"),
    (19, "Geometry intersection", "geometry"),
    (20, "Spatial joins", "geometry"),
    (21, "Nearest spatial joins", "geometry"),
    (22, "Spatial index functionality", "geometry"),
    (23, "Shapefile driver availability", "shapefile"),
    (24, "Project Shapefile reading", "shapefile"),
    (25, "GeoPackage driver availability", "geopackage"),
    (26, "GeoPackage writing", "geopackage"),
    (27, "GeoPackage reading", "geopackage"),
    (28, "Feature count preservation", "geopackage"),
    (29, "Attribute preservation", "geopackage"),
    (30, "CRS preservation", "geopackage"),
    (31, "Geometry preservation", "geopackage"),
    (32, "Arrow interoperability", "geopackage"),
]

IMPORT_GROUPS = {
    "GEO-01": ["geopandas"],
    "GEO-02": ["shapely"],
    "GEO-03": ["pyproj"],
    "GEO-04": ["pyogrio"],
    "GEO-05": ["pandas", "numpy", "pyarrow"],
}

# Expected diagnostic counts from the validation design.
# Exact identifiers are also checked where established.

EXPECTED_COUNTS = {
    "GEO-06": 1,
    "GEO-07": 1,
    "GEO-08": 1,
    "GEO-09": 11,
    "GEO-10": 2,
    "GEO-11": 2,
    "GEO-12": 3,
    "GEO-13": 3,
    "GEO-14": 2,
    "GEO-15": 2,
    "GEO-16": 2,
    "GEO-17": 3,
    "GEO-18": 2,
    "GEO-19": 3,
    "GEO-20": 4,
    "GEO-21": 3,
    "GEO-22": 3,
    "GEO-23": 2,
    "GEO-24": 18,
    "GEO-25": 2,
    "GEO-26": 3,
    "GEO-27": 3,
    "GEO-28": 2,
    "GEO-29": 5,
    "GEO-30": 2,
    "GEO-31": 3,
    "GEO-32": 4,
}

EXPECTED_VERSIONS = {
    "geopandas": "1.2.0",
    "shapely": "2.2.0",
    "pyproj": "3.8.0",
    "pyogrio": "0.13.0",
    "pandas": "2.3.3",
    "numpy": "2.3.5",
    "pyarrow": "26.0.1",
    "gdal": "3.12.4",
    "geos": "3.14.1",
    "proj": "9.8.1",
}


# ============================================================
# 2. General utilities
# ============================================================

def sha256_file(path):
    """Calculate a file fingerprint without modifying the file."""

    digest = hashlib.sha256()

    with path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)

    return digest.hexdigest()


def load_source(path):
    """Load the appropriate machine-readable evidence format."""

    if path.suffix.lower() == ".csv":
        with path.open(
            encoding="utf-8-sig",
            newline=""
        ) as file:
            return list(csv.DictReader(file))

    return json.loads(
        path.read_text(encoding="utf-8-sig")
    )


def normalize_status(value):
    """Normalize recorded validation decisions."""

    return str(value).strip().upper()


def walk_dicts(value):
    """Traverse nested documentation records."""

    if isinstance(value, dict):
        yield value

        for child in value.values():
            yield from walk_dicts(child)

    elif isinstance(value, list):
        for child in value:
            yield from walk_dicts(child)



def extract_checks(document):
    """
    Extract diagnostic records from supported evidence formats.

    Supports:
        1. List-based records containing an explicit check_id.
        2. Dictionary-based records keyed by diagnostic ID.

    Original validation documents remain unchanged.
    """

    records = []

    pattern = re.compile(
        r"(GEO-\d{2}(?:-[A-Z0-9-]+)?|SUP-[A-Z0-9-]+)"
    )

    for record in walk_dicts(document):

        # Format 1: Explicit diagnostic identifier.
        check_id = record.get("check_id")

        if (
            isinstance(check_id, str)
            and pattern.fullmatch(check_id)
            and "status" in record
        ):
            records.append(record.copy())

    # Format 2: Diagnostic identifiers stored as dictionary
    # keys within the validation_checks container.
    validation_checks = document.get(
        "validation_checks", {}
    )

    if isinstance(validation_checks, dict):

        for check_id, details in validation_checks.items():

            if not (
                isinstance(check_id, str)
                and pattern.fullmatch(check_id)
                and isinstance(details, dict)
                and "status" in details
            ):
                continue

            # Records with explicit IDs were already handled.
            if "check_id" in details:

                if details["check_id"] != check_id:
                    raise ValueError(
                        f"Conflicting diagnostic identifiers: "
                        f"{check_id} and {details['check_id']}"
                    )

                continue

            normalized_record = details.copy()
            normalized_record["check_id"] = check_id

            records.append(normalized_record)

    return records


def source_summary_status(document):
    """Read a recorded overall status when available."""

    summary = document.get("validation_summary", {})

    if isinstance(summary, dict):
        return normalize_status(
            summary.get("overall_status", "")
        )

    return ""


# ============================================================
# 3. Load and fingerprint source documentation
# ============================================================

def load_evidence():
    documents = {}
    fingerprints = {}

    for key, filename in SOURCE_FILES.items():
        path = ENV_DIR / filename

        if not path.is_file():
            raise FileNotFoundError(
                f"Required source document missing: {filename}"
            )

        fingerprints[key] = {
            "file": filename,
            "size_bytes": path.stat().st_size,
            "sha256": sha256_file(path),
        }

        documents[key] = load_source(path)

    return documents, fingerprints


# ============================================================
# 4. Consolidate formal validation requirements
# ============================================================

def build_register(documents):
    register = []

    import_rows = documents["imports"]

    for number, description, source_key in REQUIREMENTS:

        formal_id = f"GEO-{number:02d}"
        document = documents[source_key]
        notes = []

        if source_key == "imports":

            expected_packages = IMPORT_GROUPS[formal_id]

            related = [
                row for row in import_rows
                if row.get("distribution", "").lower()
                in expected_packages
            ]

            observed_packages = [
                row.get("distribution", "").lower()
                for row in related
            ]

            expected_count = len(expected_packages)

            evidence_ids = observed_packages

            statuses = [
                normalize_status(
                    row.get("overall_status", "")
                )
                for row in related
            ]

            complete = (
                set(observed_packages) == set(expected_packages)
                and len(related) == expected_count
            )

        else:

            expected_count = EXPECTED_COUNTS[formal_id]

            related = [
                record
                for record in extract_checks(document)
                if record["check_id"] == formal_id
                or record["check_id"].startswith(formal_id + "-")
            ]

            evidence_ids = [
                record["check_id"]
                for record in related
            ]

            statuses = [
                normalize_status(
                    record.get("status", "")
                )
                for record in related
            ]

            complete = (
                len(related) == expected_count
                and len(set(evidence_ids)) == expected_count
            )

            # Verify exact alphabetical diagnostic IDs for
            # stages where the naming convention is established.
            if source_key in {
                "backend", "crs", "geometry", "geopackage"
            }:
                expected_ids = {
                    f"{formal_id}-{chr(65 + i)}"
                    for i in range(expected_count)
                }

                complete = (
                    complete
                    and set(evidence_ids) == expected_ids
                )

            # Reconcile the source's formal decision, if recorded.
            formal_records = document.get(
                "formal_validation_checks", {}
            )

            if isinstance(formal_records, dict):
                decision = formal_records.get(formal_id)

                if isinstance(decision, dict):

                    if normalize_status(
                        decision.get("status", "")
                    ) != "PASS":
                        complete = False
                        notes.append("Source formal decision not PASS")

                    for field in (
                        "expected_subchecks",
                        "executed_subchecks"
                    ):
                        if field in decision:
                            if decision[field] != expected_count:
                                complete = False
                                notes.append(
                                    f"Source {field} mismatch"
                                )

            overall = source_summary_status(document)

            if overall and overall not in {
                "PASS", "REVIEW_REQUIRED"
            }:
                complete = False
                notes.append(
                    f"Source summary status: {overall}"
                )

        passed_count = statuses.count("PASS")

        passed = (
            complete
            and passed_count == expected_count
        )

        if not complete:
            notes.append(
                "Diagnostic evidence incomplete or inconsistent"
            )

        if passed_count != expected_count:
            notes.append("Not all expected diagnostics passed")

        register.append({
            "check_id": formal_id,
            "validation_requirement": description,
            "source_document": SOURCE_FILES[source_key],
            "expected_diagnostics": expected_count,
            "observed_diagnostics": len(related),
            "passed_diagnostics": passed_count,
            "evidence_identifiers": "; ".join(evidence_ids),
            "status": "PASS" if passed else "REVIEW_REQUIRED",
            "notes": "; ".join(notes),
        })

    return register


# ============================================================
# 5. Software version reconciliation
# ============================================================

def reconcile_versions(documents):
    observations = defaultdict(list)

    for row in documents["imports"]:

        package = row.get("distribution", "").lower()

        if package not in EXPECTED_VERSIONS:
            continue

        for field in (
            "installed_version",
            "imported_version"
        ):
            value = row.get(field)

            if value:
                observations[package].append({
                    "source": SOURCE_FILES["imports"],
                    "field": field,
                    "version": str(value),
                })

    # Recognize explicitly named version fields and
    # software-version dictionaries in the JSON evidence.

    for source_key, document in documents.items():

        if source_key == "imports":
            continue

        for record in walk_dicts(document):

            for package in EXPECTED_VERSIONS:

                for field in (
                    f"{package}_version",
                    f"{package}_runtime_version",
                    f"{package}_version_string"
                ):
                    value = record.get(field)

                    if isinstance(value, (str, int, float)):
                        observations[package].append({
                            "source": SOURCE_FILES[source_key],
                            "field": field,
                            "version": str(value),
                        })

            for container in (
                "software_versions",
                "package_versions",
                "python_package_versions"
            ):

                version_data = record.get(container)

                if not isinstance(version_data, dict):
                    continue

                for package, value in version_data.items():

                    package = package.lower()

                    if (
                        package in EXPECTED_VERSIONS
                        and isinstance(value, str)
                    ):
                        observations[package].append({
                            "source": SOURCE_FILES[source_key],
                            "field": f"{container}.{package}",
                            "version": value,
                        })

    results = {}

    for package, expected in EXPECTED_VERSIONS.items():

        records = observations.get(package, [])

        versions = sorted({
            record["version"]
            for record in records
        })

        passed = bool(versions) and versions == [expected]

        results[package] = {
            "expected_version": expected,
            "observed_versions": versions,
            "observations": records,
            "status": "PASS" if passed else "REVIEW_REQUIRED",
        }

    return results


# ============================================================
# 6. Preserve source data-quality findings
# ============================================================

def extract_quality_findings(document):
    """
    Preserve recorded Shapefile quality findings without
    interpreting them as environment compatibility failures.
    """

    findings = []

    for record in walk_dicts(document):

        for key in (
            "data_quality_findings",
            "source_data_quality_findings"
        ):
            value = record.get(key)

            if isinstance(value, list):
                findings.extend(value)

            elif isinstance(value, dict):
                findings.extend(value.values())

    # Remove identical repeated records, preserving content.
    unique = {}

    for finding in findings:

        key = json.dumps(
            finding,
            sort_keys=True,
            ensure_ascii=False
        )

        unique[key] = finding

    return list(unique.values())


# ============================================================
# 7. Consolidation and documentation verification
# ============================================================

def main():

    documents, fingerprints = load_evidence()

    register = build_register(documents)

    versions = reconcile_versions(documents)

    quality_findings = extract_quality_findings(
        documents["shapefile"]
    )

    expected_ids = {
        f"GEO-{number:02d}"
        for number in range(1, 33)
    }

    observed_ids = [
        row["check_id"]
        for row in register
    ]

    passed_formal = sum(
        row["status"] == "PASS"
        for row in register
    )

    unchanged = all(
        sha256_file(ENV_DIR / metadata["file"])
        == metadata["sha256"]
        for metadata in fingerprints.values()
    )

    documentation_checks = {
        "DOC-GEO-01": len(fingerprints) == 7,
        "DOC-GEO-02": len(documents) == 7,
        "DOC-GEO-03": set(observed_ids) == expected_ids,
        "DOC-GEO-04": len(observed_ids) == len(set(observed_ids)),
        "DOC-GEO-05": passed_formal == 32,
        "DOC-GEO-06": all(
            result["status"] == "PASS"
            for result in versions.values()
        ),
        "DOC-GEO-07": len(quality_findings) == 2,
        "DOC-GEO-08": unchanged,
    }

    # Export the consolidated formal register using
    # consistent UTF-8 encoding and LF line endings.

    with CSV_OUTPUT.open(
        "w",
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(register[0]),
            lineterminator="\n"
        )

        writer.writeheader()
        writer.writerows(register)

    # Independently read the generated CSV.

    with CSV_OUTPUT.open(
        encoding="utf-8",
        newline=""
    ) as file:

        recovered_register = list(
            csv.DictReader(file)
        )

    expected_csv = [
        {
            key: str(value)
            for key, value in row.items()
        }
        for row in register
    ]

    documentation_checks["DOC-GEO-09"] = (
        recovered_register == expected_csv
    )

    summary = {
        "project": "Hamilton Transit Accessibility",
        "validation_step": "0.6.6.9",
        "captured_at_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "methodology": (
            "Consolidation of previously recorded validation evidence. "
            "No functional geospatial tests were rerun."
        ),
        "source_documents": fingerprints,
        "software_version_reconciliation": versions,
        "formal_validation_register": register,
        "source_data_quality_findings": quality_findings,
        "data_quality_disposition": {
            "responsible_work_package": "Work Package 1",
            "responsible_notebook": (
                "07_census_geography_validation.ipynb"
            ),
            "status": "REVIEW_REQUIRED",
            "source_geometries_modified": False,
        },
        "consolidated_register": {
            "file": CSV_OUTPUT.name,
            "sha256": sha256_file(CSV_OUTPUT),
            "record_count": len(register),
        },
        "documentation_checks": {},
        "validation_summary": {},
    }

    def write_summary():

        summary["documentation_checks"] = {
            key: "PASS" if passed else "FAIL"
            for key, passed in documentation_checks.items()
        }

        summary["validation_summary"] = {
            "source_documents": len(documents),
            "formal_requirements": len(register),
            "formal_requirements_passed": passed_formal,
            "formal_requirements_requiring_review": (
                len(register) - passed_formal
            ),
            "documentation_checks_expected": 10,
            "documentation_checks_executed": len(
                documentation_checks
            ),
            "documentation_checks_passed": sum(
                documentation_checks.values()
            ),
            "source_data_quality_findings": len(
                quality_findings
            ),
            "source_data_quality_status": "REVIEW_REQUIRED",
            "source_documents_unchanged": unchanged,
            "overall_status": (
                "PASS"
                if len(documentation_checks) == 10
                and all(documentation_checks.values())
                else "REVIEW_REQUIRED"
            ),
        }

        JSON_OUTPUT.write_text(
            json.dumps(
                summary,
                indent=4,
                ensure_ascii=False,
                allow_nan=False
            ) + "\n",
            encoding="utf-8",
            newline="\n"
        )

    # Write and verify the JSON before recording its readback.

    write_summary()

    recovered_summary = json.loads(
        JSON_OUTPUT.read_text(encoding="utf-8")
    )

    documentation_checks["DOC-GEO-10"] = (
        recovered_summary == summary
    )

    write_summary()

    # Verify the final serialized version as well.

    final_readback = json.loads(
        JSON_OUTPUT.read_text(encoding="utf-8")
    )

    if final_readback != summary:
        raise RuntimeError(
            "Final JSON documentation readback mismatch"
        )

    # ========================================================
    # 8. Compact terminal output
    # ========================================================

    print("GEOSPATIAL DOCUMENTATION CONSOLIDATION")
    print("=" * 65)

    for key, value in summary["validation_summary"].items():
        print(f"{key}: {value}")

    print("-" * 65)

    for key, passed in documentation_checks.items():
        print(f"{key}: {'PASS' if passed else 'FAIL'}")

    # Display detailed evidence only where review is required.

    for row in register:
        if row["status"] != "PASS":
            print(
                "REVIEW:",
                row["check_id"],
                row["notes"],
                f"Observed={row['observed_diagnostics']}",
                f"Expected={row['expected_diagnostics']}"
            )

    for package, result in versions.items():
        if result["status"] != "PASS":
            print(
                "VERSION REVIEW:",
                package,
                result["observed_versions"]
            )

    print("-" * 65)
    print("Generated:", CSV_OUTPUT.relative_to(PROJECT_ROOT))
    print("Generated:", JSON_OUTPUT.relative_to(PROJECT_ROOT))

    return (
        0
        if summary["validation_summary"]["overall_status"] == "PASS"
        else 1
    )


if __name__ == "__main__":
    raise SystemExit(main())

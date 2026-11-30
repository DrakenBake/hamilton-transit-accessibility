
"""
Hamilton Transit Accessibility Capstone
Step 0.6.9 — Independent Environment Documentation Validation

Validate the preserved pre-correction environment evidence,
consolidated documentation, manifest integrity, provenance,
privacy, portability and Git readiness.

The original documentation generation script is not imported
or executed.

Only the two independent validation reports are written.
"""

import csv
import json
import hashlib
import re
import subprocess

from pathlib import Path
from collections import Counter
from datetime import datetime, timezone


# ============================================================
# 1. Project configuration
# ============================================================

ROOT = Path(__file__).resolve().parents[1]
ENV = ROOT / "docs" / "environment"

PROJECT = "Hamilton Transit Accessibility"

MANIFEST = ENV / "environment_manifest.json"

REGISTER_OUTPUT = (
    ENV / "environment_documentation_validation.csv"
)

SUMMARY_OUTPUT = (
    ENV / "environment_documentation_validation_summary.json"
)

REPORT_NAMES = {
    REGISTER_OUTPUT.name,
    SUMMARY_OUTPUT.name,
}

EXPECTED_SOURCE_NAMES = {
    "environment_snapshot.txt",
    "installed_packages.csv",
    "installed_packages_raw.txt",
    "pip_check_report.txt",
    "notebook_inventory.csv",
    "notebook_inventory_validation.csv",
    "notebook_dependency_inventory.csv",
    "notebook_dependency_summary.csv",
    "notebook_runtime_dependencies.csv",
    "notebook_dependency_audit_issues.csv",
    "notebook_dependency_validation.csv",
    "geospatial_package_import_validation.csv",
    "geospatial_library_versions.json",
    "geospatial_io_backend_validation.json",
    "geospatial_crs_validation.json",
    "geospatial_geometry_validation.json",
    "geospatial_shapefile_validation.json",
    "geospatial_geopackage_validation.json",
    "geospatial_dependency_validation.csv",
    "geospatial_environment_summary.json",
    "geospatial_readiness_approval.json",
    "dependency_classification.csv",
    "dependency_classification_summary.json",
}

EXPECTED_CONSOLIDATED_NAMES = {
    "system_environment.json",
    "hardware_specifications.json",
    "environment_validation_summary.csv",
    "environment_notes.md",
}

EXPECTED_BASELINE_NAMES = (
    EXPECTED_SOURCE_NAMES
    | EXPECTED_CONSOLIDATED_NAMES
    | {MANIFEST.name}
)

EXPECTED_STATUS_COUNTS = {
    "PASS": 19,
    "REVIEW_REQUIRED": 1,
    "NOT_TESTED": 3,
}

EXPECTED_DEFERRED = {
    "ENV-20": (
        "REVIEW_REQUIRED",
        "DEFERRED_WORK_PACKAGE_1"
    ),
    "ENV-21": (
        "NOT_TESTED",
        "DEFERRED_FINAL_VERIFICATION"
    ),
    "ENV-22": (
        "NOT_TESTED",
        "DEFERRED_FINAL_VERIFICATION"
    ),
    "ENV-23": (
        "NOT_TESTED",
        "DEFERRED_WORK_PACKAGE_5"
    ),
}


# ============================================================
# 2. General utilities
# ============================================================

def sha256_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):

    def reject_constant(value):
        raise ValueError(
            f"Non-standard JSON constant: {value}"
        )

    return json.loads(
        path.read_text(encoding="utf-8-sig"),
        parse_constant=reject_constant
    )


def read_csv(path):
    with path.open(
        encoding="utf-8-sig",
        newline=""
    ) as file:
        return list(csv.DictReader(file))


def normalize_package(name):
    return re.sub(
        r"[-_.]+",
        "-",
        name.strip().lower()
    )


def relative_path(path):
    return path.relative_to(ROOT).as_posix()


def run_git(*arguments):
    return subprocess.run(
        ["git", *arguments],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False
    )


def safe_project_path(value):
    """
    Reject absolute paths and traversal outside the project.
    Resolve paths before opening manifest-referenced files.
    """

    if not isinstance(value, str) or not value:
        raise ValueError("Invalid manifest path.")

    if (
        "\\" in value
        or value.startswith("/")
        or re.match(r"^[A-Za-z]:", value)
        or ".." in value.split("/")
    ):
        raise ValueError("Non-portable manifest path.")

    candidate = (ROOT / value).resolve()

    if not candidate.is_relative_to(ROOT.resolve()):
        raise ValueError("Path outside project root.")

    return candidate


def write_json(path, data):
    path.write_text(
        json.dumps(
            data,
            indent=4,
            ensure_ascii=False,
            allow_nan=False
        ) + "\n",
        encoding="utf-8",
        newline="\n"
    )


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
# 3. Validation workflow
# ============================================================

def main():

    generated_at = datetime.now(
        timezone.utc
    ).isoformat()

    checks = []

    def add(
        check_id,
        category,
        description,
        expected,
        observed,
        passed,
        evidence,
        notes=""
    ):

        checks.append({
            "check_id": check_id,
            "category": category,
            "description": description,
            "expected": str(expected),
            "observed": str(observed),
            "status": (
                "PASS" if passed
                else "REVIEW_REQUIRED"
            ),
            "evidence": evidence,
            "notes": notes,
        })

    # ========================================================
    # 4. Manifest completeness and uniqueness
    # ========================================================

    actual_names = {
        path.name
        for path in ENV.iterdir()
        if path.is_file()
        and path.name not in REPORT_NAMES
    }

    missing = sorted(
        EXPECTED_BASELINE_NAMES - actual_names
    )

    unexpected = sorted(
        actual_names - EXPECTED_BASELINE_NAMES
    )

    add(
        "DOC-01",
        "Completeness",
        "Baseline documentation inventory",
        "28 expected files; no missing or unexpected files",
        (
            f"{len(actual_names)} files; "
            f"missing={missing}; "
            f"unexpected={unexpected}"
        ),
        actual_names == EXPECTED_BASELINE_NAMES,
        "docs/environment/"
    )

    if missing:
        raise FileNotFoundError(
            f"Missing baseline evidence: {missing}"
        )

    original_fingerprints = {
        name: sha256_file(ENV / name)
        for name in EXPECTED_BASELINE_NAMES
    }

    manifest = read_json(MANIFEST)
    entries = manifest["files"]

    expected_paths = {
        f"docs/environment/{name}"
        for name in (
            EXPECTED_SOURCE_NAMES
            | EXPECTED_CONSOLIDATED_NAMES
        )
    }

    manifest_paths = [
        item["path"]
        for item in entries
    ]

    add(
        "DOC-02",
        "Manifest",
        "Manifest entry count and metadata",
        "23 source; 4 consolidated; 27 fingerprinted",
        (
            f"{manifest['source_document_count']} source; "
            f"{manifest['consolidated_document_count']} "
            "consolidated; "
            f"{len(entries)} entries"
        ),
        (
            manifest["source_document_count"] == 23
            and manifest["consolidated_document_count"] == 4
            and manifest["manifest_file_count"] == 27
            and len(entries) == 27
        ),
        MANIFEST.name
    )

    add(
        "DOC-03",
        "Manifest",
        "Unique manifest paths",
        "27 unique paths",
        len(set(manifest_paths)),
        len(manifest_paths) == len(set(manifest_paths)) == 27,
        MANIFEST.name
    )

    add(
        "DOC-04",
        "Manifest",
        "Manifest coverage",
        "Exact expected documentation paths",
        (
            f"Missing: "
            f"{len(expected_paths - set(manifest_paths))}; "
            f"unexpected: "
            f"{len(set(manifest_paths) - expected_paths)}"
        ),
        set(manifest_paths) == expected_paths,
        MANIFEST.name
    )

    add(
        "DOC-05",
        "Manifest",
        "Manifest self-reference exclusion",
        "Manifest excluded from its own fingerprints",
        manifest["manifest_self_checksum_included"],
        (
            manifest["manifest_self_checksum_included"]
            is False
            and relative_path(MANIFEST)
            not in manifest_paths
        ),
        MANIFEST.name
    )

    # ========================================================
    # 5. Independent checksum verification
    # ========================================================

    path_failures = []
    size_failures = []
    checksum_failures = []
    verified_paths = []

    for item in entries:

        try:
            path = safe_project_path(item["path"])

            if not path.is_file():
                raise FileNotFoundError(path.name)

        except (ValueError, OSError):
            path_failures.append(item["path"])
            continue

        verified_paths.append(item["path"])

        if path.stat().st_size != item["size_bytes"]:
            size_failures.append(item["path"])

        expected_hash = item["sha256"]

        if (
            not re.fullmatch(
                r"[0-9a-f]{64}",
                expected_hash
            )
            or sha256_file(path) != expected_hash
        ):
            checksum_failures.append(item["path"])

    add(
        "DOC-06",
        "Integrity",
        "Manifest path availability and safety",
        "27 valid project-relative paths",
        (
            f"{len(verified_paths)}/27 valid; "
            f"failures={path_failures}"
        ),
        len(verified_paths) == 27 and not path_failures,
        MANIFEST.name
    )

    add(
        "DOC-07",
        "Integrity",
        "Independent file size reconciliation",
        "27/27",
        f"Failures: {size_failures}",
        len(verified_paths) == 27 and not size_failures,
        MANIFEST.name
    )

    add(
        "DOC-08",
        "Integrity",
        "Independent SHA-256 verification",
        "27/27",
        f"Failures: {checksum_failures}",
        (
            manifest["checksum_algorithm"] == "SHA-256"
            and len(verified_paths) == 27
            and not checksum_failures
        ),
        MANIFEST.name
    )

    script_record = manifest["generation_script"]

    try:
        generation_script = safe_project_path(
            script_record["path"]
        )

        script_valid = (
            script_record["path"]
            == "scripts/capture_environment.py"
            and generation_script.is_file()
            and generation_script.stat().st_size
            == script_record["size_bytes"]
            and sha256_file(generation_script)
            == script_record["sha256"]
        )

    except (ValueError, OSError):
        script_valid = False

    add(
        "DOC-09",
        "Integrity",
        "Generation script fingerprint",
        "Exact size and SHA-256 match",
        script_valid,
        script_valid,
        "scripts/capture_environment.py"
    )

    # ========================================================
    # 6. Document parsing and specification reconciliation
    # ========================================================

    json_files = sorted(
        name
        for name in EXPECTED_BASELINE_NAMES
        if name.endswith(".json")
    )

    json_failures = []

    for name in json_files:
        try:
            read_json(ENV / name)
        except (OSError, ValueError):
            json_failures.append(name)

    add(
        "DOC-10",
        "Document structure",
        "Strict JSON parsing",
        "12/12 valid JSON documents",
        f"Failures: {json_failures}",
        len(json_files) == 12 and not json_failures,
        "Environment JSON documentation"
    )

    system = read_json(
        ENV / "system_environment.json"
    )

    hardware = read_json(
        ENV / "hardware_specifications.json"
    )

    installed = read_csv(
        ENV / "installed_packages.csv"
    )

    package_versions = {}

    for row in installed:

        fields = {
            key.strip().lower(): value
            for key, value in row.items()
        }

        name = fields.get("name") or fields.get("package")
        version = fields.get("version")

        if not name or not version:
            raise ValueError(
                "Unexpected package inventory schema."
            )

        package_versions[
            normalize_package(name)
        ] = version

    add(
        "DOC-11",
        "Package inventory",
        "Installed package inventory reconciliation",
        "146 unique installed distributions",
        (
            f"{len(installed)} records; "
            f"{len(package_versions)} unique"
        ),
        (
            len(installed)
            == len(package_versions)
            == system["installed_distribution_count"]
            == 146
        ),
        "installed_packages.csv; system_environment.json"
    )

    software_mismatches = []

    for name, version in (
        system["notebook_software"].items()
    ):

        if (
            package_versions.get(
                normalize_package(name)
            ) != version
        ):
            software_mismatches.append(name)

    add(
        "DOC-12",
        "Software specifications",
        "Notebook software version reconciliation",
        "13 recorded package versions agree",
        (
            f"{len(system['notebook_software'])} entries; "
            f"mismatches={software_mismatches}"
        ),
        (
            len(system["notebook_software"]) == 13
            and not software_mismatches
        ),
        "system_environment.json; installed_packages.csv"
    )

    python = system["python"]
    os_info = system["operating_system"]

    system_checks = {
        "python_version":
            python["version"] == "3.13.17",

        "implementation":
            python["implementation"] == "CPython",

        "virtual_environment":
            python["virtual_environment"]
            == "hamilton-transit",

        "interpreter_consistency":
            python[
                "terminal_notebook_interpreter_consistency"
            ] == "PASS",

        "operating_system":
            os_info["name"] == "Windows 11 Home",

        "os_build":
            os_info["reported_version"] == "10.0.26300",

        "architecture":
            python["architecture"]
            == os_info["architecture"]
            == "AMD64",

        "bitness":
            python["bitness"] == os_info["bitness"] == 64,
    }

    add(
        "DOC-13",
        "System specifications",
        "Recorded system baseline reconciliation",
        "8/8 historical baseline values",
        (
            f"{sum(system_checks.values())}/"
            f"{len(system_checks)}"
        ),
        all(system_checks.values()),
        "system_environment.json",
        "Consistency with recorded historical values; "
        "not a new system measurement"
    )

    processor = hardware["processor"]
    memory = hardware["memory"]
    storage = hardware["storage"]

    hardware_checks = {
        "processor":
            processor["model"] == "Intel Core i5-8250U",

        "physical_cores":
            processor["physical_cores"] == 4,

        "logical_processors":
            processor["logical_processors"] == 8,

        "installed_memory":
            memory["installed_ram_gib"] == 8,

        "os_reported_memory":
            memory["os_reported_total_memory_gib"] == 7.89,

        "memory_speed":
            memory["reported_speed_mhz"] == 2400,

        "internal_storage":
            storage["internal_system_storage"]["type"]
            == "SATA SSD",

        "external_storage":
            storage["external_project_storage"]["type"]
            == "USB HDD",

        "graphics":
            hardware["graphics"]["adapter"]
            == "Intel UHD Graphics 620",

        "gpu_acceleration_not_established":
            hardware["graphics"][
                "gpu_acceleration_established"
            ] is False,
    }

    add(
        "DOC-14",
        "Hardware specifications",
        "Recorded hardware baseline reconciliation",
        "10/10 historical baseline values",
        (
            f"{sum(hardware_checks.values())}/"
            f"{len(hardware_checks)}"
        ),
        all(hardware_checks.values()),
        "hardware_specifications.json",
        "Historical transcription; not independent "
        "hardware recapture"
    )

    # ========================================================
    # 7. Notebook and dependency evidence reconciliation
    # ========================================================

    inventory = read_csv(
        ENV / "notebook_inventory.csv"
    )

    notebook_audit = read_csv(
        ENV / "notebook_dependency_validation.csv"
    )

    active = [
        row for row in inventory
        if row["audit_scope"] == "Included"
    ]

    excluded = [
        row for row in inventory
        if row["audit_scope"] == "Excluded"
    ]

    active_names = {
        row["notebook_name"]
        for row in active
    }

    audited_names = {
        Path(
            row["notebook"].replace("\\", "/")
        ).name
        for row in notebook_audit
    }

    add(
        "DOC-15",
        "Notebook evidence",
        "Active and audited notebook reconciliation",
        "14 inventoried; 13 active; 1 excluded; 13 audited",
        (
            f"{len(inventory)} inventoried; "
            f"{len(active)} active; "
            f"{len(excluded)} excluded; "
            f"{len(notebook_audit)} audited"
        ),
        (
            len(inventory) == 14
            and len(active) == 13
            and len(excluded) == 1
            and len(active_names) == 13
            and len(notebook_audit) == 13
            and active_names == audited_names
            and excluded[0]["notebook_name"]
            == "Milestone_3_Technical_Analysis.ipynb"
            and all(
                row["status"] == "PASS"
                for row in notebook_audit
            )
        ),
        "notebook_inventory.csv; "
        "notebook_dependency_validation.csv"
    )

    code_cells = sum(
        int(row["code_cells"])
        for row in notebook_audit
    )

    parsed_cells = sum(
        int(row["parsed_cells"])
        for row in notebook_audit
    )

    imports = sum(
        int(row["import_occurrences"])
        for row in notebook_audit
    )

    add(
        "DOC-16",
        "Notebook evidence",
        "Notebook code and import accounting",
        "687 parsed cells; 329 imports",
        f"{parsed_cells}/{code_cells} cells; {imports} imports",
        parsed_cells == code_cells == 687 and imports == 329,
        "notebook_dependency_validation.csv",
        "Static code accounting does not certify execution"
    )

    direct = read_csv(
        ENV / "notebook_dependency_summary.csv"
    )

    runtime = read_csv(
        ENV / "notebook_runtime_dependencies.csv"
    )

    issues = read_csv(
        ENV / "notebook_dependency_audit_issues.csv"
    )

    add(
        "DOC-17",
        "Notebook evidence",
        "Dependency audit completeness",
        "14 direct; 36 runtime candidates; 0 audit issues",
        (
            f"{len(direct)} direct; "
            f"{len(runtime)} runtime; "
            f"{len(issues)} issues"
        ),
        len(direct) == 14 and len(runtime) == 36
        and len(issues) == 0,
        "Notebook dependency audit evidence"
    )

    classification = read_json(
        ENV / "dependency_classification_summary.json"
    )

    dependency_rows = read_csv(
        ENV / "dependency_classification.csv"
    )

    dependency_counts = dict(Counter(
        row["classification"]
        for row in dependency_rows
    ))

    expected_dependency_counts = {
        "INSTALLED_NOT_DIRECTLY_IDENTIFIED": 121,
        "NATIVE_REQUIRED": 3,
        "NOT_REQUIRED": 6,
        "OPTIONAL_PROFILING": 1,
        "REQUIRED_DIRECT": 12,
        "REQUIRED_IMPLICIT": 1,
        "SUPPORTING_CANDIDATE": 3,
        "SUPPORTING_NOTEBOOK": 8,
    }

    add(
        "DOC-18",
        "Dependency classification",
        "Classification count and category reconciliation",
        "155 records; eight expected categories",
        dependency_counts,
        (
            len(dependency_rows) == 155
            and classification["classification_records"] == 155
            and dependency_counts
            == classification["classification_counts"]
            == expected_dependency_counts
        ),
        "dependency_classification.csv; "
        "dependency_classification_summary.json"
    )

    candidate_counts = (
        len(classification["core_requirements_candidates"]),
        len(classification["notebook_requirements_candidates"]),
        len(classification["profiling_requirements_candidates"])
    )

    add(
        "DOC-19",
        "Dependency classification",
        "Explicit requirements candidates",
        "13 core; 8 notebook; 1 profiling",
        candidate_counts,
        candidate_counts == (13, 8, 1),
        "dependency_classification_summary.json",
        "Candidates remain provisional until final execution"
    )

    classification_checks = classification[
        "validation_checks"
    ]

    add(
        "DOC-20",
        "Dependency classification",
        "Original classification validation results",
        "13/13 PASS",
        (
            f"{sum(value == 'PASS' for value in classification_checks.values())}"
            f"/{len(classification_checks)}"
        ),
        (
            len(classification_checks) == 13
            and all(
                value == "PASS"
                for value in classification_checks.values()
            )
            and classification["validation_summary"][
                "overall_status"
            ] == "PASS"
        ),
        "dependency_classification_summary.json"
    )

    # ========================================================
    # 8. Geospatial readiness and validation register
    # ========================================================

    geo = read_json(
        ENV / "geospatial_environment_summary.json"
    )

    approval = read_json(
        ENV / "geospatial_readiness_approval.json"
    )

    geo_register = read_csv(
        ENV / "geospatial_dependency_validation.csv"
    )

    geo_ids = {
        row["check_id"]
        for row in geo_register
    }

    add(
        "DOC-21",
        "Geospatial validation",
        "Formal geospatial validation requirements",
        "GEO-01 through GEO-32; all PASS",
        (
            f"{sum(row['status'] == 'PASS' for row in geo_register)}"
            f"/{len(geo_register)}"
        ),
        (
            len(geo_register) == 32
            and geo_ids == {
                f"GEO-{number:02d}"
                for number in range(1, 33)
            }
            and all(
                row["status"] == "PASS"
                for row in geo_register
            )
        ),
        "geospatial_dependency_validation.csv"
    )

    add(
        "DOC-22",
        "Geospatial validation",
        "Geospatial software version reconciliation",
        "Consolidated versions equal source evidence",
        (
            f"{len(geo['software_version_reconciliation'])} "
            "software entries"
        ),
        (
            system["geospatial_environment"][
                "software_versions"
            ] == geo["software_version_reconciliation"]
            and len(
                geo["software_version_reconciliation"]
            ) == 10
            and all(
                item["status"] == "PASS"
                for item in geo[
                    "software_version_reconciliation"
                ].values()
            )
        ),
        "system_environment.json; "
        "geospatial_environment_summary.json"
    )

    add(
        "DOC-23",
        "Geospatial readiness",
        "Readiness approval reconciliation",
        "APPROVED; 15/15 readiness checks",
        (
            f"{approval['environment_readiness']}; "
            f"{approval['readiness_checks_passed']}/"
            f"{approval['readiness_checks_total']}"
        ),
        (
            approval["environment_readiness"]
            == manifest["geospatial_readiness"]
            == system["geospatial_environment"]["readiness"]
            == "APPROVED"
            and approval["readiness_checks_passed"]
            == approval["readiness_checks_total"]
            == 15
        ),
        "geospatial_readiness_approval.json"
    )

    register = read_csv(
        ENV / "environment_validation_summary.csv"
    )

    register_ids = [
        row["validation_id"]
        for row in register
    ]

    status_counts = dict(Counter(
        row["status"]
        for row in register
    ))

    add(
        "DOC-24",
        "Consolidated register",
        "Validation register identifiers",
        "23 unique ENV identifiers",
        (
            f"{len(register)} records; "
            f"{len(set(register_ids))} unique"
        ),
        (
            len(register) == 23
            and set(register_ids) == {
                f"ENV-{number:02d}"
                for number in range(1, 24)
            }
        ),
        "environment_validation_summary.csv"
    )

    add(
        "DOC-25",
        "Consolidated register",
        "Validation status reconciliation",
        EXPECTED_STATUS_COUNTS,
        status_counts,
        (
            status_counts
            == manifest["validation_register"]["status_counts"]
            == EXPECTED_STATUS_COUNTS
            and manifest["validation_register"][
                "record_count"
            ] == 23
            and not manifest["validation_register"][
                "unexpected_failures"
            ]
        ),
        "environment_validation_summary.csv; "
        "environment_manifest.json"
    )

    register_by_id = {
        row["validation_id"]: row
        for row in register
    }

    deferred_actual = {
        row["validation_id"]: (
            row["status"],
            row["disposition"]
        )
        for row in register
        if row["status"] != "PASS"
    }

    add(
        "DOC-26",
        "Deferred assessments",
        "Deferred assessment preservation",
        "Exact four expected unresolved assessments",
        deferred_actual,
        deferred_actual == EXPECTED_DEFERRED,
        "environment_validation_summary.csv"
    )

    env06 = register_by_id["ENV-06"]

    add(
        "DOC-27",
        "Consolidated register",
        "Corrected ENV-06 record preserved",
        "PASS; 12/12 scope checks",
        env06["observed_result"],
        (
            env06["status"] == "PASS"
            and env06["expected_result"]
            == env06["observed_result"]
            and "12/12 scope checks passed"
            in env06["observed_result"]
        ),
        "environment_validation_summary.csv"
    )

    # ========================================================
    # 9. Provenance and unresolved findings
    # ========================================================

    findings = approval[
        "outstanding_data_quality_findings"
    ]

    add(
        "DOC-28",
        "Data quality",
        "Outstanding source geometry findings retained",
        "Two findings; REVIEW_REQUIRED",
        (
            f"{len(findings)} findings; "
            f"{approval['source_data_quality_status']}"
        ),
        (
            len(findings) == 2
            and approval["source_data_quality_status"]
            == manifest["source_data_quality_status"]
            == "REVIEW_REQUIRED"
            and register_by_id["ENV-20"]["status"]
            == "REVIEW_REQUIRED"
        ),
        "geospatial_readiness_approval.json"
    )

    add(
        "DOC-29",
        "Provenance",
        "Historical system and hardware provenance",
        "Historical observations; no live recapture",
        (
            f"System: {system['observation_date_local']}; "
            f"hardware: {hardware['observation_date_local']}"
        ),
        (
            system["observation_date_local"]
            == hardware["observation_date_local"]
            == manifest["environment_baseline_date_local"]
            == "2026-11-29"
            and system["provenance"][
                "historical_terminal_transcription"
            ] is True
            and hardware["provenance"][
                "historical_terminal_transcription"
            ] is True
            and system["provenance"][
                "live_system_recapture_performed"
            ] is False
            and hardware["provenance"][
                "live_hardware_recapture_performed"
            ] is False
        ),
        "system_environment.json; "
        "hardware_specifications.json"
    )

    add(
        "DOC-30",
        "Provenance",
        "Reproducibility limitations preserved",
        "Full pipeline and historical benchmark not certified",
        (
            f"Pipeline verified: "
            f"{manifest['full_pipeline_reproducibility_verified']}; "
            f"historical hardware verified: "
            f"{hardware['historical_benchmark_hardware_verified']}"
        ),
        (
            manifest[
                "full_pipeline_reproducibility_verified"
            ] is False
            and hardware[
                "historical_benchmark_hardware_verified"
            ] is False
            and register_by_id["ENV-21"]["status"]
            == "NOT_TESTED"
            and register_by_id["ENV-22"]["status"]
            == "NOT_TESTED"
            and register_by_id["ENV-23"]["status"]
            == "NOT_TESTED"
        ),
        "environment_manifest.json; "
        "hardware_specifications.json"
    )

    evidence_failures = []

    for row in register:

        for name in row["evidence_file"].split(";"):

            name = name.strip()

            if not name or not (ENV / name).is_file():
                evidence_failures.append(
                    row["validation_id"]
                )

    add(
        "DOC-31",
        "Provenance",
        "Consolidated register evidence references",
        "All referenced evidence files available",
        f"Failures: {evidence_failures}",
        not evidence_failures,
        "environment_validation_summary.csv"
    )

    # ========================================================
    # 10. Portability and privacy screening
    # ========================================================

    # Screening identifies potential sensitive content.
    # Matched values are not printed or stored in reports.

    privacy_patterns = {
        "windows_user_directory": re.compile(
            r"(?i)[A-Z]:[\\/]+Users[\\/]+"
        ),

        "unix_user_directory": re.compile(
            r"(?i)(?:/home/|/Users/)[^/\s]+"
        ),

        "authenticated_url": re.compile(
            r"(?i)https?://[^/\s@]+@"
        ),

        "github_token": re.compile(
            r"(?:gh[pousr]_[A-Za-z0-9]{20,}"
            r"|github_pat_[A-Za-z0-9_]{20,})"
        ),

        "private_key": re.compile(
            r"-----BEGIN (?:RSA |EC |OPENSSH )?"
            r"PRIVATE KEY-----"
        ),

        "possible_secret_assignment": re.compile(
            r"""(?i)\b(?:password|api[_-]?key|"""
            r"""access[_-]?token|client[_-]?secret)"""
            r"""\s*[:=]\s*["'][^"'\s]{8,}["']"""
        ),
    }

    privacy_findings = []

    scan_paths = [
        ENV / name
        for name in sorted(EXPECTED_BASELINE_NAMES)
    ]

    scan_paths.append(
        ROOT / "scripts" / "capture_environment.py"
    )

    for path in scan_paths:

        text = path.read_text(encoding="utf-8-sig")

        for pattern_name, pattern in (
            privacy_patterns.items()
        ):

            matches = list(pattern.finditer(text))

            if matches:
                privacy_findings.append({
                    "file": relative_path(path),
                    "finding_type": pattern_name,
                    "match_count": len(matches),
                })

    add(
        "DOC-32",
        "Privacy",
        "Potential sensitive information screening",
        "No flagged patterns",
        f"{len(privacy_findings)} flagged file-pattern pairs",
        not privacy_findings,
        "28 baseline documents and generation script",
        "Pattern screening cannot guarantee absence "
        "of all personal or sensitive information"
    )

    absolute_path_pattern = re.compile(
        r"""(?i)(?:[A-Z]:[\\/]+"""
        r"""|/mnt/[A-Za-z0-9_]+/"""
        r"""|/home/[^/\s]+/"""
        r"""|/Users/[^/\s]+/)"""
    )

    portability_findings = []

    for name in sorted(EXPECTED_CONSOLIDATED_NAMES):

        text = (ENV / name).read_text(
            encoding="utf-8-sig"
        )

        matches = list(
            absolute_path_pattern.finditer(text)
        )

        if matches:
            portability_findings.append({
                "file": name,
                "match_count": len(matches),
            })

    add(
        "DOC-33",
        "Portability",
        "Consolidated documentation absolute path screening",
        "No machine-specific absolute paths",
        (
            f"{len(portability_findings)} "
            "flagged documents"
        ),
        not portability_findings,
        "Four consolidated documentation files"
    )

    # ========================================================
    # 11. Git readiness and line-ending consistency
    # ========================================================

    git_repo = run_git(
        "rev-parse",
        "--is-inside-work-tree"
    )

    add(
        "DOC-34",
        "Git readiness",
        "Project Git repository availability",
        "Inside Git working tree",
        git_repo.stdout.strip(),
        (
            git_repo.returncode == 0
            and git_repo.stdout.strip() == "true"
        ),
        "Git repository"
    )

    git_paths = [
        f"docs/environment/{name}"
        for name in sorted(EXPECTED_BASELINE_NAMES)
    ]

    git_paths.extend([
        "scripts/capture_environment.py",
        "scripts/validate_environment_documentation.py",
        relative_path(REGISTER_OUTPUT),
        relative_path(SUMMARY_OUTPUT),
    ])

    ignored_paths = []
    git_ignore_errors = []

    for name in git_paths:

        result = run_git(
            "check-ignore",
            "--no-index",
            "--",
            name
        )

        if result.returncode == 0:
            ignored_paths.append(name)

        elif result.returncode != 1:
            git_ignore_errors.append(name)

    add(
        "DOC-35",
        "Git readiness",
        "Environment documentation ignore rules",
        "No intended files ignored",
        (
            f"Ignored: {ignored_paths}; "
            f"errors: {git_ignore_errors}"
        ),
        not ignored_paths and not git_ignore_errors,
        ".gitignore and Git exclusion rules"
    )

    line_endings = []

    for path in scan_paths + [Path(__file__).resolve()]:

        content = path.read_bytes()

        crlf = content.count(b"\r\n")
        lf_only = content.count(b"\n") - crlf
        bare_cr = content.count(b"\r") - crlf

        line_endings.append({
            "file": relative_path(path),
            "crlf_count": crlf,
            "lf_only_count": lf_only,
            "bare_cr_count": bare_cr,
        })

    mixed_endings = [
        item["file"]
        for item in line_endings
        if item["bare_cr_count"] > 0
        or (
            item["crlf_count"] > 0
            and item["lf_only_count"] > 0
        )
    ]

    add(
        "DOC-36",
        "Git readiness",
        "Mixed or malformed line endings",
        "No mixed or bare-CR line endings",
        f"Flagged: {mixed_endings}",
        not mixed_endings,
        "Environment documents and validation scripts"
    )

    # Compare raw Git blob hashes against hashes produced
    # using the applicable Git clean filters.
    #
    # This detects whether Git would change file bytes
    # during staging, without actually staging anything.

    git_conversion_findings = []
    git_conversion_errors = []

    for name in git_paths:

        path = ROOT / name

        if not path.is_file():
            continue

        raw_hash = run_git(
            "hash-object",
            "--no-filters",
            "--",
            name
        )

        filtered_hash = run_git(
            "hash-object",
            f"--path={name}",
            "--",
            name
        )

        if (
            raw_hash.returncode != 0
            or filtered_hash.returncode != 0
        ):
            git_conversion_errors.append(name)

        elif (
            raw_hash.stdout.strip()
            != filtered_hash.stdout.strip()
        ):
            git_conversion_findings.append(name)

    add(
        "DOC-37",
        "Git readiness",
        "Git staging byte preservation",
        "No clean-filter byte conversions",
        (
            f"Conversions: {git_conversion_findings}; "
            f"errors: {git_conversion_errors}"
        ),
        (
            not git_conversion_findings
            and not git_conversion_errors
        ),
        "Git attributes and clean-filter behavior",
        "Read-only preflight; actual staged blobs "
        "must be verified during Step 0.6.10"
    )

    # ========================================================
    # 12. Original documentation preservation
    # ========================================================

    changed_sources = [
        name
        for name, expected in original_fingerprints.items()
        if sha256_file(ENV / name) != expected
    ]

    add(
        "DOC-38",
        "Integrity",
        "Original documentation preserved during validation",
        "28/28 unchanged",
        f"Changed files: {changed_sources}",
        not changed_sources,
        "Original environment documentation"
    )

    # ========================================================
    # 13. Generate independent validation reports
    # ========================================================

    status_counts_final = dict(Counter(
        row["status"]
        for row in checks
    ))

    failed_checks = [
        row["check_id"]
        for row in checks
        if row["status"] != "PASS"
    ]

    overall = (
        "PASS"
        if not failed_checks
        else "REVIEW_REQUIRED"
    )

    write_csv(REGISTER_OUTPUT, checks)

    expected_readback = [
        {
            key: str(value)
            for key, value in row.items()
        }
        for row in checks
    ]

    if read_csv(REGISTER_OUTPUT) != expected_readback:
        raise RuntimeError(
            "Independent validation CSV readback failed."
        )

    summary = {
        "project": PROJECT,
        "validation_step": "0.6.9",
        "validated_at_utc": generated_at,

        "validation_method": (
            "Independent inspection of saved evidence; "
            "original generation script not executed"
        ),

        "baseline_document_count": len(
            EXPECTED_BASELINE_NAMES
        ),

        "baseline_manifest": {
            "path": relative_path(MANIFEST),
            "sha256": sha256_file(MANIFEST),
        },

        "validation_register": {
            "path": relative_path(REGISTER_OUTPUT),
            "sha256": sha256_file(REGISTER_OUTPUT),
            "record_count": len(checks),
        },

        "validation_script": {
            "path": relative_path(
                Path(__file__).resolve()
            ),
            "sha256": sha256_file(
                Path(__file__).resolve()
            ),
        },

        "validation_summary": {
            "checks_total": len(checks),
            "checks_passed": status_counts_final.get(
                "PASS", 0
            ),
            "checks_requiring_review": len(
                failed_checks
            ),
            "failed_check_ids": failed_checks,
            "overall_status": overall,
        },

        "privacy_screening_findings": privacy_findings,
        "portability_findings": portability_findings,
        "line_ending_inventory": line_endings,

        "git_preflight": {
            "ignored_paths": ignored_paths,
            "ignore_errors": git_ignore_errors,
            "byte_conversion_findings":
                git_conversion_findings,
            "conversion_errors": git_conversion_errors,
        },

        "original_documentation_unchanged": (
            not changed_sources
        ),

        "geospatial_readiness": approval[
            "environment_readiness"
        ],

        "source_data_quality_status": approval[
            "source_data_quality_status"
        ],

        "deferred_assessments": [
            row
            for row in register
            if row["status"] != "PASS"
        ],

        "full_pipeline_reproducibility_verified": False,

        "limitations": [
            "Historical system and hardware values were "
            "reconciled but not freshly measured.",

            "Privacy screening is heuristic and cannot "
            "guarantee detection of all sensitive content.",

            "Git preflight does not establish actual "
            "staged or committed blob integrity.",

            "The original manifest remains unchanged.",

            "Clean-environment installation and full "
            "pipeline execution remain outstanding.",

            "Source geometry findings remain open."
        ],
    }

    write_json(SUMMARY_OUTPUT, summary)

    if read_json(SUMMARY_OUTPUT) != summary:
        raise RuntimeError(
            "Independent validation JSON readback failed."
        )

    if any(
        sha256_file(ENV / name) != expected
        for name, expected in original_fingerprints.items()
    ):
        raise RuntimeError(
            "Original documentation changed after reporting."
        )

    # ========================================================
    # 14. Terminal results
    # ========================================================

    print("INDEPENDENT ENVIRONMENT DOCUMENTATION VALIDATION")
    print("=" * 78)

    for row in checks:

        print(
            f"{row['check_id']} "
            f"{row['description']:<49} "
            f"{row['status']}"
        )

    print("-" * 78)

    print("Baseline documents:", len(EXPECTED_BASELINE_NAMES))
    print("Validation checks:", len(checks))
    print("Passed:", status_counts_final.get("PASS", 0))
    print("Requiring review:", len(failed_checks))

    print("Failed check identifiers:", failed_checks)

    print(
        "Original documentation unchanged:",
        not changed_sources
    )

    print(
        "Geospatial readiness:",
        approval["environment_readiness"]
    )

    print(
        "Source data-quality status:",
        approval["source_data_quality_status"]
    )

    print("Privacy findings:", len(privacy_findings))
    print("Portability findings:", len(portability_findings))

    print(
        "Git byte conversion findings:",
        len(git_conversion_findings)
    )

    print("Deferred analytical assessments:", len(deferred_actual))

    print("Validation report readback: PASS")

    print("=" * 78)

    print("Overall:", overall)

    print("Generated:", relative_path(REGISTER_OUTPUT))
    print("Generated:", relative_path(SUMMARY_OUTPUT))

    return 0 if overall == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

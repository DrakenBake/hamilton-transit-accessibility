
"""
Hamilton Transit Accessibility Capstone
Step 0.6.8 — Consolidated Environment Documentation

Consolidate the pre-correction environment baseline,
validation evidence and reproducibility documentation.

Historical system and hardware observations are distinguished
from current documentation generation timestamps.

No packages, notebooks or source datasets are modified.
"""

import csv
import json
import hashlib

from pathlib import Path
from datetime import datetime, timezone


# ============================================================
# 1. Project configuration
# ============================================================

ROOT = Path(__file__).resolve().parents[1]
ENV = ROOT / "docs" / "environment"

PROJECT = "Hamilton Transit Accessibility"

SOURCE_GROUPS = {
    "package_inventory": [
        "environment_snapshot.txt",
        "installed_packages.csv",
        "installed_packages_raw.txt",
        "pip_check_report.txt",
    ],

    "notebook_inventory": [
        "notebook_inventory.csv",
        "notebook_inventory_validation.csv",
    ],

    "notebook_dependency_audit": [
        "notebook_dependency_inventory.csv",
        "notebook_dependency_summary.csv",
        "notebook_runtime_dependencies.csv",
        "notebook_dependency_audit_issues.csv",
        "notebook_dependency_validation.csv",
    ],

    "geospatial_validation": [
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
    ],

    "dependency_classification": [
        "dependency_classification.csv",
        "dependency_classification_summary.json",
    ],
}

SOURCE_NAMES = [
    name
    for names in SOURCE_GROUPS.values()
    for name in names
]

GENERATED_NAMES = [
    "system_environment.json",
    "hardware_specifications.json",
    "environment_validation_summary.csv",
    "environment_notes.md",
]

MANIFEST_NAME = "environment_manifest.json"


# ============================================================
# 2. General utilities
# ============================================================

def sha256_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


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


def write_json(name, data):
    path = ENV / name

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

    if read_json(name) != data:
        raise RuntimeError(
            f"JSON readback failed: {name}"
        )


def write_csv(name, rows):
    path = ENV / name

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

    expected = [
        {key: str(value) for key, value in row.items()}
        for row in rows
    ]

    if read_csv(name) != expected:
        raise RuntimeError(
            f"CSV readback failed: {name}"
        )


def fingerprint(name, category):
    path = ENV / name

    return {
        "path": path.relative_to(ROOT).as_posix(),
        "category": category,
        "size_bytes": path.stat().st_size,
        "sha256": sha256_file(path),
    }


# ============================================================
# 3. Load and verify existing evidence
# ============================================================

def load_evidence():

    missing = [
        name for name in SOURCE_NAMES
        if not (ENV / name).is_file()
        or (ENV / name).stat().st_size == 0
    ]

    if missing:
        raise FileNotFoundError(
            f"Missing or empty evidence: {missing}"
        )

    evidence = {
        "installed": read_csv(
            "installed_packages.csv"
        ),

        "notebooks": read_csv(
            "notebook_inventory.csv"
        ),

        "notebook_inventory_checks": read_csv(
            "notebook_inventory_validation.csv"
        ),

        "notebook_validation": read_csv(
            "notebook_dependency_validation.csv"
        ),

        "dependency_summary": read_csv(
            "notebook_dependency_summary.csv"
        ),

        "runtime_dependencies": read_csv(
            "notebook_runtime_dependencies.csv"
        ),

        "audit_issues": read_csv(
            "notebook_dependency_audit_issues.csv"
        ),

        "geospatial": read_json(
            "geospatial_environment_summary.json"
        ),

        "approval": read_json(
            "geospatial_readiness_approval.json"
        ),

        "classification": read_json(
            "dependency_classification_summary.json"
        ),

        "classification_register": read_csv(
            "dependency_classification.csv"
        ),
    }

    # Verify the approval and classification evidence
    # against their previously recorded fingerprints.

    for name, expected in (
        evidence["approval"]["evidence_files"].items()
    ):
        if sha256_file(ENV / name) != expected:
            raise RuntimeError(
                f"Geospatial approval evidence changed: {name}"
            )

    for name, expected in (
        evidence["classification"]
        ["source_document_checksums"].items()
    ):
        if sha256_file(ENV / name) != expected:
            raise RuntimeError(
                f"Classification evidence changed: {name}"
            )

    if (
        sha256_file(
            ENV / "dependency_classification.csv"
        )
        != evidence["classification"]["classification_sha256"]
    ):
        raise RuntimeError(
            "Dependency classification checksum mismatch."
        )

    for item in (
        evidence["geospatial"]["source_documents"].values()
    ):
        if sha256_file(ENV / item["file"]) != item["sha256"]:
            raise RuntimeError(
                f"Geospatial source evidence changed: "
                f"{item['file']}"
            )

    return evidence


# ============================================================
# 4. Consolidated system and software specifications
# ============================================================

def build_system_environment(evidence, generated_at):

    packages = {}

    for row in evidence["installed"]:

        fields = {
            key.lower().strip(): value
            for key, value in row.items()
        }

        name = fields.get("name") or fields.get("package")
        version = fields.get("version")

        if not name or not version:
            raise ValueError(
                "Unexpected installed package schema."
            )

        packages[name.lower()] = version

    selected_packages = [
        "pip",
        "ipython",
        "ipykernel",
        "ipywidgets",
        "jupyter_client",
        "jupyter_core",
        "jupyter_server",
        "jupyterlab",
        "nbclient",
        "nbconvert",
        "nbformat",
        "notebook",
        "traitlets",
    ]

    # Normalize package naming differences without
    # altering the recorded version values.

    normalized = {
        name.replace("_", "-"): version
        for name, version in packages.items()
    }

    notebook_software = {}

    for name in selected_packages:

        key = name.replace("_", "-")

        if key not in normalized:
            raise RuntimeError(
                f"Expected software not recorded: {name}"
            )

        notebook_software[name] = normalized[key]

    return {
        "project": PROJECT,
        "validation_step": "0.6.8.2",
        "generated_at_utc": generated_at,

        "observation_date_local": "2026-11-29",

        "provenance": {
            "system_specifications": (
                "Previously recorded terminal inspections "
                "during Steps 0.6.1 and 0.6.2"
            ),
            "package_versions": (
                "docs/environment/installed_packages.csv"
            ),
            "historical_terminal_transcription": True,
            "live_system_recapture_performed": False,
        },

        "operating_system": {
            "name": "Windows 11 Home",
            "reported_version": "10.0.26300",
            "architecture": "AMD64",
            "bitness": 64,
        },

        "python": {
            "implementation": "CPython",
            "version": "3.13.17",
            "compiler": "MSC v.1944",
            "architecture": "AMD64",
            "bitness": 64,
            "virtual_environment": "hamilton-transit",
            "virtual_environment_verified": True,
            "terminal_notebook_interpreter_consistency": (
                "PASS"
            ),
        },

        "development_tools": {
            "visual_studio_code": "1.148.0",
            "git": "2.56.0.windows.2",
            "shell_environment": "Git Bash UCRT64",
            "bash_version": "5.3.15",
        },

        "notebook_software": notebook_software,

        "installed_distribution_count": len(
            evidence["installed"]
        ),

        "geospatial_environment": {
            "readiness": evidence["approval"][
                "environment_readiness"
            ],

            "software_versions": evidence["geospatial"][
                "software_version_reconciliation"
            ],
        },

        "privacy": {
            "usernames_included": False,
            "hostnames_included": False,
            "absolute_user_paths_included": False,
            "hardware_serial_numbers_included": False,
        },

        "limitations": [
            "Historical system observations were transcribed "
            "from earlier terminal inspections.",

            "Package versions were retrieved from the "
            "preserved installed package inventory.",

            "The environment was not freshly recaptured "
            "during documentation consolidation.",

            "This baseline does not establish the environment "
            "used for every historical analytical experiment."
        ],
    }


# ============================================================
# 5. Consolidated hardware specifications
# ============================================================

def build_hardware_specifications(generated_at):

    return {
        "project": PROJECT,
        "validation_step": "0.6.8.3",
        "generated_at_utc": generated_at,

        "observation_date_local": "2026-11-29",

        "provenance": {
            "source": (
                "Previously recorded hardware inspection "
                "during Step 0.6.3"
            ),
            "historical_terminal_transcription": True,
            "live_hardware_recapture_performed": False,
        },

        "computer": {
            "manufacturer": "ASUS",
            "model": "X510UAR",
            "architecture": "AMD64",
        },

        "processor": {
            "model": "Intel Core i5-8250U",
            "base_frequency_ghz": 1.60,
            "reported_max_clock_speed_mhz": 1800,
            "physical_cores": 4,
            "logical_processors": 8,
            "l2_cache_kib": 1024,
            "l3_cache_kib": 6144,
        },

        "memory": {
            "installed_ram_gib": 8,
            "os_reported_total_memory_gib": 7.89,
            "memory_modules": 1,
            "memory_manufacturer": "SK Hynix",
            "reported_speed_mhz": 2400,
        },

        "storage": {
            "internal_system_storage": {
                "type": "SATA SSD",
                "physical_capacity_gib": 238.47,
                "logical_capacity_gib": 237.28,
                "filesystem": "NTFS",
            },

            "external_project_storage": {
                "type": "USB HDD",
                "physical_capacity_gib": 931.48,
                "filesystem": "NTFS",
            },
        },

        "graphics": {
            "adapter": "Intel UHD Graphics 620",
            "driver_version": "27.20.100.8682",
            "gpu_acceleration_established": False,
        },

        "numerical_thread_environment": {
            "OMP_NUM_THREADS": "UNSET",
            "MKL_NUM_THREADS": "UNSET",
            "OPENBLAS_NUM_THREADS": "UNSET",
            "NUMEXPR_NUM_THREADS": "UNSET",
            "BLIS_NUM_THREADS": "UNSET",
        },

        "benchmarking_considerations": [
            "CPU timing may vary with system load and "
            "thread scheduling.",

            "Unset thread environment variables do not "
            "establish actual numerical thread counts.",

            "External HDD access may influence file I/O "
            "timings; the magnitude has not been measured.",

            "Python-tracked memory is not equivalent to "
            "total process memory.",

            "Reported processor clock speed is not a "
            "measurement of sustained or turbo frequency.",

            "Installed RAM is not equivalent to available "
            "memory during model execution."
        ],

        "historical_benchmark_hardware_verified": False,
    }


# ============================================================
# 6. Consolidated validation register
# ============================================================

def build_validation_register(evidence):

    rows = []

    def add(
        identifier,
        component,
        activity,
        expected,
        observed,
        status,
        source,
        limitation="",
        disposition="COMPLETED"
    ):
        rows.append({
            "validation_id": identifier,
            "environment_component": component,
            "validation_activity": activity,
            "expected_result": str(expected),
            "observed_result": str(observed),
            "status": status,
            "evidence_file": source,
            "limitation": limitation,
            "disposition": disposition,
        })

    # Historical system observations.

    add(
        "ENV-01",
        "Python environment",
        "Terminal and notebook interpreter consistency",
        "Same virtual environment",
        "Previously verified",
        "PASS",
        "system_environment.json",
        "Historical terminal observation"
    )

    add(
        "ENV-02",
        "System specifications",
        "Software environment documentation",
        "Recorded specifications",
        "Consolidated",
        "PASS",
        "system_environment.json",
        "Historical transcription; not a live recapture"
    )

    add(
        "ENV-03",
        "Hardware specifications",
        "Computational environment documentation",
        "Recorded specifications",
        "Consolidated",
        "PASS",
        "hardware_specifications.json",
        "Not independently verified for historical experiments"
    )

    installed_count = len(evidence["installed"])

    add(
        "ENV-04",
        "Package inventory",
        "Installed distribution count",
        146,
        installed_count,
        "PASS" if installed_count == 146 else "REVIEW_REQUIRED",
        "installed_packages.csv"
    )

    pip_report = (
        ENV / "pip_check_report.txt"
    ).read_text(encoding="utf-8-sig").strip()

    pip_passed = (
        pip_report.lower().rstrip(".")
        == "no broken requirements found"
    )

    add(
        "ENV-05",
        "Package consistency",
        "pip dependency consistency",
        "No broken requirements",
        pip_report,
        "PASS" if pip_passed else "REVIEW_REQUIRED",
        "pip_check_report.txt",
        "Previously recorded pip check"
    )

    
    # Reconcile the complete notebook inventory with the
    # active analytical scope and dependency audit.
    #
    # Historical supplementary notebooks remain in the
    # inventory for traceability but are excluded from
    # the active analytical pipeline.

    notebook_inventory = evidence["notebooks"]

    active_notebooks = [
        row for row in notebook_inventory
        if row["audit_scope"] == "Included"
    ]

    excluded_notebooks = [
        row for row in notebook_inventory
        if row["audit_scope"] == "Excluded"
    ]

    total_notebook_count = len(notebook_inventory)
    notebook_count = len(active_notebooks)
    excluded_count = len(excluded_notebooks)

    active_names = [
        row["notebook_name"]
        for row in active_notebooks
    ]

    inventory_names = [
        row["notebook_name"]
        for row in notebook_inventory
    ]

    active_numbers = [
        int(row["notebook_number"])
        for row in active_notebooks
    ]

    # Normalize audit identifiers to filenames so that
    # relative notebook paths can be reconciled with
    # the inventory's notebook_name field.

    audited_names = [
        Path(
            row["notebook"].replace("\\", "/")
        ).name
        for row in evidence["notebook_validation"]
    ]

    excluded_names = {
        row["notebook_name"]
        for row in excluded_notebooks
    }

    notebook_scope_checks = {
        "total_inventory_count":
            total_notebook_count == 14,

        "active_notebook_count":
            notebook_count == 13,

        "excluded_notebook_count":
            excluded_count == 1,

        "all_inventory_records_classified":
            notebook_count + excluded_count
            == total_notebook_count,

        "unique_inventory_names":
            len(inventory_names)
            == len(set(inventory_names)),

        "unique_active_names":
            len(active_names)
            == len(set(active_names)),

        "complete_active_numbering":
            set(active_numbers) == set(range(1, 14))
            and len(active_numbers) == 13,

        "active_classification_consistent":
            all(
                row["classification"]
                == "Numbered analytical notebook"
                for row in active_notebooks
            ),

        "historical_notebook_excluded":
            excluded_names == {
                "Milestone_3_Technical_Analysis.ipynb"
            }
            and all(
                row["classification"]
                == "Historical supplementary notebook"
                for row in excluded_notebooks
            ),

        "unique_audited_notebooks":
            len(audited_names)
            == len(set(audited_names))
            == 13,

        "active_and_audited_names_reconciled":
            set(active_names) == set(audited_names),

        "all_audited_notebooks_passed":
            all(
                row["status"] == "PASS"
                for row in evidence["notebook_validation"]
            ),
    }

    notebook_scope_passed = all(
        notebook_scope_checks.values()
    )

    failed_scope_checks = [
        name
        for name, result in notebook_scope_checks.items()
        if not result
    ]

    if failed_scope_checks:
        print(
            "Notebook scope reconciliation failures:",
            failed_scope_checks
        )

    add(
        "ENV-06",
        "Notebook inventory",
        "Active notebook scope and audit reconciliation",
        (
            "14 inventoried; 13 active; 1 excluded; "
            "13 audited; 12/12 scope checks passed"
        ),
        (
            f"{total_notebook_count} inventoried; "
            f"{notebook_count} active; "
            f"{excluded_count} excluded; "
            f"{len(audited_names)} audited; "
            f"{sum(notebook_scope_checks.values())}/"
            f"{len(notebook_scope_checks)} "
            "scope checks passed"
        ),
        "PASS" if notebook_scope_passed
        else "REVIEW_REQUIRED",
        (
            "notebook_inventory.csv; "
            "notebook_dependency_validation.csv"
        ),
        (
            "Historical supplementary notebook retained "
            "in inventory but excluded from analytical scope"
        )
    )


    inventory_checks = evidence[
        "notebook_inventory_checks"
    ]

    inventory_passed = sum(
        row["status"] == "PASS"
        for row in inventory_checks
    )

    add(
        "ENV-07",
        "Notebook inventory",
        "Notebook inventory validation",
        "5/5",
        f"{inventory_passed}/{len(inventory_checks)}",
        "PASS" if inventory_passed == len(inventory_checks) == 5
        else "REVIEW_REQUIRED",
        "notebook_inventory_validation.csv"
    )

    validation = evidence["notebook_validation"]

    code_cells = sum(
        int(row["code_cells"])
        for row in validation
    )

    parsed_cells = sum(
        int(row["parsed_cells"])
        for row in validation
    )

    add(
        "ENV-08",
        "Notebook dependency audit",
        "Code cell parsing",
        "687/687",
        f"{parsed_cells}/{code_cells}",
        "PASS" if parsed_cells == code_cells == 687
        else "REVIEW_REQUIRED",
        "notebook_dependency_validation.csv",
        "Static parsing is not notebook execution"
    )

    import_count = sum(
        int(row["import_occurrences"])
        for row in validation
    )

    add(
        "ENV-09",
        "Notebook dependency audit",
        "Import occurrence accounting",
        329,
        import_count,
        "PASS" if import_count == 329
        else "REVIEW_REQUIRED",
        "notebook_dependency_validation.csv"
    )

    direct_count = len(
        evidence["dependency_summary"]
    )

    add(
        "ENV-10",
        "Notebook dependency audit",
        "Direct third-party distributions",
        14,
        direct_count,
        "PASS" if direct_count == 14
        else "REVIEW_REQUIRED",
        "notebook_dependency_summary.csv"
    )

    issue_count = len(evidence["audit_issues"])

    add(
        "ENV-11",
        "Notebook dependency audit",
        "Recorded dependency audit issues",
        0,
        issue_count,
        "PASS" if issue_count == 0
        else "REVIEW_REQUIRED",
        "notebook_dependency_audit_issues.csv"
    )

    runtime_count = len(
        evidence["runtime_dependencies"]
    )

    add(
        "ENV-12",
        "Runtime dependency review",
        "Runtime candidates retained",
        36,
        runtime_count,
        "PASS" if runtime_count == 36
        else "REVIEW_REQUIRED",
        "notebook_runtime_dependencies.csv",
        "Candidates are not necessarily required packages"
    )

    geo = evidence["geospatial"]["validation_summary"]
    approval = evidence["approval"]

    add(
        "ENV-13",
        "Geospatial validation",
        "Formal geospatial requirements",
        "32/32",
        (
            f"{geo['formal_requirements_passed']}/"
            f"{geo['formal_requirements']}"
        ),
        "PASS" if (
            geo["formal_requirements_passed"]
            == geo["formal_requirements"] == 32
        ) else "REVIEW_REQUIRED",
        "geospatial_environment_summary.json"
    )

    add(
        "ENV-14",
        "Geospatial validation",
        "Documentation reconciliation",
        "10/10",
        (
            f"{geo['documentation_checks_passed']}/"
            f"{geo['documentation_checks_expected']}"
        ),
        "PASS" if (
            geo["documentation_checks_passed"]
            == geo["documentation_checks_expected"] == 10
        ) else "REVIEW_REQUIRED",
        "geospatial_environment_summary.json"
    )

    add(
        "ENV-15",
        "Geospatial readiness",
        "Readiness verification",
        "15/15",
        (
            f"{approval['readiness_checks_passed']}/"
            f"{approval['readiness_checks_total']}"
        ),
        "PASS" if (
            approval["readiness_checks_passed"]
            == approval["readiness_checks_total"] == 15
        ) else "REVIEW_REQUIRED",
        "geospatial_readiness_approval.json"
    )

    add(
        "ENV-16",
        "Geospatial readiness",
        "Environment approval",
        "APPROVED",
        approval["environment_readiness"],
        "PASS" if (
            approval["environment_readiness"] == "APPROVED"
        ) else "REVIEW_REQUIRED",
        "geospatial_readiness_approval.json",
        "Approval does not certify analytical correctness"
    )

    classification = evidence["classification"]
    summary = classification["validation_summary"]

    add(
        "ENV-17",
        "Dependency classification",
        "Classification validation",
        "13/13",
        (
            f"{summary['checks_passed']}/"
            f"{summary['checks_total']}"
        ),
        "PASS" if (
            summary["checks_passed"]
            == summary["checks_total"] == 13
            and summary["overall_status"] == "PASS"
        ) else "REVIEW_REQUIRED",
        "dependency_classification_summary.json"
    )

    register_count = len(
        evidence["classification_register"]
    )

    add(
        "ENV-18",
        "Dependency classification",
        "Classification register completeness",
        155,
        register_count,
        "PASS" if (
            register_count
            == classification["classification_records"]
            == 155
        ) else "REVIEW_REQUIRED",
        "dependency_classification.csv"
    )

    # This result was previously observed in the terminal
    # and is not stored as a separate validation document.

    add(
        "ENV-19",
        "Dependency classification",
        "Independent classification readback",
        "8/8",
        "8/8",
        "PASS",
        "environment_notes.md",
        "Historical terminal result from Step 0.6.7.6"
    )

    findings = approval[
        "outstanding_data_quality_findings"
    ]

    add(
        "ENV-20",
        "Source data quality",
        "Outstanding source geometry findings",
        "Retain two findings for investigation",
        f"{len(findings)} findings",
        "REVIEW_REQUIRED",
        "geospatial_readiness_approval.json",
        "Source quality is separate from software readiness",
        "DEFERRED_WORK_PACKAGE_1"
    )

    add(
        "ENV-21",
        "Reproducibility",
        "Minimum environment installation",
        "Successful clean installation",
        "Not tested",
        "NOT_TESTED",
        "environment_notes.md",
        "Explicit dependency candidates are provisional",
        "DEFERRED_FINAL_VERIFICATION"
    )

    add(
        "ENV-22",
        "Reproducibility",
        "Complete analytical pipeline execution",
        "Successful end-to-end execution",
        "Not yet verified",
        "NOT_TESTED",
        "environment_notes.md",
        "Static and functional tests are insufficient",
        "DEFERRED_FINAL_VERIFICATION"
    )

    add(
        "ENV-23",
        "Computational efficiency",
        "Final model efficiency reassessment",
        "Controlled timing and resource measurements",
        "Pending reassessment",
        "NOT_TESTED",
        "hardware_specifications.json",
        "Hardware documentation is not performance evidence",
        "DEFERRED_WORK_PACKAGE_5"
    )

    return rows


# ============================================================
# 7. Environment documentation notes
# ============================================================

def build_notes(evidence, generated_at):

    classification = evidence["classification"]

    core_count = len(
        classification["core_requirements_candidates"]
    )

    notebook_count = len(
        classification["notebook_requirements_candidates"]
    )

    profiling_count = len(
        classification["profiling_requirements_candidates"]
    )

    candidate_count = (
        core_count + notebook_count + profiling_count
    )

    return f"""# Environment Preservation and Reproducibility

## 1. Purpose

This documentation preserves the pre-correction environment
baseline for the Hamilton Transit Accessibility Capstone.

Documentation generated at UTC: {generated_at}

The baseline supports Milestone 4 reproducibility,
technical evaluation and repository documentation.

## 2. Evidence provenance

System and hardware specifications were recorded during
terminal inspections on 29 November 2026.

These observations were consolidated into JSON documentation
during Step 0.6.8. They were not freshly measured during
documentation consolidation.

Package inventories and validation results were retrieved
from previously generated machine-readable evidence.

## 3. Software environment

The recorded environment uses CPython 3.13.17 on Windows 11
Home with the hamilton-transit virtual environment.

Visual Studio Code is the primary development environment.
Python and Jupyter notebooks support the analytical workflow.

QGIS has not been used in the recorded project workflow.

## 4. Computational environment

The recorded computer has an Intel Core i5-8250U processor,
four physical cores, eight logical processors and 8 GiB RAM.

The project is stored on an external USB HDD.

Hardware specifications provide context for computational
efficiency measurements but do not establish measured
performance or resource bottlenecks.

## 5. Package inventory and classification

The preserved environment contains 146 installed Python
distributions.

The notebook audit identified 14 directly imported
third-party distributions and 36 runtime candidates.

The classification register contains 155 records, including
installed distributions, native libraries and unavailable
alternatives.

The classification establishes {candidate_count} explicit
dependency candidates:

- Core analytical requirements: {core_count}
- Supporting notebook requirements: {notebook_count}
- Supplementary profiling requirements: {profiling_count}

These candidates are provisional and must be reassessed
after notebook corrections.

The full environment snapshot is retained separately from
the proposed explicit requirements.

## 6. Notebook dependency audit

Thirteen active notebooks were audited.

All 687 code cells were successfully parsed, with 329
import occurrences and no unresolved imports reported.

Static dependency inspection does not establish that every
import is used or that every notebook executes successfully.

## 7. Geospatial environment

All 32 formal geospatial requirements passed.

The consolidated geospatial documentation passed all
10 documentation checks and all 15 readiness checks.

The approved spatial I/O backend is Pyogrio.

The validated coordinate reference systems include
EPSG:4326, EPSG:26917 and EPSG:3347.

Native GDAL, GEOS and PROJ versions are documented
separately from Python distribution requirements.

Arrow-enabled spatial I/O was functionally validated,
but its performance advantages were not benchmarked.

## 8. Dependency classification verification

The dependency classification passed all 13 original
validation checks.

The independent terminal readback conducted during
Step 0.6.7.6 passed all eight checks.

The readback result is a historical terminal observation
rather than a separately saved validation artifact.

## 9. Outstanding source data-quality findings

Two source geometry-quality findings remain open:

- Five invalid Census tract geometries.
- Fifty-four invalid Census subdivision geometries.

These findings concern the national source datasets.

Their relevance to the Hamilton analytical cohort must
be investigated during Work Package 1, Notebook 07.

No source geometry repairs were performed during
environment preservation.

## 10. Reproducibility limitations

Environment readiness does not establish:

- Successful installation into a new minimal environment.
- Complete analytical pipeline execution.
- Correctness of all spatial and statistical results.
- Absolute positional accuracy of CRS transformations.
- Reproducibility of every historical model experiment.
- Final model computational efficiency.

These matters remain subject to subsequent verification.

## 11. Documentation integrity

The environment manifest records project-relative paths,
file sizes and SHA-256 fingerprints.

The manifest excludes its own checksum to avoid a
self-referential fingerprint.

Existing source evidence is preserved without modification.

Usernames, hostnames, personal absolute paths and hardware
serial numbers are intentionally excluded from the newly
consolidated specifications.

Existing source documents must still be reviewed for
sensitive information before repository publication.
"""


# ============================================================
# 8. Main consolidation workflow
# ============================================================

def main():

    generated_at = datetime.now(
        timezone.utc
    ).isoformat()

    evidence = load_evidence()

    source_fingerprints = {
        name: sha256_file(ENV / name)
        for name in SOURCE_NAMES
    }

    system = build_system_environment(
        evidence,
        generated_at
    )

    hardware = build_hardware_specifications(
        generated_at
    )

    register = build_validation_register(evidence)

    notes = build_notes(
        evidence,
        generated_at
    )

    # Expected deferred assessments are not treated as
    # environment documentation failures.

    deferred_ids = {
        "ENV-20",
        "ENV-21",
        "ENV-22",
        "ENV-23",
    }

    unexpected_failures = [
        row["validation_id"]
        for row in register
        if row["status"] != "PASS"
        and row["validation_id"] not in deferred_ids
    ]

    if unexpected_failures:
        raise RuntimeError(
            f"Unexpected validation findings: "
            f"{unexpected_failures}"
        )

    write_json("system_environment.json", system)

    write_json(
        "hardware_specifications.json",
        hardware
    )

    write_csv(
        "environment_validation_summary.csv",
        register
    )

    notes_path = ENV / "environment_notes.md"

    notes_path.write_text(
        notes,
        encoding="utf-8",
        newline="\n"
    )

    if notes_path.read_text(encoding="utf-8") != notes:
        raise RuntimeError(
            "Environment notes readback failed."
        )

    # Confirm that consolidation has not modified
    # previously generated evidence.

    source_unchanged = all(
        sha256_file(ENV / name) == expected
        for name, expected in source_fingerprints.items()
    )

    if not source_unchanged:
        raise RuntimeError(
            "Source evidence changed during consolidation."
        )

    # ========================================================
    # 9. Generate environment manifest
    # ========================================================

    manifest_files = []

    for category, names in SOURCE_GROUPS.items():

        for name in names:
            manifest_files.append(
                fingerprint(name, category)
            )

    for name in GENERATED_NAMES:
        manifest_files.append(
            fingerprint(name, "consolidated_documentation")
        )

    manifest_files.sort(
        key=lambda item: item["path"]
    )

    script_path = Path(__file__).resolve()

    counts = {}

    for row in register:
        status = row["status"]
        counts[status] = counts.get(status, 0) + 1

    manifest = {
        "project": PROJECT,
        "validation_step": "0.6.8.6",
        "generated_at_utc": generated_at,

        "environment_baseline_date_local": "2026-11-29",

        "source_document_count": len(SOURCE_NAMES),

        "consolidated_document_count": len(
            GENERATED_NAMES
        ),

        "manifest_file_count": len(manifest_files),

        "manifest_self_checksum_included": False,

        "checksum_algorithm": "SHA-256",

        "files": manifest_files,

        "generation_script": {
            "path": script_path.relative_to(ROOT).as_posix(),
            "size_bytes": script_path.stat().st_size,
            "sha256": sha256_file(script_path),
        },

        "validation_register": {
            "record_count": len(register),
            "status_counts": counts,
            "unexpected_failures": unexpected_failures,
        },

        "source_documents_unchanged": source_unchanged,

        "geospatial_readiness": evidence["approval"][
            "environment_readiness"
        ],

        "source_data_quality_status": evidence["approval"][
            "source_data_quality_status"
        ],

        "full_pipeline_reproducibility_verified": False,

        "documentation_generation_status": "COMPLETED",

        "independent_documentation_validation_status": (
            "PENDING_STEP_0.6.9"
        ),
    }

    write_json(MANIFEST_NAME, manifest)

    # Verify all manifest fingerprints after writing.

    manifest_verified = all(
        (ROOT / item["path"]).is_file()
        and (ROOT / item["path"]).stat().st_size
        == item["size_bytes"]
        and sha256_file(ROOT / item["path"])
        == item["sha256"]
        for item in manifest_files
    )

    if not manifest_verified:
        raise RuntimeError(
            "Manifest fingerprint verification failed."
        )

    # ========================================================
    # 10. Compact terminal reporting
    # ========================================================

    print("CONSOLIDATED ENVIRONMENT DOCUMENTATION")
    print("=" * 65)

    print("Source evidence files:", len(SOURCE_NAMES))
    print("Consolidated files generated:", len(GENERATED_NAMES))
    print("Manifest generated:", MANIFEST_NAME)
    print("Files fingerprinted:", len(manifest_files))

    print("-" * 65)

    print("Validation register records:", len(register))

    for status, count in sorted(counts.items()):
        print(f"{status:<25} {count}")

    print("-" * 65)

    print("Source evidence unchanged:", source_unchanged)

    print(
        "Manifest verification:",
        "PASS" if manifest_verified else "FAIL"
    )

    print(
        "Geospatial readiness:",
        manifest["geospatial_readiness"]
    )

    print(
        "Source data-quality status:",
        manifest["source_data_quality_status"]
    )

    print("Unexpected validation failures:",
          len(unexpected_failures))

    print("Documentation generation: COMPLETED")
    print("Independent validation: PENDING_STEP_0.6.9")

    print("=" * 65)

    for name in GENERATED_NAMES + [MANIFEST_NAME]:
        print("Generated:", name)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

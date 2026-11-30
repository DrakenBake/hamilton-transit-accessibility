
"""
Hamilton Transit Accessibility
Notebook Dependency Audit

Purpose
-------
Identify direct and potential runtime dependencies across
the 13 authoritative analytical notebooks.

The audit uses static source inspection and does not execute
or modify analytical notebooks.

Outputs are intended to support Milestone 4 reproducibility,
dependency classification and requirements.txt development.
"""

import ast
import csv
import hashlib
import json
import re
import sys

from collections import defaultdict
from importlib import metadata
from pathlib import Path


# ============================================================
# 1. Project configuration
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

OUTPUT_DIR = PROJECT_ROOT / "docs" / "environment"

INVENTORY_PATH = OUTPUT_DIR / "notebook_inventory.csv"

VALIDATION_PATH = (
    OUTPUT_DIR / "notebook_inventory_validation.csv"
)

EXPECTED_NOTEBOOK_NUMBERS = set(range(1, 14))

STANDARD_LIBRARY = sys.stdlib_module_names

PACKAGE_MAPPING = metadata.packages_distributions()


# Known distribution names that differ from import names.
# These mappings are fallbacks, not evidence of installation.

IMPORT_ALIASES = {
    "sklearn": ["scikit-learn"],
    "PIL": ["Pillow"],
    "yaml": ["PyYAML"],
    "IPython": ["ipython"],
    "bs4": ["beautifulsoup4"],
    "dateutil": ["python-dateutil"],
    "fg_data_profiling": ["fg-data-profiling"],
    "ydata_profiling": ["ydata-profiling"],
    "cv2": ["opencv-python"],
    "pkg_resources": ["setuptools"]
}


# Runtime dependency candidates are reviewed separately
# because source-code calls do not always identify the
# actual backend selected during execution.

RUNTIME_RULES = {
    "read_parquet": (
        "pyarrow;fastparquet",
        "Parquet input"
    ),
    "to_parquet": (
        "pyarrow;fastparquet",
        "Parquet output"
    ),
    "read_feather": (
        "pyarrow",
        "Feather input"
    ),
    "to_feather": (
        "pyarrow",
        "Feather output"
    ),
    "read_excel": (
        "openpyxl;xlrd;python-calamine;odfpy;pyxlsb",
        "Excel input"
    ),
    "to_excel": (
        "openpyxl;xlsxwriter;odfpy",
        "Excel output"
    ),
    "ExcelWriter": (
        "openpyxl;xlsxwriter;odfpy",
        "Excel writer"
    ),
    "read_file": (
        "pyogrio;fiona",
        "Potential geospatial file input"
    ),
    "to_file": (
        "pyogrio;fiona",
        "Potential geospatial file output"
    ),
    "ProfileReport": (
        "fg-data-profiling;ydata-profiling",
        "Data profiling"
    ),
    "sjoin": (
        "geopandas;shapely",
        "Spatial join"
    ),
    "sjoin_nearest": (
        "geopandas;shapely",
        "Nearest spatial join"
    ),
    "to_crs": (
        "pyproj",
        "Coordinate reference system transformation"
    )
}


# ============================================================
# 2. General utilities
# ============================================================

def read_csv(path):
    """Load a structured CSV documentation file."""

    with path.open(
        encoding="utf-8", newline=""
    ) as file:
        return list(csv.DictReader(file))


def write_csv(path, rows, fieldnames):
    """Write deterministic CSV output using LF line endings."""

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


def calculate_sha256(path):
    """Verify that notebook contents match the inventory."""

    digest = hashlib.sha256()

    with path.open("rb") as file:
        for block in iter(
            lambda: file.read(65536), b""
        ):
            digest.update(block)

    return digest.hexdigest()


def installed_version(distribution):
    """Retrieve package metadata without importing the package."""

    try:
        return metadata.version(distribution)

    except metadata.PackageNotFoundError:
        return ""


def normalize_name(name):
    """Normalize equivalent Python distribution names."""

    return re.sub(r"[-_.]+", "-", name).lower()


# ============================================================
# 3. Validate the authoritative notebook scope
# ============================================================

def load_active_notebooks():

    if not INVENTORY_PATH.exists():
        raise FileNotFoundError(
            "Run validate_notebook_inventory.py first."
        )

    validation = read_csv(VALIDATION_PATH)

    if not validation or any(
        row["status"] != "PASS"
        for row in validation
    ):
        raise RuntimeError(
            "Notebook inventory validation has not passed."
        )

    inventory = read_csv(INVENTORY_PATH)

    active = [
        row for row in inventory
        if row["audit_scope"] == "Included"
    ]

    numbers = [
        int(row["notebook_number"])
        for row in active
    ]

    if (
        len(active) != 13
        or set(numbers) != EXPECTED_NOTEBOOK_NUMBERS
    ):
        raise RuntimeError(
            "Authoritative notebook scope is incomplete."
        )

    for row in active:

        path = PROJECT_ROOT / row["relative_path"]

        if not path.is_file():
            raise FileNotFoundError(path)

        current_hash = calculate_sha256(path)

        if current_hash != row["sha256"]:
            raise RuntimeError(
                f"Notebook checksum mismatch: {path.name}. "
                "Investigate changes before regenerating "
                "the historical inventory."
            )

    return sorted(
        active,
        key=lambda row: int(row["notebook_number"])
    )


# ============================================================
# 4. Resolve Python imports
# ============================================================

def resolve_import(module, relative=False):

    root = module.split(".")[0]

    if relative:
        return (
            "Local or relative import",
            "",
            "",
            "REVIEW"
        )

    if (
        root in STANDARD_LIBRARY
        or root in sys.builtin_module_names
        or root == "__future__"
    ):
        return (
            "Standard library",
            "",
            "",
            "RESOLVED"
        )

    distributions = (
        PACKAGE_MAPPING.get(root)
        or IMPORT_ALIASES.get(root)
        or [root]
    )

    distributions = sorted(
        set(distributions),
        key=str.lower
    )

    installed = [
        (name, installed_version(name))
        for name in distributions
    ]

    installed = [
        (name, version)
        for name, version in installed
        if version
    ]

    if len(installed) == 1:

        name, version = installed[0]

        return (
            "Third-party",
            name,
            version,
            "RESOLVED"
        )

    if len(installed) > 1:

        return (
            "Multiple distribution candidates",
            ";".join(name for name, _ in installed),
            ";".join(version for _, version in installed),
            "REVIEW"
        )

    return (
        "Unresolved import",
        ";".join(distributions),
        "",
        "REVIEW"
    )


# ============================================================
# 5. Prepare notebook code for static parsing
# ============================================================


# ============================================================
# 5. Prepare notebook code for static parsing
# ============================================================

def prepare_source(source):
    """
    Prepare notebook source for static AST inspection.

    Attempt to parse the original Python source before applying
    notebook-specific transformations. This prevents valid
    Python operators, such as !=, from being misclassified
    as IPython shell commands.

    Notebook-specific syntax is handled only when the original
    source cannot be parsed directly.

    The original notebook is never modified.
    """

    # First attempt to parse the unmodified source.
    try:
        ast.parse(source)
        return source, []

    except SyntaxError:
        pass

    lines = source.splitlines()

    first_nonempty = next(
        (
            line.strip()
            for line in lines
            if line.strip()
        ),
        ""
    )

    # Cell magics may contain non-Python code.
    # Preserve these as explicit audit limitations.
    if first_nonempty.startswith("%%"):
        return None, [
            (1, "Cell magic requires manual inspection")
        ]

    cleaned = []
    observations = []

    for line_number, line in enumerate(lines, start=1):

        stripped = line.lstrip()

        # Detect notebook-specific commands without
        # misclassifying the Python inequality operator.
        is_magic = bool(
            re.match(r"^%[A-Za-z_]", stripped)
        )

        is_shell_command = (
            stripped.startswith("!")
            and not stripped.startswith("!=")
        )

        is_help_command = stripped.startswith("?")

        if (
            is_magic
            or is_shell_command
            or is_help_command
        ):

            observations.append((
                line_number,
                "IPython magic or shell command"
            ))

            # Preserve source line numbers and indentation
            # so audit evidence remains traceable.
            indentation = line[
                :len(line) - len(stripped)
            ]

            cleaned.append(indentation + "pass")

        else:
            cleaned.append(line)

    return "\n".join(cleaned), observations


# ============================================================
# 6. AST inspection helpers
# ============================================================

def build_parent_mapping(tree):

    return {
        child: parent
        for parent in ast.walk(tree)
        for child in ast.iter_child_nodes(parent)
    }


def import_context(node, parents):

    contexts = []

    current = parents.get(node)

    while current is not None:

        if isinstance(
            current,
            (ast.Try, ast.TryStar, ast.ExceptHandler)
        ):
            contexts.append("Exception-handling block")

        elif isinstance(
            current,
            (ast.If, ast.Match)
        ):
            contexts.append("Conditional block")

        elif isinstance(
            current,
            (ast.FunctionDef, ast.AsyncFunctionDef)
        ):
            contexts.append("Function scope")

        elif isinstance(
            current,
            (ast.For, ast.AsyncFor, ast.While)
        ):
            contexts.append("Loop scope")

        current = parents.get(current)

    return (
        ";".join(sorted(set(contexts)))
        if contexts
        else "No enclosing conditional or function"
    )


def get_call_name(node):

    if isinstance(node.func, ast.Name):
        return node.func.id

    if isinstance(node.func, ast.Attribute):
        return node.func.attr

    return ""


def get_explicit_engine(node):

    for keyword in node.keywords:

        if keyword.arg == "engine":

            if isinstance(
                keyword.value, ast.Constant
            ):
                return str(keyword.value.value)

            return "Dynamic expression"

    return "Not explicitly specified"


# ============================================================
# 7. Inspect individual notebooks
# ============================================================

def inspect_notebook(record):

    path = PROJECT_ROOT / record["relative_path"]

    notebook = json.loads(
        path.read_text(encoding="utf-8")
    )

    imports = []
    runtime = []
    issues = []

    code_cells = 0
    parsed_cells = 0
    empty_cells = 0
    unparsed_cells = 0

    def add_issue(cell_number, line, issue_type, detail):

        issues.append({
            "notebook": path.name,
            "cell_number": cell_number,
            "line_number": line,
            "issue_type": issue_type,
            "detail": detail,
            "status": "REVIEW"
        })

    def add_import(
        module,
        node,
        cell_number,
        parents,
        import_type,
        relative=False
    ):

        classification, distribution, version, status = (
            resolve_import(module, relative)
        )

        imports.append({
            "notebook": path.name,
            "cell_number": cell_number,
            "line_number": node.lineno,
            "module": module,
            "root_module": module.split(".")[0],
            "import_type": import_type,
            "import_context": import_context(
                node, parents
            ),
            "classification": classification,
            "distribution": distribution,
            "installed_version": version,
            "resolution_status": status
        })

        if status == "REVIEW":

            add_issue(
                cell_number,
                node.lineno,
                "Import resolution",
                module
            )

    for cell_number, cell in enumerate(
        notebook.get("cells", []),
        start=1
    ):

        if cell.get("cell_type") != "code":
            continue

        code_cells += 1

        source = cell.get("source", "")

        if isinstance(source, list):
            source = "".join(source)

        if not source.strip():
            empty_cells += 1
            continue

        cleaned, observations = prepare_source(source)

        for line, detail in observations:

            add_issue(
                cell_number,
                line,
                "Notebook-specific syntax",
                detail
            )

        if cleaned is None:
            unparsed_cells += 1
            continue

        try:
            tree = ast.parse(cleaned)

        except SyntaxError as error:

            unparsed_cells += 1

            add_issue(
                cell_number,
                error.lineno or 0,
                "AST parsing limitation",
                error.msg
            )

            continue

        parsed_cells += 1

        parents = build_parent_mapping(tree)

        for node in ast.walk(tree):

            # Direct imports: import pandas as pd
            if isinstance(node, ast.Import):

                for alias in node.names:

                    add_import(
                        alias.name,
                        node,
                        cell_number,
                        parents,
                        "import"
                    )

            # From imports: from sklearn.metrics import ...
            elif isinstance(node, ast.ImportFrom):

                module = (
                    "." * node.level
                    + (node.module or "")
                )

                add_import(
                    module,
                    node,
                    cell_number,
                    parents,
                    "from import",
                    relative=node.level > 0
                )

            elif isinstance(node, ast.Call):

                call_name = get_call_name(node)

                # Detect common dynamic import patterns.
                if call_name in {
                    "import_module",
                    "__import__"
                }:

                    if (
                        node.args
                        and isinstance(
                            node.args[0], ast.Constant
                        )
                        and isinstance(
                            node.args[0].value, str
                        )
                    ):

                        add_import(
                            node.args[0].value,
                            node,
                            cell_number,
                            parents,
                            "dynamic literal import",
                            relative=node.args[0].value.startswith(".")
                        )

                    else:

                        add_issue(
                            cell_number,
                            node.lineno,
                            "Dynamic import",
                            "Import target cannot be "
                            "resolved statically"
                        )

                # Flag dynamically executed code.
                if call_name in {"exec", "eval"}:

                    add_issue(
                        cell_number,
                        node.lineno,
                        "Dynamic code execution",
                        call_name
                    )

                # Identify operations that may require
                # additional runtime dependencies.
                if call_name in RUNTIME_RULES:

                    candidates, purpose = (
                        RUNTIME_RULES[call_name]
                    )

                    available = []

                    for candidate in candidates.split(";"):

                        version = installed_version(
                            candidate
                        )

                        if version:

                            available.append(
                                f"{candidate}=={version}"
                            )

                    runtime.append({
                        "notebook": path.name,
                        "cell_number": cell_number,
                        "line_number": node.lineno,
                        "operation": call_name,
                        "purpose": purpose,
                        "candidate_distributions": candidates,
                        "installed_candidates": ";".join(
                            available
                        ),
                        "explicit_engine": get_explicit_engine(
                            node
                        ),
                        "status": "REVIEW"
                    })

    validation = {
        "notebook": path.name,
        "checksum_verified": True,
        "code_cells": code_cells,
        "parsed_cells": parsed_cells,
        "empty_cells": empty_cells,
        "unparsed_cells": unparsed_cells,
        "import_occurrences": len(imports),
        "runtime_candidates": len(runtime),
        "review_issues": len(issues),
        "status": (
            "REVIEW" if issues else "PASS"
        )
    }

    return imports, runtime, issues, validation


# ============================================================
# 8. Consolidate third-party dependency evidence
# ============================================================

def summarize_dependencies(imports):

    grouped = defaultdict(
        lambda: {
            "modules": set(),
            "notebooks": set(),
            "versions": set(),
            "occurrences": 0
        }
    )

    for row in imports:

        if row["classification"] != "Third-party":
            continue

        distribution = normalize_name(
            row["distribution"]
        )

        group = grouped[distribution]

        group["modules"].add(row["root_module"])

        group["notebooks"].add(row["notebook"])

        group["versions"].add(
            row["installed_version"]
        )

        group["occurrences"] += 1

    summary = []

    for distribution, group in sorted(
        grouped.items()
    ):

        summary.append({
            "distribution": distribution,
            "installed_version": ";".join(
                sorted(group["versions"])
            ),
            "import_modules": ";".join(
                sorted(group["modules"])
            ),
            "notebook_count": len(group["notebooks"]),
            "import_occurrences": group["occurrences"],
            "notebooks": ";".join(
                sorted(group["notebooks"])
            ),
            "classification": "Direct import candidate"
        })

    return summary


# ============================================================
# 9. Execute audit and export documentation
# ============================================================

def main():

    active = load_active_notebooks()

    all_imports = []
    all_runtime = []
    all_issues = []
    all_validation = []

    print("HAMILTON NOTEBOOK DEPENDENCY AUDIT")
    print("=" * 80)

    for record in active:

        imports, runtime, issues, validation = (
            inspect_notebook(record)
        )

        all_imports.extend(imports)
        all_runtime.extend(runtime)
        all_issues.extend(issues)
        all_validation.append(validation)

        print(
            f"{record['notebook_name']}: "
            f"{len(imports)} imports, "
            f"{len(runtime)} runtime candidates, "
            f"{len(issues)} review issues"
        )

    summary = summarize_dependencies(all_imports)

    write_csv(
        OUTPUT_DIR / "notebook_dependency_inventory.csv",
        all_imports,
        [
            "notebook",
            "cell_number",
            "line_number",
            "module",
            "root_module",
            "import_type",
            "import_context",
            "classification",
            "distribution",
            "installed_version",
            "resolution_status"
        ]
    )

    write_csv(
        OUTPUT_DIR / "notebook_dependency_summary.csv",
        summary,
        [
            "distribution",
            "installed_version",
            "import_modules",
            "notebook_count",
            "import_occurrences",
            "notebooks",
            "classification"
        ]
    )

    write_csv(
        OUTPUT_DIR / "notebook_runtime_dependencies.csv",
        all_runtime,
        [
            "notebook",
            "cell_number",
            "line_number",
            "operation",
            "purpose",
            "candidate_distributions",
            "installed_candidates",
            "explicit_engine",
            "status"
        ]
    )

    write_csv(
        OUTPUT_DIR / "notebook_dependency_audit_issues.csv",
        all_issues,
        [
            "notebook",
            "cell_number",
            "line_number",
            "issue_type",
            "detail",
            "status"
        ]
    )

    write_csv(
        OUTPUT_DIR / "notebook_dependency_validation.csv",
        all_validation,
        [
            "notebook",
            "checksum_verified",
            "code_cells",
            "parsed_cells",
            "empty_cells",
            "unparsed_cells",
            "import_occurrences",
            "runtime_candidates",
            "review_issues",
            "status"
        ]
    )

    total_cells = sum(
        row["code_cells"]
        for row in all_validation
    )

    parsed_cells = sum(
        row["parsed_cells"]
        for row in all_validation
    )

    empty_cells = sum(
        row["empty_cells"]
        for row in all_validation
    )

    unparsed_cells = sum(
        row["unparsed_cells"]
        for row in all_validation
    )

    unresolved = [
        row for row in all_imports
        if row["resolution_status"] == "REVIEW"
    ]

    standard_modules = {
        row["root_module"]
        for row in all_imports
        if row["classification"] == "Standard library"
    }

    accounting_pass = (
        total_cells
        == parsed_cells + empty_cells + unparsed_cells
    )

    print("=" * 80)
    print("Notebooks audited:", len(active))
    print("Notebook checksums verified:", len(active))
    print("Total code cells:", total_cells)
    print("Parsed code cells:", parsed_cells)
    print("Empty code cells:", empty_cells)
    print("Unparsed code cells:", unparsed_cells)
    print("Total import occurrences:", len(all_imports))
    print("Unique standard library modules:", len(standard_modules))
    print("Resolved third-party distributions:", len(summary))
    print("Unresolved import occurrences:", len(unresolved))
    print("Runtime dependency candidates:", len(all_runtime))
    print("Audit review issues:", len(all_issues))

    print(
        "Code cell accounting:",
        "PASS" if accounting_pass else "FAIL"
    )

    print(
        "Dependency review status:",
        "REVIEW REQUIRED"
        if all_issues or all_runtime
        else "NO FLAGGED ISSUES"
    )

    print(
        "Audit execution:",
        "COMPLETED" if accounting_pass else "FAILED"
    )

    return 0 if accounting_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())

# Environment Preservation and Reproducibility

## 1. Purpose

This documentation preserves the pre-correction environment
baseline for the Hamilton Transit Accessibility Capstone.

Documentation generated at UTC: 2026-11-30T01:57:59.483996+00:00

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

The classification establishes 22 explicit
dependency candidates:

- Core analytical requirements: 13
- Supporting notebook requirements: 8
- Supplementary profiling requirements: 1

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

from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# ---------------------------------------------------------
# Project paths and output directory
# ---------------------------------------------------------

# Identify the project root from the script location.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Store generated figures separately from source scripts.
OUTPUT_DIR = PROJECT_ROOT / "outputs" / "report_figures"

# Create the output directory if it does not already exist.
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------
# Figure configuration
# ---------------------------------------------------------

# Logical workflow, not notebook execution order.
fig, ax = plt.subplots(figsize=(8.3, 10.6))

fig.subplots_adjust(
    left=.025,
    right=.975,
    top=.985,
    bottom=.015
)

ax.set(xlim=(0, 100), ylim=(0, 132))
ax.axis('off')

navy = '#20394f'
blue = '#eaf1f8'
green = '#e9f3ed'
purple = '#f1edf7'
grey = '#f3f5f6'

# ---------------------------------------------------------
# Diagram helper functions
# ---------------------------------------------------------

def box(x, y, w, h, title, body, fill):
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle='round,pad=0.35,rounding_size=1.2',
            facecolor=fill,
            edgecolor=navy,
            linewidth=.9
        )
    )

    ax.text(
        x + w / 2,
        y + h - 2.0,
        title,
        ha='center',
        va='top',
        fontsize=10.5,
        fontweight='bold',
        color=navy
    )

    ax.text(
        x + w / 2,
        y + h - 5.0,
        body,
        ha='center',
        va='top',
        fontsize=9.1,
        color='#263645',
        linespacing=1.35
    )


def arrow(x, y, x2, y2):
    ax.add_patch(
        FancyArrowPatch(
            (x, y),
            (x2, y2),
            arrowstyle='-|>',
            mutation_scale=12,
            color=navy,
            linewidth=1.1,
            shrinkA=0,
            shrinkB=0
        )
    )


def line(xs, ys):
    ax.plot(xs, ys, color=navy, lw=1.1)


# ---------------------------------------------------------
# Stage 1 — Data sources
# ---------------------------------------------------------

box(
    2, 118, 46, 12,
    'Census and geographic data',
    'Census Profile • GeoSuite\n'
    '2021 census tract and subdivision boundaries',
    blue
)

box(
    52, 118, 46, 12,
    'HSR GTFS Static',
    'Seven relational source files\n'
    'June–December 2026 feed',
    green
)

# ---------------------------------------------------------
# Stage 2 — Data validation
# ---------------------------------------------------------

box(
    2, 101, 46, 13,
    'Census validation | NB06–07',
    'Profiling and geographic validation\n'
    'Historical count reconciliation',
    blue
)

box(
    52, 101, 46, 13,
    'GTFS validation | NB01–03',
    'Exploration and referential checks\n'
    'Service calendar validation',
    green
)

# ---------------------------------------------------------
# Stage 3 — Data transformation
# ---------------------------------------------------------

box(
    2, 84, 46, 13,
    'Growth analysis | NB08–09',
    'Population and dwelling change\n'
    '2016–2021 • density and distributions',
    blue
)

box(
    52, 84, 46, 13,
    'GTFS transformation | NB04',
    'Calendar exceptions and boarding rules\n'
    'Date-specific service aggregation',
    green
)

# ---------------------------------------------------------
# Stage 4 — Spatial analysis
# ---------------------------------------------------------

box(
    2, 67, 46, 13,
    'Spatial mapping | NB10',
    'Validated tract geometries\n'
    'Demographic growth maps',
    blue
)

box(
    52, 67, 46, 13,
    'Transit accessibility | NB05',
    '400 m representative-point catchment\n'
    'Boardable departures and coverage',
    green
)

# Connect the parallel census and GTFS branches.
for x in (25, 75):
    for y in (118, 101, 84):
        arrow(x, y - .4, x, y - 3.6)

# Merge the two analytical branches.
line(
    [25, 25, 75, 75],
    [66.6, 64, 64, 66.6]
)

arrow(50, 64, 50, 61.4)

# ---------------------------------------------------------
# Stage 5 — Census–transit integration
# ---------------------------------------------------------

box(
    12, 49, 76, 12,
    'Census–transit integration | NB11',
    '150 validated census tracts • 35 non-spatial columns\n'
    'Descriptive, bivariate and spatial analysis',
    grey
)

# Separate deterministic screening from ML evaluation.
line([50, 50], [48.6, 46.5])
line([25, 75], [46.5, 46.5])

arrow(25, 46.5, 25, 44.4)
arrow(75, 46.5, 75, 44.4)

# ---------------------------------------------------------
# Stage 6 — Deterministic baseline and machine learning
# ---------------------------------------------------------

box(
    2, 13, 46, 31,
    'Deterministic screening | NB12',
    'Full-cohort descriptive thresholds\n'
    'A: population-only growth + low access\n'
    'B: population or dwelling growth + low access\n\n'
    'Threshold sensitivity • 400/600/800 m\n'
    'July 7 vs November 3, 2026\n'
    'Robustness and computational efficiency\n\n'
    'Primary planning framework',
    blue
)

box(
    52, 13, 46, 31,
    'Machine learning | NB13',
    'Outer training: 112 • holdout: 38\n'
    'Training-only and fold-training thresholds\n'
    'Dummy • logistic regression • random forest\n'
    'Balanced/unweighted LR and RF\n\n'
    'Random and geographic cross-validation\n'
    'Average precision • held-out metrics\n'
    'Efficiency • feature dependence/importance\n'
    'Formal champion selection',
    purple
)

# Connect both evaluation branches to the final findings.
line(
    [25, 25, 75, 75],
    [12.6, 10.5, 10.5, 12.6]
)

arrow(50, 10.5, 50, 8.4)

# ---------------------------------------------------------
# Stage 7 — Research findings and stakeholder value
# ---------------------------------------------------------

box(
    2, 0, 96, 8,
    'Research findings and stakeholder value',
    'RQ1: growth • RQ2: accessibility • '
    'RQ3: gaps and robustness',
    green
)

# NB07 also supplies the validated geometry required by NB05.
# The cross-branch dependency is documented in the report note.

# ---------------------------------------------------------
# Export final report figures
# ---------------------------------------------------------

# Preserve editable text in the SVG version.
plt.rcParams['svg.fonttype'] = 'none'

for ext in ('png', 'svg'):

    output_path = (
        OUTPUT_DIR / f'figure_02_analytical_pipeline.{ext}'
    )

    fig.savefig(
        output_path,
        dpi=300,
        facecolor='white'
    )

    print(f"Figure saved successfully: {output_path}")

# Release figure resources after exporting both formats.
plt.close(fig)

print("\nFigure 2 generation completed successfully.")
print(f"Output directory: {OUTPUT_DIR}")
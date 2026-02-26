"""
=============================================================
STEP 4 — METHODOLOGY DOCUMENT (print to console / save as text)
=============================================================
PURPOSE:
    Every serious data reporting project for a leadership audience
    needs a written methodology — explaining what decisions were
    made, why, and what the limitations are.

    For GGH, this document would be shared with the working group
    (Decision Support + Organizational Development) and would
    accompany any dashboard or report.

    This script prints the document AND saves it as a .txt file.

HOW TO RUN:
    python step4_methodology.py
=============================================================
"""

doc = """
╔══════════════════════════════════════════════════════════════════════════╗
║         METHODOLOGY & DATA DECISIONS DOCUMENT                          ║
║         Workforce Experience Survey Reporting Tool                     ║
║         GGH Proof-of-Concept · IBM HR Analytics Dataset                ║
╚══════════════════════════════════════════════════════════════════════════╝

─────────────────────────────────────────────────────────────────────
1. DATA SOURCE
─────────────────────────────────────────────────────────────────────
Dataset:    IBM HR Analytics Employee Attrition & Performance
            (Kaggle: pavansubhasht/ibm-hr-analytics-attrition-dataset)
Year 1:     1,470 employees, treated as "Survey Year 2024"
Year 2:     1,543 employees, simulated from Year 1 with structural changes
            (treated as "Survey Year 2025")

This dataset is a fictional but realistic HR dataset created by IBM
data scientists. It contains 35 columns including department, job role,
demographics, and five satisfaction/experience scores (1-4 scale).

─────────────────────────────────────────────────────────────────────
2. METRIC DEFINITIONS
─────────────────────────────────────────────────────────────────────
All scores are on a 1-4 Likert-type scale:
  1 = Low / Poor
  2 = Medium
  3 = High
  4 = Very High / Excellent

Column in data          │ What it represents in GGH context
────────────────────────┼──────────────────────────────────────────────────
PsychSafety             │ Psychological safety proxy
                        │ (raw: EnvironmentSatisfaction)
                        │ → How safe staff feel to speak up / be themselves
JobSatisfaction         │ Overall job satisfaction
TeamRelations           │ Quality of workplace relationships
                        │ (raw: RelationshipSatisfaction)
WorkLifeBalance         │ Work-life balance satisfaction
Engagement              │ Level of engagement and involvement
                        │ (raw: JobInvolvement)

Performance target: 3.0 / 4.0 (75%) — all metrics below this
threshold are flagged for action planning attention.

─────────────────────────────────────────────────────────────────────
3. YEAR 2 SIMULATION DECISIONS
─────────────────────────────────────────────────────────────────────
The following deliberate decisions were made when creating the
Year 2 (2025) dataset:

  a) STAFF TURNOVER (10% leave, 15% new hires)
     Rationale: Real surveys never have identical staff populations.
     10% attrition mirrors industry baselines. New hire attributes
     were randomised to avoid cloning.

  b) SCORE VARIATION (±1 random noise per metric per employee)
     Rationale: Satisfaction scores change year-over-year. Small
     random perturbation (clip to 1-4 range) simulates realistic drift.

  c) ROLE SPLIT — THE KEY GGH CHALLENGE
     In Year 2 (2025), the "Manager" role was split into:
       • "Manager"        (JobLevel 1-3: junior managers)
       • "Senior Manager" (JobLevel 4-5: experienced senior managers)

     This directly mirrors GGH's 2026 structural change where
     Managers are added alongside existing Directors.

─────────────────────────────────────────────────────────────────────
4. YEAR-OVER-YEAR COMPARISON METHODOLOGY (THE ROLE-SPLIT PROBLEM)
─────────────────────────────────────────────────────────────────────
PROBLEM:
  "Manager" (2024) ≠ "Manager" (2025)
  The 2024 Manager population is the parent of BOTH
  2025 Manager + 2025 Senior Manager populations.

  Comparing 2024 Manager scores directly to 2025 Manager scores
  is MISLEADING because:
    - The 2025 "Manager" group is only the junior tier
    - The 2025 "Senior Manager" group is the senior tier
    - Together they represent what was previously one group

SOLUTION — TWO PARALLEL VIEWS:

  View A: HARMONISED (used for year-over-year comparison)
    • 2025 "Manager" + "Senior Manager" are COMBINED under
      "Manager (Combined)" label
    • This makes 2024 vs 2025 a fair, apples-to-apples comparison
    • Recommended for: leadership year-over-year trend reports

  View B: SPLIT (used for 2025 internal analysis only)
    • 2025 data shows "Manager" and "Senior Manager" separately
    • Shows how the two tiers differ from each other
    • Recommended for: 2025 operational reporting, Manager support
    • ⚠ Should NOT be compared directly to 2024 "Manager" figures

IMPLEMENTATION:
  A "HarmonisedRole" column was created that maps both 2025 tiers
  back to "Manager (Combined)" for View A.
  All dashboard leadership views use this methodology.

─────────────────────────────────────────────────────────────────────
5. DEMOGRAPHIC ANALYSIS NOTES
─────────────────────────────────────────────────────────────────────
Protected grounds breakdowns (gender, age, education) are provided
for EDI analysis purposes.

  IMPORTANT CAVEATS:
    a) Small group sizes in some categories (particularly Human
       Resources department: n=60-63) mean averages are less stable
       and should be interpreted cautiously.

    b) Demographic data in this dataset is limited to Gender,
       Age, and Education Field. In the real GGH context, additional
       protected grounds data may be available and should be included.

    c) Statistical significance testing has NOT been applied in this
       proof-of-concept. For formal EDI reporting, differences between
       groups should be tested for significance before conclusions
       are drawn.

    d) This analysis should be reviewed by a qualified EDI specialist
       before being used to inform decisions about specific groups.

─────────────────────────────────────────────────────────────────────
6. ACTION PLANNING FRAMEWORK
─────────────────────────────────────────────────────────────────────
Departments are ranked by their "Total Negative Gap" — the sum of
all metric scores that fall below the target of 3.0.

Gap = Score Target (3.0)
  Negative gap → below target → needs attention
  Positive gap → above target → performing well

Priority ranking:
  Priority 1: Largest total negative gap → highest need for action
  Priority 2: Second largest
  Priority 3: Smallest (still below target but least urgent)

ACTION PLANNING TRACKER — SUGGESTED NEXT STEPS:
  For each priority department, leadership should:
    1. Review the specific metrics with the largest gaps
    2. Consult department staff for qualitative context
    3. Set a specific, measurable improvement target
    4. Identify 2-3 concrete interventions
    5. Schedule a 6-month check-in before next survey cycle

─────────────────────────────────────────────────────────────────────
7. POWER BI INTEGRATION NOTES
─────────────────────────────────────────────────────────────────────
The CSV files in the outputs/ folder are designed to import directly
into Power BI as individual data sources. Recommended approach:

  combined_both_years.csv  → Main fact table (all employee records)
  summary_by_year.csv      → KPI card visuals
  by_department.csv        → Department bar/line charts
  by_gender.csv            → EDI demographic visuals
  by_ageband.csv           → EDI demographic visuals
  by_education.csv         → EDI demographic visuals
  leadership_comparison.csv→ Leadership-tier comparisons
  yoy_with_role_split.csv  → Role-split methodology visuals
  attrition_risk.csv       → Risk monitoring table
  action_planning.csv      → Action planning tracker table

  In Power BI, use the "SurveyYear" column as a slicer on all
  visuals. The "HarmonisedRole" column in yoy_with_role_split.csv
  controls which comparison view is displayed — filter
  ComparisonNote to toggle between harmonised and split views.

─────────────────────────────────────────────────────────────────────
8. LIMITATIONS & FUTURE IMPROVEMENTS
─────────────────────────────────────────────────────────────────────
  • Year 2 data is simulated — real GGH 2026 data will replace it
  • The IBM dataset has only 3 departments — real GGH has more
  • No confidence intervals or significance tests are computed
  • The action planning tracker is currently static (scores only)
    → Future version: add owner, action, due date, status columns
  • No longitudinal employee tracking (same person across years)
    → Future version: match employees by ID across years for
      individual change analysis

─────────────────────────────────────────────────────────────────────
Prepared by: [Student Name]
Date:        [Date]
Working group: GGH Decision Support + Organizational Development
─────────────────────────────────────────────────────────────────────
"""

print(doc)

with open("outputs/methodology_document.txt", "w") as f:
    f.write(doc)

print("\n Saved → outputs/methodology_document.txt")

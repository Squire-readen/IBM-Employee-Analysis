
import pandas as pd
import numpy as np
import os
os.makedirs("outputs", exist_ok=True)   # create outputs folder if it doesn't exist

# LOAD COMBINED DATA 
df = pd.read_csv(r"data\combined_both_years.csv")
print(f" Loaded combined data: {df.shape[0]} rows")

# Define the columns we consider "experience/satisfaction metrics"
SCORE_COLS = [
    "JobSatisfaction",
    "PsychSafety",        # proxy for psychological safety (EnvironmentSatisfaction)
    "TeamRelations",
    "WorkLifeBalance",
    "Engagement"
]

# HELPER FUNCTION ───
def score_summary(dataframe, group_col=None):
    """
    Compute mean scores for all SCORE_COLS, optionally grouped by a column.

    Parameters:
        dataframe : the DataFrame to summarise
        group_col : if provided, group by this column before averaging
                    e.g. "Department" or "Gender"

    Returns:
        DataFrame with mean scores, rounded to 2 decimal places
    """
    if group_col:
        result = dataframe.groupby(group_col)[SCORE_COLS].mean().round(2)
    else:
        result = dataframe[SCORE_COLS].mean().round(2).to_frame().T

    return result


# ═════════════════════════════════════════════════════════════════════════════
# ANALYSIS 1 — OVERALL SUMMARY BY SURVEY YEAR
# ═════════════════════════════════════════════════════════════════════════════
# This gives us the top-line numbers: "How did satisfaction change 2024→2025?"
print("\n── Analysis 1: Overall by Year")

summary_year = df.groupby("SurveyYear")[SCORE_COLS].mean().round(2)

# Also add employee count and attrition rate per year
summary_year["HeadCount"] = df.groupby("SurveyYear").size()
# .size() counts the number of rows in each group

summary_year["AttritionRate_pct"] = (
    df.groupby("SurveyYear")["Attrition"]
    .apply(lambda x: round((x == "Yes").mean() * 100, 1))

)

print(summary_year)
summary_year.to_csv("outputs/summary_by_year.csv")
print(" Saved → outputs/summary_by_year.csv")


# ═════════════════════════════════════════════════════════════════════════════
# ANALYSIS 2 — BREAKDOWN BY DEPARTMENT × YEAR
# ═════════════════════════════════════════════════════════════════════════════
print("\n── Analysis 2: By Department × Year")

by_dept = (
    df.groupby(["SurveyYear", "Department"])[SCORE_COLS]
    .mean()
    .round(2)
    .reset_index()
)

# Add headcount per department per year
dept_counts = df.groupby(["SurveyYear", "Department"]).size().reset_index(name="HeadCount")
# name="HeadCount" names the count column — without this it defaults to 0

by_dept = by_dept.merge(dept_counts, on=["SurveyYear", "Department"])

print(by_dept.to_string())
by_dept.to_csv("outputs/by_department.csv", index=False)
print(" Saved → outputs/by_department.csv")


# ═════════════════════════════════════════════════════════════════════════════
# ANALYSIS 3 — DEMOGRAPHIC BREAKDOWNS (protected grounds analysis)
# ═════════════════════════════════════════════════════════════════════════════
print("\n── Analysis 3: Demographic Breakdowns")

# By Gender
by_gender = (
    df.groupby(["SurveyYear", "Gender"])[SCORE_COLS]
    .mean().round(2).reset_index()
)
by_gender.to_csv("outputs/by_gender.csv", index=False)
print(f"   Gender breakdown: {by_gender.shape[0]} rows saved")

# By Age Band
by_age = (
    df.groupby(["SurveyYear", "AgeBand"])[SCORE_COLS]
    .mean().round(2).reset_index()
)
by_age.to_csv("outputs/by_ageband.csv", index=False)
print(f"   Age band breakdown: {by_age.shape[0]} rows saved")

# By Education Field
by_edu = (
    df.groupby(["SurveyYear", "EducationField"])[SCORE_COLS]
    .mean().round(2).reset_index()
)
by_edu.to_csv("outputs/by_education.csv", index=False)
print(f"   Education breakdown: {by_edu.shape[0]} rows saved")

print(" Saved all demographic outputs")


# ═════════════════════════════════════════════════════════════════════════════
# ANALYSIS 4 — LEADERSHIP vs ALL-STAFF COMPARISON
# ═════════════════════════════════════════════════════════════════════════════
print("\n── Analysis 4: Leadership vs All-Staff")

leadership_comparison = []

for year in [2024, 2025]:
    year_df = df[df["SurveyYear"] == year]          # filter to one year
    leaders = year_df[year_df["IsLeadership"] == True]   # only leaders
    staff   = year_df[year_df["IsLeadership"] == False]  # non-leadership

    for group_name, group_df in [("All Staff", year_df),
                                   ("Leadership", leaders),
                                   ("Non-Leadership", staff)]:
        row = {"SurveyYear": year, "Group": group_name, "N": len(group_df)}
        for col in SCORE_COLS:
            row[col] = round(group_df[col].mean(), 2)
        leadership_comparison.append(row)

leadership_df = pd.DataFrame(leadership_comparison)
print(leadership_df.to_string())
leadership_df.to_csv("outputs/leadership_comparison.csv", index=False)
print(" Saved → outputs/leadership_comparison.csv")


# ═════════════════════════════════════════════════════════════════════════════
# ANALYSIS 5 — YEAR-OVER-YEAR WITH ROLE-SPLIT METHODOLOGY
# ═════════════════════════════════════════════════════════════════════════════

print("\n── Analysis 5: YoY with Role Split Methodology")

df_yoy = df.copy()

# Create a "harmonised role" column that collapses the split back together
# for fair YoY comparison
def harmonise_role(row):
    """
    Map Year 2 split roles back to comparable Year 1 categories.
    This function is applied row-by-row using .apply() below.
    """
    if row["JobRole"] in ["Manager", "Senior Manager"]:
        return "Manager (Combined)"   # harmonised label for comparison
    return row["JobRole"]             # all other roles stay as-is


df_yoy["HarmonisedRole"] = df_yoy.apply(harmonise_role, axis=1)

# Now compute scores by harmonised role × year
yoy_harmonised = (
    df_yoy.groupby(["SurveyYear", "HarmonisedRole"])[SCORE_COLS]
    .mean().round(2).reset_index()
)
yoy_harmonised["ComparisonNote"] = "Harmonised — Manager+SeniorMgr combined for YoY"

# Also compute the split view (just for 2025) to show the new structure
yoy_split_2025 = (
    df_yoy[df_yoy["SurveyYear"] == 2025]
    .groupby("JobRole")[SCORE_COLS]
    .mean().round(2).reset_index()
)
yoy_split_2025["SurveyYear"] = 2025
yoy_split_2025 = yoy_split_2025.rename(columns={"JobRole": "HarmonisedRole"})
yoy_split_2025["ComparisonNote"] = "Split view — actual 2025 structure"

# Combine harmonised + split into one output file
yoy_final = pd.concat([yoy_harmonised, yoy_split_2025], ignore_index=True)

print(yoy_final[["SurveyYear","HarmonisedRole","PsychSafety","JobSatisfaction","ComparisonNote"]].to_string())
yoy_final.to_csv("outputs/yoy_with_role_split.csv", index=False)
print(" Saved → outputs/yoy_with_role_split.csv")


# ═════════════════════════════════════════════════════════════════════════════
# ANALYSIS 6 — ATTRITION RISK BY DEPARTMENT AND SATISFACTION
# ═════════════════════════════════════════════════════════════════════════════
print("\n── Analysis 6: Attrition Risk")

df["AttritionBinary"] = (df["Attrition"] == "Yes").astype(int)

attrition_risk = (
    df.groupby(["SurveyYear", "Department"])
    .agg(
        AttritionRate=("AttritionBinary", lambda x: round(x.mean() * 100, 1)),
        AvgPsychSafety=("PsychSafety", "mean"),
        AvgJobSatisfaction=("JobSatisfaction", "mean"),
        HeadCount=("EmployeeNumber", "count")
    )
    .round(2)
    .reset_index()
)

# Flag departments with both low PsychSafety AND high attrition as high risk
attrition_risk["RiskFlag"] = (
    (attrition_risk["AvgPsychSafety"] < 2.5) &        # low psych safety
    (attrition_risk["AttritionRate"] > 15)             # high attrition
).map({True: "HIGH RISK", False: "OK"})
print(attrition_risk.to_string())
attrition_risk.to_csv("outputs/attrition_risk.csv", index=False)
print(" Saved → outputs/attrition_risk.csv")


# ═════════════════════════════════════════════════════════════════════════════
# ANALYSIS 7 — ACTION PLANNING SCORES
# ═════════════════════════════════════════════════════════════════════════════
print("\n── Analysis 7: Action Planning Scores")

TARGET_SCORE = 3.0   # 3.0/4.0, i.e 70% and above

# Use the most recent year for action planning
latest_year = df["SurveyYear"].max()
df_latest = df[df["SurveyYear"] == latest_year]

action = df_latest.groupby("Department")[SCORE_COLS].mean().round(2)

# Compute gap: negative means BELOW target (needs action), positive means above
for col in SCORE_COLS:
    action[f"{col}_Gap"] = (action[col] - TARGET_SCORE).round(2)
    # Column naming convention: "PsychSafety_Gap" = PsychSafety score minus target
    # Negative gap → below target → priority for action planning

# Add a priority score: sum of all negative gaps (more negative = higher priority)
gap_cols = [c for c in action.columns if c.endswith("_Gap")]

action["TotalNegativeGap"] = action[gap_cols].clip(upper=0).sum(axis=1)
# set positive values to 0 (we only want to sum deficits)

# Sort: most negative first = highest priority
action = action.sort_values("TotalNegativeGap")

action["ActionPriority"] = range(1, len(action) + 1)
# Assign rank 1 (highest priority) to 3 (lowest priority)

print(action[["JobSatisfaction","PsychSafety","TotalNegativeGap","ActionPriority"]].to_string())
action.to_csv("outputs/action_planning.csv")
print(" Saved → outputs/action_planning.csv")

print("\n" + "="*60)
print("  ALL ANALYSIS COMPLETE — outputs/ folder is ready")
print("="*60)
print("Files created:")
for f in sorted(os.listdir("outputs")):
    size = os.path.getsize(f"outputs/{f}")
    print(f"   {f}  ({size:,} bytes)")

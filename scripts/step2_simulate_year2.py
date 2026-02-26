import pandas as pd
import numpy as np
import os

np.random.seed(99)   # different seed from step 1 so Year 2 varies independently

# 1: LOAD CLEANED YEAR1 DATA
df1 = pd.read_csv("data/year1_clean.csv")
print(f" Loaded Year 1 data: {df1.shape[0]} employees")
print(f"   Manager count in Year 1: {(df1['JobRole'] == 'Manager').sum()}")


# 2a: SIMULATE STAFF TURNOVER  

n_to_remove = 70
employees_to_remove = np.random.choice(
    df1["EmployeeNumber"].values,   
    size=n_to_remove,
    replace=False
) 

# Keep only rows where EmployeeNumber is NOT in the removal list
df2 = df1[~df1["EmployeeNumber"].isin(employees_to_remove)].copy()
print(f" Removed {n_to_remove} employees ({round(n_to_remove*100/len(df1))}%) → {len(df2)} remain")


# 2b: ADD NEW EMPLOYEES 
n_new_hires = int(len(df1) * 0.15)   # 15% new hires

# For new hires, we sample (with replacement) from existing rows as a template
# then scramble their individual values to make them unique
new_hires = df2.sample(n=n_new_hires, replace=True).copy()

# Assign new unique employee numbers (continue from where Year 1 left off)
max_existing_id = df1["EmployeeNumber"].max()
new_hires["EmployeeNumber"] = range(
    max_existing_id + 1,
    max_existing_id + 1 + n_new_hires
)

# Randomize new hires' key attributes so they're not clones of existing staff
new_hires["Age"] = np.random.randint(22, 45, size=n_new_hires)
new_hires["YearsAtCompany"] = np.random.randint(0, 3, size=n_new_hires)
new_hires["MonthlyIncome"] = np.random.randint(2000, 12000, size=n_new_hires)

# Recreate AgeBand for the new hires based on their new Ages
new_hires["AgeBand"] = pd.cut(
    new_hires["Age"],
    bins=[17, 25, 35, 45, 60],
    labels=["18-25", "26-35", "36-45", "46-60"]
)
# Concat both dataframes
df2 = pd.concat([df2, new_hires], ignore_index=True)

print(f"✔ Added {n_new_hires} new hires → {len(df2)} total employees in Year 2")


# 2C: APPLY THE STRUCTURAL ROLE CHANGE 

# First, find all employees who were "Manager" in Year 1
manager_mask = df2["JobRole"] == "Manager"
print(f"\n── Role Split (The Core Challenge) ──")
print(f"   Managers before split: {manager_mask.sum()}")

# Apply conditional logic: if JobLevel >= 4, upgrade to Senior Manager
# np.where(condition, value_if_true, value_if_false) — vectorized if/else
df2.loc[manager_mask, "JobRole"] = np.where(
    df2.loc[manager_mask, "JobLevel"] >= 4,   # condition
    "Senior Manager",                          # True → Senior Manager
    "Manager"                                  # False → stays Manager
)

# Check how the split landed
n_senior = (df2["JobRole"] == "Senior Manager").sum()
n_manager = (df2["JobRole"] == "Manager").sum()
print(f"   After split:")
print(f"     • Manager:        {n_manager}")
print(f"     • Senior Manager: {n_senior}")
print(f"     • Total:          {n_manager + n_senior} (should equal {manager_mask.sum()})")


# 2D: UPDATE LEADERSHIP FLAG FOR NEW STRUCTURE 
# Senior Manager is now also a leadership role (it didn't exist before)
leadership_roles_y2 = [
    "Manager", "Senior Manager",
    "Manufacturing Director", "Research Director"
]
df2["IsLeadership"] = df2["JobRole"].isin(leadership_roles_y2)
print(f"\n Updated IsLeadership flag → {df2['IsLeadership'].sum()} leaders in Year 2")


# 2E: SIMULATE GENUINE SCORE CHANGES YEAR OVER YEAR 
# Satisfaction scores shouldn't be identical both years — that's unrealistic.
score_cols = ["JobSatisfaction", "PsychSafety", "TeamRelations",
              "WorkLifeBalance", "Engagement"]

for col in score_cols:
    noise = np.random.randint(-1, 2, size=len(df2))  # -1, 0, or +1 per row
    df2[col] = df2[col] + noise
    # Clip keeps values within the valid 1–4 range
    # Any value below 1 becomes 1; any above 4 becomes 4
    df2[col] = df2[col].clip(lower=1, upper=4)

print(" Applied realistic score variation across all satisfaction metrics")


# 2F: REFRESH LABEL COLUMNS FOR UPDATED SCORES 
satisfaction_labels = {1: "Low", 2: "Medium", 3: "High", 4: "Very High"}
df2["JobSatisfaction_Label"] = df2["JobSatisfaction"].map(satisfaction_labels)
df2["PsychSafety_Label"]     = df2["PsychSafety"].map(satisfaction_labels)
df2["TeamRelations_Label"]   = df2["TeamRelations"].map(satisfaction_labels)
df2["WorkLifeBalance_Label"] = df2["WorkLifeBalance"].map(satisfaction_labels)

# 2G: TAG AS YEAR 2  ─
df2["SurveyYear"] = 2025

print(f"\n Year 2 dataset: {df2.shape[0]} rows × {df2.shape[1]} columns")


# 2H: COMBINE BOTH YEARS INTO ONE MASTER FILE 
combined = pd.concat([df1, df2], ignore_index=True)

print(f"\n Combined (both years): {combined.shape[0]} rows total")
print(f"   Year 2024: {(combined['SurveyYear'] == 2024).sum()} rows")
print(f"   Year 2025: {(combined['SurveyYear'] == 2025).sum()} rows")

# SAVE OUTPUT FILES  
df2.to_csv(r"data\year2_simulated.csv", index=False)
combined.to_csv(r"data\combined_both_years.csv", index=False)

print("\n Saved → year2_simulated.csv")
print(" Saved → combined_both_years.csv")
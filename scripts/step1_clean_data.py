
import pandas as pd   
import os             

# load data
raw_path = "data/survey_year1.csv"
df = pd.read_csv(raw_path)

print(f"Loaded raw data: {df.shape[0]} rows × {df.shape[1]} columns")

# drop columns with no analytical value
cols_to_drop = ["EmployeeCount", "Over18", "StandardHours"]
df = df.drop(columns=cols_to_drop)

print(f" Dropped {len(cols_to_drop)} constant columns → {df.shape[1]} columns remain")

# rename columns for clarity
df = df.rename(columns={
    "EnvironmentSatisfaction": "PsychSafety",   # This is our proxy for psychological safety — the key GGH metric
    "RelationshipSatisfaction": "TeamRelations",
    "JobInvolvement": "Engagement",
})

print(" Renamed key columns for clarity")


# Check for missing values
null_counts = df.isnull().sum()
total_nulls = null_counts.sum()  

if total_nulls == 0:
    print(" No missing values found — data is complete")
else:
    print(f" Found {total_nulls} missing values:")
    print(null_counts[null_counts > 0])  # only show columns that have nulls


# Create column survey year = 2024, simulating database
df["SurveyYear"] = 2024

print("Added SurveyYear = 2024 to all rows")


#   CREATE AGE BAND COLUMN  (or age range) 
df["AgeBand"] = pd.cut(
    df["Age"],
    bins=[17, 25, 35, 45, 60],
    labels=["18-25", "26-35", "36-45", "46-60"]
)
# We use 17 as the left edge (not 18) because pd.cut uses (left, right] intervals
# meaning the left boundary is EXCLUDED and the right is INCLUDED.

print("✔ Created AgeBand column")


#   CREATE LEADERSHIP FLAG COLUMN  
leadership_roles = ["Manager", "Manufacturing Director", "Research Director"]

df["IsLeadership"] = df["JobRole"].isin(leadership_roles)
print(f" Created IsLeadership flag ({df['IsLeadership'].sum()} leaders identified)")


#   ENCODE SATISFACTION SCORES WITH LABELS 
satisfaction_labels = {1: "Low", 2: "Medium", 3: "High", 4: "Very High"}

# replace each value using the satisfaction_labels dictionary as a lookup table
df["JobSatisfaction_Label"]   = df["JobSatisfaction"].map(satisfaction_labels)
df["PsychSafety_Label"]       = df["PsychSafety"].map(satisfaction_labels)
df["TeamRelations_Label"]     = df["TeamRelations"].map(satisfaction_labels)
df["WorkLifeBalance_Label"]   = df["WorkLifeBalance"].map(satisfaction_labels)

print(" Added human-readable label columns for satisfaction scores")


#   VERIFY FINAL SHAPE AND SAVE   
print(f"\n Final cleaned dataset: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"   Columns: {df.columns.tolist()}\n")

# Save to CSV
output_path = "data/year1_clean.csv"
df.to_csv(output_path, index=False)

print(f" Saved to {output_path}")


import pandas as pd
import os

# Project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "validated_students.csv"
)

OUTPUT_PATH = os.path.join(
    BASE_DIR,
    "reports",
    "student_support_tiers.csv"
)

# Load validated student data
df = pd.read_csv(DATA_PATH)

# Assign support tiers
def assign_support_tier(risk_level):

    if risk_level == "Low":
        return "Tier 1"

    elif risk_level == "Medium":
        return "Tier 2"

    elif risk_level == "High":
        return "Tier 3"

    else:
        return "Unknown"


# Assign support actions
def assign_support_action(risk_level):

    if risk_level == "Low":
        return "Regular Monitoring"

    elif risk_level == "Medium":
        return "Faculty Review"

    elif risk_level == "High":
        return "Priority Intervention"

    else:
        return "Manual Review"


# Create new columns
df["support_tier"] = df["risk_level"].apply(
    assign_support_tier
)

df["support_action"] = df["risk_level"].apply(
    assign_support_action
)

# Display results
print("STUDENT SUPPORT TIER RESULTS")

print("\nSupport Tier Distribution:")
print(df["support_tier"].value_counts())

print("\nSample Student Recommendations:")
print(df[[
    "student_id",
    "risk_level",
    "support_tier",
    "support_action"
]].head(15))

# Save output
df.to_csv(OUTPUT_PATH, index=False)

print("\nSupport tier report saved successfully!")
print(OUTPUT_PATH)

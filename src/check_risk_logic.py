
import pandas as pd
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "validated_students.csv"
)

df = pd.read_csv(DATA_PATH)

print("RISK POINTS DISTRIBUTION")
print(df["risk_points"].value_counts().sort_index())

print("\nRISK LEVEL VS RISK POINTS")
print(pd.crosstab(
    df["risk_points"],
    df["risk_level"]
))

print("\nRISK LEVEL VS INTERVENTION")
print(pd.crosstab(
    df["risk_level"],
    df["intervention_recommended"]
))

print("\nSAMPLE STUDENT RECORDS")
print(df[[
    "attendance_pct",
    "assessment_avg_pct",
    "assignment_completion_pct",
    "risk_points",
    "risk_level",
    "intervention_recommended"
]].head(15))

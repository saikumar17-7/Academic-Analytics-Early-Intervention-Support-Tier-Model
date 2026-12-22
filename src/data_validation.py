
import pandas as pd
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR, "data",
    "synthetic_student_records_500.csv"
)

OUTPUT_PATH = os.path.join(
    BASE_DIR, "data",
    "validated_students.csv"
)

df = pd.read_csv(DATA_PATH)

print("TOTAL STUDENTS:", len(df))

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS:", df.duplicated().sum())

# Check duplicate student IDs
print("\nDUPLICATE STUDENT IDs:",
      df["student_id"].duplicated().sum())

# Validate percentage columns
percentage_columns = [
    "attendance_pct",
    "assessment_avg_pct",
    "assignment_completion_pct",
    "previous_term_avg_pct",
    "current_term_avg_pct"
]

print("\nINVALID PERCENTAGE VALUES:")

for col in percentage_columns:
    invalid = ((df[col] < 0) | (df[col] > 100)).sum()
    print(col, ":", invalid)

# Remove exact duplicate records
df = df.drop_duplicates()

# Save validated dataset
df.to_csv(OUTPUT_PATH, index=False)

print("\nVALIDATION COMPLETED!")
print("Validated records:", len(df))
print("Saved to:", OUTPUT_PATH)

import pandas as pd
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR, "data",
    "synthetic_student_records_500.csv"
)

OUTPUT_PATH = os.path.join(
    BASE_DIR, "data",
    "validated_students.csv"
)

df = pd.read_csv(DATA_PATH)

print("TOTAL STUDENTS:", len(df))

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS:", df.duplicated().sum())

# Check duplicate student IDs
print("\nDUPLICATE STUDENT IDs:",
      df["student_id"].duplicated().sum())

# Validate percentage columns
percentage_columns = [
    "attendance_pct",
    "assessment_avg_pct",
    "assignment_completion_pct",
    "previous_term_avg_pct",
    "current_term_avg_pct"
]

print("\nINVALID PERCENTAGE VALUES:")

for col in percentage_columns:
    invalid = ((df[col] < 0) | (df[col] > 100)).sum()
    print(col, ":", invalid)

# Remove exact duplicate records
df = df.drop_duplicates()

# Save validated dataset
df.to_csv(OUTPUT_PATH, index=False)

print("\nVALIDATION COMPLETED!")
print("Validated records:", len(df))
print("Saved to:", OUTPUT_PATH)

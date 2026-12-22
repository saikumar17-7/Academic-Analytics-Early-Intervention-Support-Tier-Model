
import pandas as pd
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR, "data",
    "validated_students.csv"
)

REPORT_PATH = os.path.join(
    BASE_DIR, "reports",
    "academic_summary.csv"
)

df = pd.read_csv(DATA_PATH)

print("ACADEMIC ANALYTICS REPORT")
print("=" * 40)

# 1. Overall statistics
print("\nTOTAL STUDENTS:", len(df))

# 2. Average attendance
print("\nAVERAGE ATTENDANCE:",
      round(df["attendance_pct"].mean(), 2), "%")

# 3. Average assessment marks
print("AVERAGE ASSESSMENT:",
      round(df["assessment_avg_pct"].mean(), 2), "%")

# 4. Assignment completion
print("AVERAGE ASSIGNMENT COMPLETION:",
      round(df["assignment_completion_pct"].mean(), 2), "%")

# 5. Average LMS activity
print("AVERAGE LMS ACTIVE DAYS:",
      round(df["lms_active_days_30d"].mean(), 2))

# 6. Academic performance trends
print("\nPERFORMANCE TRENDS:")

print(df[
    ["previous_term_avg_pct",
     "current_term_avg_pct",
     "score_change_pct_points"]
].describe())

# 7. Support risk distribution
print("\nRISK LEVEL DISTRIBUTION:")
print(df["risk_level"].value_counts())

# 8. Department-wise performance
print("\nDEPARTMENT-WISE PERFORMANCE:")

department_report = df.groupby("department")[
    ["attendance_pct", "assessment_avg_pct"]
].mean().round(2)

print(department_report)

# Save department report
department_report.to_csv(REPORT_PATH)

print("\nACADEMIC ANALYTICS COMPLETED!")
print("Report saved:", REPORT_PATH)

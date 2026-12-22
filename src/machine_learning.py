import matplotlib.pyplot as plt
import seaborn as sns

import pandas as pd
import os

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "validated_students.csv"
)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Input features
features = [
    "attendance_pct",
    "assessment_avg_pct",
    "assignment_completion_pct",
    "lms_active_days_30d",
    "previous_term_avg_pct",
    "current_term_avg_pct",
    "score_change_pct_points"
]

X = df[features]

# Target
y = df["risk_level"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create model
model = DecisionTreeClassifier(
    max_depth=4,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
print("MACHINE LEARNING RESULTS")

print("\nAccuracy:")
print(accuracy_score(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test,
    y_pred,
    labels=["Low", "Medium", "High"]
))

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    labels=["Low", "Medium", "High"],
    zero_division=0
))
# Confusion matrix visualization

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=["Low", "Medium", "High"]
)

plt.figure(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Low", "Medium", "High"],
    yticklabels=["Low", "Medium", "High"]
)

plt.xlabel("Predicted Risk Level")
plt.ylabel("Actual Risk Level")
plt.title("Student Risk Classification")

plt.tight_layout()
plt.savefig(
    os.path.join(BASE_DIR, "reports", "confusion_matrix.png")
)

plt.show()


import pandas as pd
import os

# Get the main project folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Locate student dataset
DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "synthetic_student_records_500.csv"
)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Display information
print("\nFIRST 5 STUDENTS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isnull().sum())

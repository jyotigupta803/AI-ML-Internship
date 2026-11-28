from pathlib import Path
import pandas as pd

# Project folder location
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Dataset paths
input_file = PROJECT_ROOT / "data" / "student_data.csv"
output_file = PROJECT_ROOT / "data" / "cleaned_student_data.csv"

# Load dataset
df = pd.read_csv(input_file)

print("Original Dataset:")
print(df.head())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Rename columns
df.rename(columns={
    "Math Score": "Math_Score",
    "Science Score": "Science_Score",
    "English Score": "English_Score"
}, inplace=True)

# Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nCleaned Dataset:")
print(df.head())

print("\nData cleaning completed successfully!")
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# File paths
data_file = PROJECT_ROOT / "data" / "cleaned_student_data.csv"
image_dir = PROJECT_ROOT / "images"

# Create images folder if it does not exist
image_dir.mkdir(exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(data_file)

# Set visualization style
sns.set_theme(style="whitegrid")

# 1. Student Score Histogram
plt.figure(figsize=(8, 5))
sns.histplot(df["Math_Score"], bins=5, kde=True)
plt.title("Distribution of Mathematics Scores")
plt.xlabel("Math Score")
plt.ylabel("Number of Students")
plt.savefig(image_dir / "math_histogram_script.png")
plt.close()

# 2. Math vs Science Scatter Plot
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Math_Score", y="Science_Score")
plt.title("Math vs Science Scores")
plt.savefig(image_dir / "math_science_script.png")
plt.close()

# 3. Correlation Heatmap
plt.figure(figsize=(8, 5))
correlation = df[["Math_Score", "Science_Score", "English_Score"]].corr()
sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Student Score Correlation")
plt.savefig(image_dir / "student_correlation_script.png")
plt.close()

print("All visualizations generated successfully!")
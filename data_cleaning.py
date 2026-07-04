import os
import pandas as pd
import matplotlib.pyplot as plt

# Create folders if they don't exist
os.makedirs("Reports", exist_ok=True)
os.makedirs("Images", exist_ok=True)

# Load dataset
df = pd.read_csv("Dataset/raw_data.csv")

print("Original Dataset Shape:", df.shape)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Purchase"] = df["Purchase"].fillna(df["Purchase"].mean())
df["City"] = df["City"].fillna("Unknown")

# Save cleaned dataset
df.to_csv("Dataset/cleaned_data.csv", index=False)

# Generate report
report = f"""
DATA CLEANING REPORT
====================

Original Rows: 202
Rows After Cleaning: {len(df)}

Missing Values After Cleaning:
{df.isnull().sum()}

Summary Statistics:
{df.describe()}
"""

with open("Reports/report.txt", "w") as file:
    file.write(report)

# Create chart
plt.figure(figsize=(8,5))
df["City"].value_counts().plot(kind="bar")

plt.title("Customers by City")
plt.xlabel("City")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("Images/city_distribution.png")
plt.show()

print("\nCleaning Completed Successfully!")
'''Assignment (24/02/2026)
Assignment Name : Dataset Detective
Description : Load a dataset, display top rows, find highest value column, count missing values, share 5 insights.
'''

from pathlib import Path

import pandas as pd


dataset_path = Path(__file__).with_name("Student Attitude and Behavior.csv")
df = pd.read_csv(dataset_path)

print("===== Top 5 Rows =====")
print(df.head())

print("\n===== Highest Values in Numeric Columns =====")
numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns
print(df[numeric_cols].max())

print("\n===== Missing Values Per Column =====")
print(df.isnull().sum())

print("\n===== 5 Quick Insights =====")
print(f"1. Average Height: {df['Height(CM)'].mean():.2f} cm")
print(f"2. Average Weight: {df['Weight(KG)'].mean():.2f} kg")
print(f"3. Highest Salary Expectation: {df['salary expectation'].max()}")
print(f"4. Most common Department: {df['Department'].mode()[0]}")
print(f"5. Certification Course Counts:\n{df['Certification Course'].value_counts()}")

'''Assignment (24/02/2026)
Assignment Name : Dataset Detective
Description : Load a dataset, display top rows, find highest value column, count missing values, share 5 insights.
'''

import pandas as pd
df = pd.read_csv("C:/Users/nithy/OneDrive/Documents/AI_with_CC/ASSIGNMENT7-DATASET DETECTIVE/Student Attitude and Behavior.csv")
print("===== Top 5 Rows =====")
print(df.head())
print("\n===== Highest Values in Numeric Columns =====")
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
print(df[numeric_cols].max())
print("\n===== Missing Values Per Column =====")
print(df.isnull().sum())
print("\n===== 5 Quick Insights =====")
print(f"1. Average Height: {df['Height(CM)'].mean():.2f} cm")
print(f"2. Average Weight: {df['Weight(KG)'].mean():.2f} kg")
print(f"3. Highest Salary Expectation: {df['salary expectation'].max()}")
print(f"4. Most common Department: {df['Department'].mode()[0]}")
print(f"5. Certification Course Counts:\n{df['Certification Course'].value_counts()}")
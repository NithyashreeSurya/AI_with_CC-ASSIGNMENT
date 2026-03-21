'''
Assignment (24/02/2026)
Assignment Name : Dataset Detective
Description : Load a dataset, display top rows, find highest value column, count missing values, share 5 insights.
Dataset Name: studentdataset.csv
'''

import pandas as pd

# Load dataset
data = pd.read_csv(r"C:\Users\nithy\OneDrive\Documents\AI_with_CC\ASSIGNMENT8-DATA DOCTOR\studentdataset.csv")

# Display top 5 rows
print("Top 5 rows of the dataset:")
print(data.head())

# Consider only numeric columns for highest value column
numeric_cols = data.select_dtypes(include='number')

# Find highest value column for each row (numeric only)
print("\nHighest value column for numeric data in each row:")
print(numeric_cols.idxmax(axis=1))

# Count missing values
print("\nMissing values in each column:")
print(data.isnull().sum())

'''
Insights from the dataset
 Columns with missing values need cleaning (e.g., Study Hours, Marks, Department).
 Marks column usually has the highest value for rows with data.
 Study Hours column has many missing values; consider imputing them.
 Department and Gender columns are mostly filled; can be used for analysis.
 Observing patterns and correlations can guide further analysis or predictions.
'''
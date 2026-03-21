# Import necessary libraries
import pandas as pd

# 1️⃣ Load the dataset
# Replace 'your_dataset.csv' with your actual file path
df = pd.read_csv("C:/Users/nithy/OneDrive/Documents/AI_with_CC/ASSIGNMENT7-DATASET DETECTIVE/Student Attitude and Behavior.csv")

# 2️⃣ Display top 5 rows
print("===== Top 5 Rows =====")
print(df.head())

# 3️⃣ Find highest value in numeric columns
print("\n===== Highest Values in Numeric Columns =====")
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
print(df[numeric_cols].max())

# 4️⃣ Count missing values per column
print("\n===== Missing Values Per Column =====")
print(df.isnull().sum())

# 5️⃣ Five Quick Insights
print("\n===== 5 Quick Insights =====")
# Insight 1: Average height
print(f"1. Average Height: {df['Height(CM)'].mean():.2f} cm")

# Insight 2: Average weight
print(f"2. Average Weight: {df['Weight(KG)'].mean():.2f} kg")

# Insight 3: Max salary expectation
print(f"3. Highest Salary Expectation: {df['salary expectation'].max()}")

# Insight 4: Most common department
print(f"4. Most common Department: {df['Department'].mode()[0]}")

# Insight 5: Certification course counts
print(f"5. Certification Course Counts:\n{df['Certification Course'].value_counts()}")
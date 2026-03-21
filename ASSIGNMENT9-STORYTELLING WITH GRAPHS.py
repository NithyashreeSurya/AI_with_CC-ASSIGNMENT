'''Assignment (28/02/2026)
Assignment Name: Storytelling with Graphs
Description : Create bar chart, pie chart, histogram and write a short data story explaining trends.
'''

import matplotlib.pyplot as plt
import seaborn as sns

# Sample data
categories = ['Apples', 'Bananas', 'Cherries', 'Dates']
sales = [150, 200, 100, 80]

ages = [22, 25, 30, 35, 40, 22, 25, 28, 30, 32, 35, 37, 40, 42, 45]

# Set a nicer style
sns.set_style("whitegrid")

# ----- BAR CHART -----
plt.figure(figsize=(8,5))
bars = plt.bar(categories, sales, color=['#ff9999','#66b3ff','#99ff99','#ffcc99'], edgecolor='black')
plt.title('Fruit Sales', fontsize=16, fontweight='bold')
plt.xlabel('Fruit', fontsize=12)
plt.ylabel('Units Sold', fontsize=12)
# Annotate each bar
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 5, yval, ha='center', fontsize=11)
plt.show()

# ----- PIE CHART -----
plt.figure(figsize=(7,7))
explode = (0.05, 0.05, 0.05, 0.05)  # make slices pop
plt.pie(sales, labels=categories, autopct='%1.1f%%', colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'],
        startangle=140, explode=explode, shadow=True, textprops={'fontsize':12})
plt.title('Fruit Sales Distribution', fontsize=16, fontweight='bold')
plt.show()

# ----- HISTOGRAM -----
plt.figure(figsize=(8,5))
sns.histplot(ages, bins=5, kde=True, color='#ff66cc', edgecolor='black')
plt.title('Age Distribution of Customers', fontsize=16, fontweight='bold')
plt.xlabel('Age', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.show()

'''
Data Story: Fruit Sales and Customer Ages

Bar Chart Insight:
Bananas are the top-selling fruit with 200 units, followed by apples (150). Cherries and dates lag behind, suggesting a clear customer preference for bananas and apples.

Pie Chart Insight:
The sales distribution reinforces the bar chart trend: bananas make up 37% of total sales, apples 28%, and the rest split between cherries and dates. This highlights that marketing or stock decisions should focus on the most popular fruits.

Histogram Insight:
Customer ages cluster mostly between 25–35, with a smaller group around 40–45. This shows the majority of buyers are young adults, which could influence promotions, product choices, or advertising strategies.

Overall Trend:
The business sees strong demand for bananas and apples among young adult customers. Focusing on these fruits and tailoring marketing toward 25–35-year-olds could boost sales further.

'''
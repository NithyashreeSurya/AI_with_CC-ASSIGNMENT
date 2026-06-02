'''
Assignment (18/03/2026)
Assignment Name : Customer Segmentation
Description : Perform K-Means clustering on a mall dataset and describe customer groups.
'''

import pandas as pd
import os
import warnings
from pathlib import Path

os.environ["LOKY_MAX_CPU_COUNT"] = "1"
warnings.filterwarnings(
    "ignore",
    message="Could not find the number of physical cores.*",
    category=UserWarning,
)

from sklearn.cluster import KMeans

csv_path = Path(__file__).with_name("Mall_Customers.csv")
data = pd.read_csv(csv_path)

print("Top 5 Rows:")
print(data.head())
X = data[['Annual Income (k$)', 'Spending Score (1-100)']]
kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
data['Cluster'] = kmeans.fit_predict(X)
print("\nClustered Data:")
print(data.head())
print("\nNumber of Customers in Each Cluster:")
print(data['Cluster'].value_counts())


'''
Customer Groups (Interpretation):

Cluster 0 → Low income, low spending (Careful customers)
Cluster 1 → Low income, high spending (Impulsive buyers)
Cluster 2 → High income, high spending (Target customers / Premium group)
Cluster 3 → High income, low spending (Conservative customers)
Cluster 4 → Average income and spending (Regular customers)

Conclusion:
K-Means clustering helps businesses understand different types of customers.
Companies can target high spending customers for marketing and improve services for other groups.
'''

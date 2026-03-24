'''
Assignment (18/03/2026)
Assignment Name : Customer Segmentation
Description : Perform K-Means clustering on a mall dataset and describe customer groups.
'''

import pandas as pd
from sklearn.cluster import KMeans
data = pd.read_csv(r"C:\Users\nithy\OneDrive\Documents\AI_with_CC\ASSIGNMENT16-CUSTOMER SEGMENTATION\Mall_Customers.csv")
print("Top 5 Rows:")
print(data.head())
X = data[['Annual Income (k$)', 'Spending Score (1-100)']]
kmeans = KMeans(n_clusters=5, random_state=42)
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
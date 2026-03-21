'''
Assignment (11/03/2026)
Assignment Name : Customer Segmentation
Description : Perform K-Means clustering on a mall dataset and describe customer groups.
'''

import pandas as pd
from sklearn.cluster import KMeans
data = {
    "CustomerID": [1,2,3,4,5,6,7,8,9,10],
    "Annual Income": [15,16,17,18,19,70,72,74,76,78],
    "Spending Score": [39,81,6,77,40,6,94,3,72,10]
}
dataset = pd.DataFrame(data)
print("Mall Customer Dataset:")
print(dataset)
X = dataset[["Annual Income","Spending Score"]]
kmeans = KMeans(n_clusters=3, n_init=10)
dataset["Cluster"] = kmeans.fit_predict(X)
print("\nClustered Customers:")
print(dataset)
print("\nCustomer Groups:")
print("Cluster 0 → High Income, Low Spending (Careful Customers)")
print("Cluster 1 → High Spending Customers (Target/Valuable Customers)")
print("Cluster 2 → Low Income Customers (Budget Customers)")
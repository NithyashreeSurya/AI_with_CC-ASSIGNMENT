import pandas as pd
from sklearn.cluster import KMeans
data = pd.read_csv("mall_customers.csv")
X = data[["Annual Income (k$)", "Spending Score (1-100)"]]
kmeans = KMeans(n_clusters=3)
data["Cluster"] = kmeans.fit_predict(X)
print(data.head())
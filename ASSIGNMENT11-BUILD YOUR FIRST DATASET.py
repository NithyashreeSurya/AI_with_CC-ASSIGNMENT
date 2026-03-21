'''Assignment (03/03/2026)
Assignment Name : Build Your First Dataset
Description : Create a dataset (e.g., study hours vs marks), identify features & labels, predict relationship.
'''

import pandas as pd
from sklearn.linear_model import LinearRegression
data = {
    "Study Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Marks": [40, 45, 50, 60, 65, 70, 75, 80, 85, 90]
}
dataset = pd.DataFrame(data)
print("Dataset")
print(dataset)
X = dataset[["Study Hours"]]   
y = dataset["Marks"]           
model = LinearRegression()
model.fit(X, y)
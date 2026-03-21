'''
Assignment (09/03/2026)
Assignment Name : House Price Predictor
Description : Train a Linear Regression model, predict prices, and test with new input.
'''


import pandas as pd
from sklearn.linear_model import LinearRegression
data = pd.DataFrame({
    "size": [1000, 1500, 2000, 2500, 3000],   # in square feet
    "price": [200000, 300000, 400000, 500000, 600000]
})
X = data[["size"]]
y = data["price"]
model = LinearRegression()
model.fit(X, y)
new_size = 1800
predicted_price = model.predict([[new_size]])
print("House size:", new_size)
print("Predicted price:", predicted_price[0])
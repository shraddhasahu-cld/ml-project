import pandas as pd
from sklearn.linear_model import LinearRegression

# Your real dataset
data = {
    "area": [2600, 3000, 3200, 3600, 4000],
    "price": [550000, 565000, 610000, 680000, 725000]
}

df = pd.DataFrame(data)

X = df[["area"]]
y = df["price"]

model = LinearRegression()
model.fit(X, y)

def predict_price(area):
    return model.predict([[area]])[0]


# Placement Model
from sklearn.linear_model import LogisticRegression

placement_data = {
    "cgpa": [6, 7, 8, 9, 5],
    "placed": [0, 1, 1, 1, 0]
}

df2 = pd.DataFrame(placement_data)

X2 = df2[["cgpa"]]
y2 = df2["placed"]

placement_model = LogisticRegression()
placement_model.fit(X2, y2)

def predict_placement(cgpa):
    result = placement_model.predict([[cgpa]])[0]
    return "Placed" if result == 1 else "Not Placed"
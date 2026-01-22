# Week 2 Milestone: House Price Predictor 🏠
# Objective: Forecast house prices using features like square footage and number of rooms.

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# 1. Create a synthetic dataset
data = {
    "SqFt": [1500, 2000, 1200, 2500, 3000, 1800, 2200, 1100],
    "Beds": [3, 4, 2, 4, 5, 3, 4, 2],
    "Age": [10, 5, 20, 2, 1, 15, 8, 25],
    "Price": [300000, 450000, 250000, 550000, 700000, 350000, 480000, 200000]
}
df = pd.DataFrame(data)

# 2. Features and Target
X = df.drop("Price", axis=1)
y = df["Price"]

# 3. Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

# 4. Train a Random Forest Regressor (since prices are numbers)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Evaluate
predictions = model.predict(X_test)
error = mean_absolute_error(y_test, predictions)

print(f"🏠 House Price Predictor Online!")
print(f"Average Error: ${error:,.2f}")

# 6. Test on a New House
new_house = pd.DataFrame({"SqFt": [2100], "Beds": [3], "Age": [7]})
predicted_price = model.predict(new_house)
print(f"Predicted Price for a 2,100 SqFt, 3-bed house (7 yrs old): ${predicted_price[0]:,.2f}")

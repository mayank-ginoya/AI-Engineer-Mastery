# Day 10 Task: The Study-Score Predictor
from sklearn.linear_model import LinearRegression
import numpy as np

# 1. Prepare Data
# X = Hours Studied (Input)
# y = Exam Score (Output)
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([50, 60, 70, 80, 90])

# 2. Create the model
model = LinearRegression()

# 3. Train the model
model.fit(X, y)

# 4. Predict the score for 6 hours
hours_to_predict = [[6]]
predicted_score = model.predict(hours_to_predict)

print(f"If you study for 6 hours, our AI predicts you will score: {predicted_score[0]:.2f}")

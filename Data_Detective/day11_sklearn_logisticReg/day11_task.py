# Day 11 Task: The Spam Filter
from sklearn.linear_model import LogisticRegression
import numpy as np

# 1. Prepare Data
# X = [Length of email, Number of links]
# y = 0 for Spam, 1 for Not Spam
X = np.array([[10, 5], [100, 1], [15, 6], [120, 0]])
y = np.array([0, 1, 0, 1])

# 2. Create and Train the model
model = LogisticRegression()
model.fit(X, y)

# 3. Predict for a new email: [20, 4]
new_email = [[20, 4]]
prediction = model.predict(new_email)

if prediction[0] == 0:
    print("AI Result: This email is SPAM! 🚫")
else:
    print("AI Result: This email is CLEAN! ✅")

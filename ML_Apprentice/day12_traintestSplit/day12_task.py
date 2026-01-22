# Day 12 Task: The Fair Test
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import seaborn as sns

# 1. Load Data
iris = sns.load_dataset("iris")
# print(iris.head())
X = iris.drop("species", axis=1)
y = iris["species"]

# 2. Split Data: 80% Train, 20% Test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Create and Train Model on Training set
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

# 4. Predict on Test set
y_pred = model.predict(X_test)

# 5. Calculate Accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f"Our AI scored an accuracy of: {accuracy * 100:.2f}% on the hidden test set!")

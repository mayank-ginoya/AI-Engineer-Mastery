# Day 14 Task: The Forest Sorter
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import seaborn as sns

# 1. Load Data
iris = sns.load_dataset("iris")
X = iris.drop("species", axis=1)
y = iris["species"]

# 2. Split Data (20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Create RandomForest with 50 trees
model = RandomForestClassifier(n_estimators=50, random_state=42)

# 4. Fit the model
model.fit(X_train, y_train)

# 5. Predict and Score
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"Random Forest Accuracy: {accuracy * 100:.2f}%")
print("Badge Unlocked: 🧠 ML Apprentice")

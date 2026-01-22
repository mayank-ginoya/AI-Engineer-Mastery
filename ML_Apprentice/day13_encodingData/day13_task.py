# Day 13 Task: The Robot Cleaner
import pandas as pd

# 1. Create Data
data = {
    "Size": [10, 20, None, 40],
    "Color": ["Red", "Blue", "Red", "Blue"]
}
df = pd.DataFrame(data)

# 2. Fill missing 'Size' with the Mean
mean_size = df["Size"].mean()
df["Size"] = df["Size"].fillna(mean_size)

# 3. Convert 'Color' to numbers using One-Hot Encoding
df_encoded = pd.get_dummies(df, columns=["Color"])

print("--- Cleaned and Encoded Data ---")
print(df_encoded)

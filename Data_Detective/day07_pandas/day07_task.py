# Day 7 Task: The Bot Directory
import pandas as pd

# 1. Create the data dictionary
bot_data = {
    "Bot": ["Alpha", "Beta", "Gamma"],
    "Power": [100, 200, 50],
    "Type": ["Worker", "Scout", "Worker"]
}

# 2. Create the DataFrame
df = pd.DataFrame(bot_data)

# 3. Print the first 2 rows
print("--- First 2 Rows ---")
print(df.head(2))

# 4. Filter for Power > 70
high_power_bots = df[df["Power"] > 70]
print("\n--- High Power Bots (>70) ---")
print(high_power_bots)

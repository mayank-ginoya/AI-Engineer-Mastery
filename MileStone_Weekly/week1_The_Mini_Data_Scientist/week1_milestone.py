# Week 1 Milestone: The Mini Data Scientist 📊
# Objective: Read a file of numbers and calculate statistics.

import os

def calculate_stats(file_path):
    """Reads numbers from a file and returns (sum, average, max, min)."""
    try:
        with open(file_path, "r") as f:
            # Read lines and convert to floats, ignoring empty lines
            numbers = [float(line.strip()) for line in f if line.strip()]
        
        if not numbers:
            return None
        
        total = sum(numbers)
        avg = total / len(numbers)
        maximum = max(numbers)
        minimum = min(numbers)
        
        return total, avg, maximum, minimum
    except Exception as e:
        print(f"Error reading data: {e}")
        return None

# --- Main Program ---
data_file = "sensor_data.txt"

# Create a sample data file if it doesn't exist
if not os.path.exists(data_file):
    with open(data_file, "w") as f:
        f.write("10.5\n22.3\n15.0\n45.2\n30.1\n")

print("🔍 Calculating statistics for sensor_data.txt...")
stats = calculate_stats(data_file)

if stats:
    total, avg, maximum, minimum = stats
    print(f"✅ Total: {total}")
    print(f"✅ Average: {avg:.2f}")
    print(f"✅ Max Value: {maximum}")
    print(f"✅ Min Value: {minimum}")
else:
    print("❌ Failed to process data.")

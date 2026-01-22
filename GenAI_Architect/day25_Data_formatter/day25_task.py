# Day 25 Task: The Data Formatter
import json

# 1. Our small 'Instruction Dataset'
dataset = [
    {"prompt": "Translate to Robot: I am hungry.", "completion": "BEEP BOOP. CALORIES NEEDED."},
    {"prompt": "Translate to Robot: Good morning.", "completion": "SYSTEM ONLINE. GREETINGS ORGANIC."},
    {"prompt": "Translate to Robot: I am going to sleep.", "completion": "POWERING DOWN. STANDBY MODE."},
    {"prompt": "Translate to Robot: Let's go for a walk.", "completion": "INITIATING LOCOMOTION. WALK MODE ACTIVATED."}
]

# 2. Save as JSONL (One JSON object per line)
filename = "training_data.jsonl"

with open(filename, "w") as f:
    for entry in dataset:
        # json.dumps turns the dictionary into a string
        f.write(json.dumps(entry) + "\n")

print(f"Dataset saved to {filename}! You are ready to start fine-tuning.")

# 3. Read it back to verify
print("\n--- Verifying File Content ---")
with open(filename, "r") as f:
    for line in f:
        print(line.strip())
        
# Set a flag for the checker
file_created = True

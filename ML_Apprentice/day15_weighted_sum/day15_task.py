# Day 15 Task: The Digital Neuron

# 1. Inputs (Features)
# Imagine: x1=High Budget, x2=Famous Actor, x3=Short Duration
x1 = 1.0
x2 = 1.0
x3 = 0.0

# 2. Weights (How important is each feature?)
w1 = 0.5
w2 = 1.0
w3 = -0.2

# 3. Calculate weighted sum
# sum = (input1 * weight1) + (input2 * weight2) + (input3 * weight3)
weighted_sum = (x1 * w1) + (x2 * w2) + (x3 * w3)

# 4. Check Activation
# If sum > 1.0, activate!
if weighted_sum > 1.0:
    print(f"Total Score: {weighted_sum}")
    print("Neuron Activated! 🚀 (The movie will be a hit)")
else:
    print(f"Total Score: {weighted_sum}")
    print("Neuron Sleeping... 💤 (Probably a flop)")

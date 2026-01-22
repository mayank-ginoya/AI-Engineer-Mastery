# Day 16 Task: The Tensor Lab
import torch

# 1. Create a 2D Tensor
data = torch.tensor([[1.0, 2.0], [3.0, 4.0]])

# 2. Add 10 to every element
data_plus_10 = data + 10

# 3. Multiply by 2
result = data_plus_10 * 2

# 4. Print results
print("Original Tensor:")
print(data)
print("\nFinal Result ( (data+10)*2 ):")
print(result)
print(f"\nTensor Shape: {result.shape}")

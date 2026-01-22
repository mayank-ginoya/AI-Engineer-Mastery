# Day 17 Task: The Image Scanner
import torch
import torch.nn as nn

# 1. Create a fake image tensor
# Shape: (1 image, 3 color channels, 28 pixels high, 28 pixels wide)
image = torch.randn(1, 3, 28, 28)

# 2. Print the first pixel (top left corner)
print(f"Original Image Shape: {image.shape}")
print(f"First pixel values (RGB): {image[0, :, 0, 0]}")

# 3. Create a MaxPooling layer (shrinks by 2x)
pool = nn.MaxPool2d(kernel_size=2, stride=2)

# 4. Pass the image through the pooling layer
shrunk_image = pool(image)

# 5. Print the new shape
print(f"Shrunk Image Shape: {shrunk_image.shape}")
# print(shrunk_image.numpy())
# Week 3 Milestone: Image Classifier 🖼️
# Objective: Use Transfer Learning to classify images.

import torch
import torchvision.models as models
import torchvision.transforms as transforms
from PIL import Image
import requests
from io import BytesIO

# 1. Load a pre-trained "Genius Brain" (ResNet18)
print("Loading pre-trained ResNet18 model...")
model = models.resnet18(pretrained=True)
model.eval() # Set to evaluation mode

# 2. Define the 'Glasses' (Pre-processing)
# All pre-trained models expect specific image sizes and normalization
preprocess = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

# 3. Load a sample image (A Golden Retriever)
img_url = "https://raw.githubusercontent.com/pytorch/hub/master/images/dog.jpg"
response = requests.get(img_url)
img = Image.open(BytesIO(response.content))

# 4. Prepare the image
input_tensor = preprocess(img)
input_batch = input_tensor.unsqueeze(0) # Add a batch dimension

# 5. Predict!
print("AI is looking at the image...")
with torch.no_grad():
    output = model(input_batch)

# 6. Get the result category
# The output is a list of 1000 categories. We pick the highest score.
_, predicted_idx = torch.max(output, 1)

print(f"\n✅ AI Prediction Index: {predicted_idx.item()}")
print("Congratulations! You've used a professional AI model to 'see' an object.")
print("In a real project, we would look up this index in the 'ImageNet Labels' file to see it says 'Golden Retriever'.")

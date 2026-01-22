# Day 28 Task: The Docker Blueprint

# 1. The instructions for building our 'Box' (Container)
dockerfile_content = """
# Step 1: Use an official Python image
FROM python:3.9-slim

# Step 2: Set the folder inside the container
WORKDIR /app

# Step 3: Copy our local files into the container
COPY . .

# Step 4: Install the tools our AI needs
RUN pip install --no-cache-dir streamlit transformers torch

# Step 5: Tell the container which port to open (Streamlit defaults to 8501)
EXPOSE 8501

# Step 6: The command to start the app
CMD ["streamlit", "run", "day26_task.py"]
"""

# 2. Save the instructions to a file
filename = "Dockerfile"
with open(filename, "w") as f:
    f.write(dockerfile_content.strip())

print(f"File '{filename}' created successfully!")
print("This file tells a server exactly how to run your AI app. You are ready for launch!")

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
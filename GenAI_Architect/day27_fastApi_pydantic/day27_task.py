from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

# 1. Create the App
app = FastAPI(title="AI Gateway", description="Day 27 Task: Robot Translator")

# 2. Define the data format
class UserMessage(BaseModel):
    message: str

# 3. Create the Endpoint
@app.post("/translate-robot")
async def robot_translator(item: UserMessage):
    translation = f"BEEP BOOP: {item.message.upper()} !!! SYSTEM_OVERRIDE !!!"
    return {
        "original": item.message,
        "translated": translation,
        "status": "Success",
        "robot_level": "MAXIMUM"
    }

@app.get("/health")
async def health_check():
    return {"status": "AI Gateway Online"}

# FIXED: Use import string with reload=True
if __name__ == "__main__":
    uvicorn.run("day27_task:app", reload=True)

from fastapi import FastAPI, UploadFile, File, Form, BackgroundTasks
from pydantic import BaseModel
import uvicorn
import os
import shutil
from converter_service import convert_audiobook

app = FastAPI()

class ConversionTask(BaseModel):
    title: str
    author: str
    bitrate: str = "64k"

@app.post("/convert")
async def start_conversion(
    background_tasks: BackgroundTasks,
    title: str = Form(...),
    author: str = Form(...),
    file: UploadFile = File(...)
):
    # Save uploaded file to temporary directory
    upload_dir = os.path.join("uploads", title)
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, file.filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Run conversion in background
    background_tasks.add_task(convert_audiobook, upload_dir, title, author)
    
    return {"message": "Conversion started", "status": "processing"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)

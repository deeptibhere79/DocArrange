from fastapi import FastAPI
from fastapi import UploadFile, File

app=FastAPI()

@app.get("/")
def home():
    return {"message": "DocArrange backend is running"}
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    return {"filename": file.filename}
from fastapi import FastAPI, UploadFile, File, HTTPException
from io import BytesIO
from PIL import Image
from fastapi.responses import StreamingResponse

app=FastAPI()
MAX_FILE_SIZE = 10 * 1024 * 1024

@app.get("/")
def home():
    return {"message": "DocArrange backend is running"}
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    return {"filename": file.filename}
@app.post("/convert")
async def convert_image(file: UploadFile = File(...)):
    image_data = await file.read(MAX_FILE_SIZE + 1)

    if len(image_data) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File too large. Maximum allowed size is 10 MB."
        )

    try:
        image = Image.open(BytesIO(image_data))

        if image.format not in ["JPEG", "PNG"]:
            raise HTTPException(
                status_code=400,
                detail="Only JPG and PNG images are supported"
            )

        image.verify()

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or unsupported image file"
        )

    image = Image.open(BytesIO(image_data))
    image = image.convert("RGB")

    pdf_buffer = BytesIO()

    image.save(pdf_buffer, format="PDF")
    pdf_buffer.seek(0)

    return StreamingResponse(
        pdf_buffer,
        media_type="application/pdf",
        headers={
            "Content-Disposition": 'attachment; filename="converted.pdf"'
        }
    )

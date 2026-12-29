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

@app.post("/convert-multiple")
async def convert_multiple(files: list[UploadFile] = File(...)):
    images = []

    for file in files:
        image_data = await file.read(MAX_FILE_SIZE + 1)

        if len(image_data) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail=f"{file.filename} exceeds the 10 MB limit"
            )

        try:
            image = Image.open(BytesIO(image_data))

            if image.format not in ["JPEG", "PNG"]:
                raise HTTPException(
                    status_code=400,
                    detail=f"{file.filename} is not a JPG or PNG image"
                )

            image.verify()

        except HTTPException:
            raise

        except Exception:
            raise HTTPException(
                status_code=400,
                detail=f"{file.filename} is invalid or corrupted"
            )

        image = Image.open(BytesIO(image_data))
        image = image.convert("RGB")

        images.append(image)

    if not images:
        raise HTTPException(
            status_code=400,
            detail="Please upload at least one image"
        )

    pdf_buffer = BytesIO()

    images[0].save(
        pdf_buffer,
        format="PDF",
        save_all=True,
        append_images=images[1:]
    )

    pdf_buffer.seek(0)

    return StreamingResponse(
        pdf_buffer,
        media_type="application/pdf",
        headers={
            "Content-Disposition": 'attachment; filename="converted.pdf"'
        }
    )

             


        


        

   

        

    
    

from fastapi import APIRouter, UploadFile, File
import shutil
import os

from pipeline.parser import extract_pages
from pipeline.filter import filter_pages
from app.services.extractor_service import extract_from_pages

router = APIRouter()

@router.post("/extract")
async def extract_financial_data(file: UploadFile = File(...)):

    file_path = f"data/{file.filename}"

    # save file in local using path above
    with open(file_path, "wb") as buffer: # wb: write binary (karena PDF)
        shutil.copyfileobj(file.file, buffer) # copy isi file | file.file: isi file request

    # pipeline
    pages = extract_pages(file_path) # result: list of dict(page, text)
    filtered_pages = filter_pages(pages) # ambil halaman match

    result = extract_from_pages(filtered_pages) # send to LLM

    return {
        "result": result
    }
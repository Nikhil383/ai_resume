# api/main.py

from fastapi import FastAPI, UploadFile, File, Form
import shutil
from utils.parser import parse_pdf
from orchestrator.graph import build_graph

app = FastAPI()

app = FastAPI()

@app.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    jd: str = Form(...)
):
    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
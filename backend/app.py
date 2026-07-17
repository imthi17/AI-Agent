from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from pathlib import Path
import shutil

from services.dataset_service import dataset_service
from services.ai_service import ai_service
from services.dashboard_service import dashboard_service

app = FastAPI(title="AI Powered Data Analyst Agent")

UPLOAD_FOLDER = Path(__file__).parent / "uploads"
UPLOAD_FOLDER.mkdir(exist_ok=True)


@app.get("/")
def home():
    return {"message": "AI Powered Data Analyst Agent Running"}


@app.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    file_path = UPLOAD_FOLDER / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    dataset_service.load_file(str(file_path))

    return dataset_service.profile()


@app.get("/dashboard")
def get_dashboard():

    df = dataset_service.get_dataframe()

    if df is None:
        return {"error": "Upload a dataset first"}

    return dashboard_service.generate_dashboard(df)


class ChatRequest(BaseModel):
    question: str


@app.post("/chat")
def chat(request: ChatRequest):

    df = dataset_service.get_dataframe()

    if df is None:
        return {"answer": "Please upload a dataset first."}

    answer = ai_service.ask_question(df, request.question)

    return {"answer": answer}
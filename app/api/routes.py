from fastapi import APIRouter
from fastapi import UploadFile, File
from app.services.rag import load_csv, ask_question
from app.models import LoadResponse, AskResponse, AskRequest
from fastapi import HTTPException

router = APIRouter()


@router.get("/")
def health_check():
    return {"message": "Welcome to rag-csv"}


# Add your endpoints here
@router.post("/load", response_model=LoadResponse)
async def load(file: UploadFile = File(...)):
    if not file.content_type == "text/csv":
        raise HTTPException(status_code=400, detail="File must be a CSV file")
    return load_csv(file)

@router.post("/ask", response_model=AskResponse)
async def ask(request: AskRequest):
    return ask_question(request.collection_id, request.question)
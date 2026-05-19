from pydantic import BaseModel
from typing import Optional, List


# Add your request and response models here
class AskRequest(BaseModel):
    collection_id: str
    question: str

class AskResponse(BaseModel):
    answer: str
    sources: List[str]

class LoadResponse(BaseModel):
    message: str
    collection_id: str

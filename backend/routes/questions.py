from fastapi import APIRouter
from backend.database import questions_collection

router = APIRouter(prefix="/questions")

@router.get("/")
def get_questions():
    return list(questions_collection.find({}, {"_id": 0}))
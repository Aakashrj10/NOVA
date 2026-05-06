
from fastapi import APIRouter
from backend.models import Submission
from backend.database import submissions_collection, questions_collection

router = APIRouter(prefix="/submit")

@router.post("/")
def submit_answer(sub: Submission):
    question = questions_collection.find_one(
        {"question_id": sub.question_id}
    )

    correct = question["correct_answer"] == sub.selected_answer

    data = sub.dict()
    data["correct"] = correct

    submissions_collection.insert_one(data)

    return {
        "correct": correct,
        "message": "Answer recorded"
    }
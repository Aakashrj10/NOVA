
from pydantic import BaseModel
from typing import List

class Question(BaseModel):
    question_id: str
    text: str
    options: List[str]
    correct_answer: str
    concepts: List[str]

class Submission(BaseModel):
    user_id: str
    question_id: str
    selected_answer: str
    time_taken: float
    confidence: int
    error_type: str  # conceptual / careless / time
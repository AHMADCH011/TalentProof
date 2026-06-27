from pydantic import BaseModel
from typing import List, Optional


class InterviewSession(BaseModel):
    session_id: str
    role: str
    questions: List[str]
    answers: List[str] = []
    score: float = 0.0
    current_question: int = 0
    completed: bool = False
    feedback: Optional[str] = None
    current_question: int = 0
    completed: bool = False
    score: float = 0.0
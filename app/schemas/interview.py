from pydantic import BaseModel
from typing import List

# START INTERVIEW REQUEST
class InterviewRequest(BaseModel):
    role: str
    experience: int
    difficulty: str


# ANSWER REQUEST
class AnswerRequest(BaseModel):
    session_id: str
    answer: str


# RESPONSE MODEL (optional but good practice)
class InterviewResponse(BaseModel):
    session_id: str
    questions: List[str]

from pydantic import BaseModel
from typing import List


class InterviewRequest(BaseModel):
    role: str
    experience: int
    difficulty: str


class AnswerRequest(BaseModel):
    session_id: str
    answer: str


# ✅ ADD THIS (FIX ERROR)
class AnswerEvaluationRequest(BaseModel):
    session_id: str
    answer: str
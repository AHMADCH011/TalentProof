from fastapi import APIRouter
from app.schemas.interview import InterviewRequest, AnswerRequest
from app.services.interviewservice import create_session, submit_answer
from fastapi import UploadFile, File, Form
from app.services.resume_service import extract_text_from_pdf
from app.services.interviewservice import (
    create_session,
    submit_answer,
    get_report
)
router = APIRouter()


@router.post("/start")
def start_interview(req: InterviewRequest):
    return create_session(
        req.role,
        req.experience,
        req.difficulty
    )


@router.post("/answer")
def answer_question(req: AnswerRequest):
    return submit_answer(
        req.session_id,
        req.answer
    )
@router.post("/resume-start")
async def resume_start(
    role: str = Form(...),
    file: UploadFile = File(...)
):

    resume_text = extract_text_from_pdf(file.file)

    questions = [
        f"Tell me about your experience with {role}",
        "Explain a project mentioned in your resume",
        "What was the biggest challenge in your project?"
    ]

    return {
        "resume_preview": resume_text[:500],
        "questions": questions
    }
@router.get("/report/{session_id}")
def report(session_id: str):
    return get_report(session_id)
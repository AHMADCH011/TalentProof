import uuid
from app.models.session import InterviewSession

sessions = {}


def create_session(role: str, questions: list):
    session_id = str(uuid.uuid4())

    session = InterviewSession(
        session_id=session_id,
        role=role,
        questions=questions
    )

    sessions[session_id] = session
    return session


def get_session(session_id: str):
    return sessions.get(session_id)


def update_score(session_id: str, score: int):
    session = sessions.get(session_id)

    if session:
        session.score += score
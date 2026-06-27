from fastapi import APIRouter, HTTPException
from app.services.session_service import get_session

router = APIRouter()

@router.get("/{session_id}")
def fetch_session(session_id: str):

    session = get_session(session_id)

    if not session:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    return session
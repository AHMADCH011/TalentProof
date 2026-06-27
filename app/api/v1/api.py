from fastapi import APIRouter
from app.api.v1.routes import auth, interview, chat, user
from app.api.v1.routes import session

router = APIRouter()
router.include_router(
    session.router,
    prefix="/session",
    tags=["Session"]
)
router.include_router(auth.router, prefix="/auth", tags=["Auth"])
router.include_router(user.router, prefix="/user", tags=["User"])
router.include_router(interview.router, prefix="/interview", tags=["Interview"])
router.include_router(chat.router, prefix="/chat", tags=["Chat"])
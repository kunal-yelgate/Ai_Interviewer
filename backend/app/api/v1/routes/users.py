from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session

from app.core.exceptions import not_found
from app.core.security import resolve_user_id
from app.db.models import User
from app.db.session import get_db
from app.modules.users.schemas import ProfileUpdate, UserResponse

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserResponse)
def me(authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    user = db.get(User, user_id)
    if user:
        return user
    name = "Guest Candidate"
    return UserResponse(id=user_id, name=name, email=None)


@router.patch("/me", response_model=UserResponse)
def update_profile(payload: ProfileUpdate, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    user = db.get(User, user_id)
    if user:
        user.name = payload.name
        db.commit()
        db.refresh(user)
        return user
    raise not_found("Guest profile")

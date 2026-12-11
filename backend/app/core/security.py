from datetime import datetime, timedelta, timezone
from typing import Any

from fastapi import Header, HTTPException, status
from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")
ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return pwd_context.verify(password, password_hash)


def create_access_token(subject: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(days=7)
    return jwt.encode({"sub": subject, "exp": expire}, settings.secret_key, algorithm=ALGORITHM)


def decode_token(token: str) -> str:
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[ALGORITHM])
        subject = payload.get("sub")
        if not subject:
            raise JWTError()
        return str(subject)
    except JWTError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired session") from exc


def resolve_user_id(
    authorization: str | None = None,
    x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"),
) -> str:
    if authorization and authorization.lower().startswith("bearer "):
        return decode_token(authorization.split(" ", 1)[1])
    if x_guest_id:
        if len(x_guest_id) > 128:
            raise HTTPException(status_code=400, detail="Invalid guest session ID")
        return f"guest:{x_guest_id}"
    return "guest:demo"

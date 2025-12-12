import secrets
from fastapi import Header, HTTPException, Depends
from sqlalchemy.orm import Session
from . import crud, database


def generate_api_key() -> str:
    return secrets.token_urlsafe(32)


def get_current_user(x_api_key: str | None = Header(None), db: Session = Depends(database.get_db)):
    if not x_api_key:
        raise HTTPException(status_code=401, detail="Missing X-API-Key header")
    user = crud.get_user_by_api_key(db, x_api_key)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return user

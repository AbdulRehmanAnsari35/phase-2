from typing import Generator
from sqlmodel import Session
from fastapi import Depends
from ..core.database import get_session
from ..core.security import get_current_user


def get_db_session() -> Generator[Session, None, None]:
    with get_session() as session:
        yield session


def get_current_user_id(user_id: str = Depends(get_current_user)) -> str:
    return user_id
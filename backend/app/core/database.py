from sqlmodel import create_engine, Session
from .config import settings
from typing import Generator

# Create the database engine
engine = create_engine(settings.NEON_DB_URL, echo=False)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
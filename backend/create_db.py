"""
Database initialization script
"""
from sqlmodel import SQLModel
from app.core.database import engine
from app.models.user import User
from app.models.todo import Todo

def create_db_and_tables():
    """
    Creates the database tables
    """
    SQLModel.metadata.create_all(engine)
    print("Database tables created successfully!")

if __name__ == "__main__":
    create_db_and_tables()
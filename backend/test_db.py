"""
Test script to check database connectivity
"""
from app.core.database import engine
from app.models.user import User
from sqlmodel import select

def test_db_connection():
    """
    Test the database connection
    """
    try:
        # Try to execute a simple query
        with engine.connect() as conn:
            result = conn.execute(select(User).limit(1))
            print("Database connection successful!")
            return True
    except Exception as e:
        print(f"Database connection failed: {e}")
        return False

if __name__ == "__main__":
    test_db_connection()
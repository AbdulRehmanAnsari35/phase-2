from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Dict
from datetime import timedelta
from pydantic import BaseModel

from ...models.user import User, UserBase
from ...schemas.todo import SuccessResponse
from ...api.deps import get_db_session, get_current_user_id
from ...core.security import create_access_token
from ...core.config import settings

router = APIRouter(tags=["authentication"])


class LoginRequest(BaseModel):
    email: str


@router.post("/register", response_model=SuccessResponse)
async def register_user(
    user_data: UserBase,
    db: Session = Depends(get_db_session)
):
    """
    Register a new user
    """
    try:
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == user_data.email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists"
            )

        # Create new user with a generated ID
        import uuid
        user = User(id=str(uuid.uuid4()), email=user_data.email)
        db.add(user)
        db.commit()
        db.refresh(user)

        return SuccessResponse(
            success=True,
            message="User registered successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred during registration: {str(e)}"
        )


@router.post("/login", response_model=Dict[str, str])
async def login_user(
    login_request: LoginRequest,
    db: Session = Depends(get_db_session)
):
    """
    Authenticate user and return access token
    """
    try:
        # Find user by email
        user = db.query(User).filter(User.email == login_request.email).first()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        # Create access token
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"userId": user.id},
            expires_delta=access_token_expires
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred during login: {str(e)}"
        )


@router.post("/logout", response_model=SuccessResponse)
async def logout_user():
    """
    Logout user (client-side token removal is sufficient)
    """
    return SuccessResponse(
        success=True,
        message="Logged out successfully"
    )


@router.get("/me", response_model=User)
async def get_current_user_profile(
    current_user_id: str = Depends(get_current_user_id),
    db: Session = Depends(get_db_session)
):
    """
    Get current user's profile information
    """
    try:
        # Fetch the user from the database using the current_user_id
        user = db.query(User).filter(User.id == current_user_id).first()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        return user
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred retrieving user profile: {str(e)}"
        )


@router.post("/refresh", response_model=Dict[str, str])
async def refresh_access_token(current_user_id: str = Depends(get_current_user_id)):
    """
    Refresh the access token
    """
    # This function doesn't need DB access, just creates a new token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"userId": current_user_id},
        expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
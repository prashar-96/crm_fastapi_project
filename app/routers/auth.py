from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.email import send_welcome_email

from app.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
from app.auth.hash import hash_password
from fastapi.security import OAuth2PasswordRequestForm

from app.auth.hash import verify_password
from app.auth.jwt_handler import create_access_token
from fastapi import BackgroundTasks

from app.auth.hash import (
    hash_password,
    verify_password
)

from app.schemas.password_reset import (
    ForgotPasswordRequest,
    ResetPasswordRequest
)

from app.auth.jwt_handler import (
    create_password_reset_token,
    verify_access_token
)

from app.utils.password_reset_email import (
    send_password_reset_email
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register", response_model=UserResponse)
async def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    hashed_password = hash_password(user.password)

    new_user = User(
        username=user.username,
        email=user.email,
        password=hashed_password
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    await send_welcome_email(
    new_user.email,
    new_user.username
)

    return new_user

@router.post("/login")
def login_user(
    request: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.username == request.username
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not verify_password(
        request.password,
        user.password
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    access_token = create_access_token(
        data={
            "sub": user.username
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }   

@router.post("/forgot-password")
async def forgot_password(
    request: ForgotPasswordRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == request.email
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    reset_token = create_password_reset_token(
        user.email
    )

    background_tasks.add_task(
        send_password_reset_email,
        user.email,
        reset_token
    )

    return {
        "message": "Password reset email sent"
    }   

@router.post("/reset-password")
def reset_password(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db)
):

    payload = verify_access_token(
        request.token
    )

    if not payload:

        raise HTTPException(
            status_code=400,
            detail="Invalid or expired token"
        )

    email = payload.get("sub")

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.password = hash_password(
        request.new_password
    )

    db.commit()

    return {
        "message": "Password reset successful"
    }      
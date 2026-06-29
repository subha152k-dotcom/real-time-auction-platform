from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.models.user import User, UserRole
from app.schemas.auth import (
    LoginRequest,
    LoginResponse,
    RegisterRequest,
    UserResponse,
)


class AuthService:

    @staticmethod
    def register(
        db: Session,
        request: RegisterRequest,
    ) -> UserResponse:

        existing_user = db.scalar(
            select(User).where(User.email == request.email)
        )

        if existing_user:
            raise ValueError("Email already registered")

        new_user = User(
            full_name=request.full_name,
            email=request.email,
            hashed_password=hash_password(request.password),
            role=UserRole.USER,
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return UserResponse.model_validate(new_user)

    @staticmethod
    def login(
    db: Session,
    request: OAuth2PasswordRequestForm,

    ) -> LoginResponse:

        user = db.scalar(
            select(User).where(User.email ==request.username)
        )

        if user is None:
            raise ValueError("Invalid email or password")

        if not verify_password(
            request.password,
            user.hashed_password,
        ):
            raise ValueError("Invalid email or password")

        token = create_access_token(
            subject=str(user.id),
            role=user.role.value,
        )

        return LoginResponse(
            access_token=token,
            user=UserResponse.model_validate(user),
        )
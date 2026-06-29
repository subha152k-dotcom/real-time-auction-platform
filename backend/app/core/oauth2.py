from uuid import UUID

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.database.database import get_db
from app.models.user import User

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/v1/auth/login",
)


class CurrentUser:

    def __init__(
        self,
        id: UUID,
        email: str,
        role: str,
    ):
        self.id = id
        self.email = email
        self.role = role


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid authentication credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:

        payload = decode_access_token(token)

        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_exception

        user = db.get(User, UUID(user_id))

        if user is None:
            raise credentials_exception

        return CurrentUser(
            id=user.id,
            email=user.email,
            role=user.role.value,
        )

    except (JWTError, ValueError):
        raise credentials_exception


def require_admin(
    current_user: CurrentUser = Depends(get_current_user),
):

    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )

    return current_user


def require_user(
    current_user: CurrentUser = Depends(get_current_user),
):
    return current_user
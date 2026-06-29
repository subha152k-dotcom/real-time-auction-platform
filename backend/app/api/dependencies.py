from typing import Annotated

from fastapi import Depends

from app.core.oauth2 import (
    CurrentUser,
    require_admin,
    require_user,
)

CurrentUserDependency = Annotated[
    CurrentUser,
    Depends(require_user),
]

AdminUserDependency = Annotated[
    CurrentUser,
    Depends(require_admin),
]
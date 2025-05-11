from typing import Annotated

import anydi
from ninja import Router

from .user_service import UserService, IUserService, UserRole

router = Router()


@router.get("/user/create")
def create_user(request, user_service: UserService = anydi.auto) -> dict[str, str]:
    user_service.create_user()
    return {"message": "ok"}


@router.get("/user/create_by_administrator")
def create_user_by_administrator(
    request, user_service: Annotated[IUserService, UserRole.ADMINISTRATOR] = anydi.auto
) -> dict[str, str]:
    user_service.create_user()
    return {"message": "ok"}


@router.get("/user/create_by_general_user")
def create_user_by_general_user(
    request, user_service: Annotated[IUserService, UserRole.GENERAL] = anydi.auto
) -> dict[str, str]:
    user_service.create_user()
    return {"message": "ok"}

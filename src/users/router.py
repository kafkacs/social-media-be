
from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.core.dependencies import get_db
from src.users.schemas import UserRead, CreateUser, UpdateUser
from src.users.service import (
    get_all_users,
    create_user,
    find_user_by_id,
    update_user,
    delete_user,
)

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=list[UserRead])
def read_users(db: Annotated[Session, Depends(get_db)]) -> list[UserRead]:
    return get_all_users(db)


@router.get("/{user_id}", response_model=UserRead)
def get_one_user(
    user_id: int,
    db: Annotated[Session, Depends(get_db)]
) -> UserRead:
    return find_user_by_id(db, user_id)


@router.post("/", response_model=UserRead)
def create_user_route(
    user: CreateUser,
    db: Annotated[Session, Depends(get_db)]
) -> UserRead:
    return create_user(db, user)


@router.patch("/{user_id}", response_model=UserRead)
def update_user_route(
    user_id: int,
    user: UpdateUser,
    db: Annotated[Session, Depends(get_db)]
) -> UserRead:
    return update_user(db, user_id, user)


@router.delete("/{user_id}", response_model=UserRead)
def delete_user_route(
    user_id: int,
    db: Annotated[Session, Depends(get_db)]
) -> UserRead:
    return delete_user(db, user_id)

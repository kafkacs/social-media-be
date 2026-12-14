
from fastapi import HTTPException
from sqlalchemy.orm import Session

from src.users.models import Users
from src.users.schemas import CreateUser, UpdateUser, UserRead


def find_user_by_id(db: Session, user_id: int) -> Users:
    user = db.query(Users).filter(Users.id == user_id).first()

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user


def get_all_users(db: Session) -> list[Users]:
    return db.query(Users).all()


def create_user(db: Session, user_data: CreateUser) -> Users:
    new_user = Users(**user_data.model_dump())

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def update_user(db: Session, user_id: int, user_data: UpdateUser) -> Users:
    existing_user = find_user_by_id(db, user_id)

    for key, value in user_data.model_dump(exclude_unset=True).items():
        setattr(existing_user, key, value)

    db.commit()
    db.refresh(existing_user)

    return existing_user


def delete_user(db: Session, user_id: int) -> UserRead:
    user = find_user_by_id(db, user_id)

    deleted_user = UserRead.model_validate(user)

    db.delete(user)
    db.commit()

    return deleted_user

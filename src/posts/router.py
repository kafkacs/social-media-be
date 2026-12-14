from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.core.dependencies import get_db
from src.posts.schemas import PostRead
from src.posts.service import get_all_posts

router = APIRouter(prefix="/posts", tags=["posts"])


@router.get("", response_model=list[PostRead])
def read_posts(db: Annotated[Session, Depends(get_db)]) -> list[PostRead]:
    return get_all_posts(db)
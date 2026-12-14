from sqlalchemy.orm import Session

from src.posts.models import Posts


def get_all_posts(db: Session) -> list[Posts]:
    return db.query(Posts).all()
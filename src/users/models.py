
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.database import Base


class Users(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    username: Mapped[str] = mapped_column(unique=True, index=True)
    name: Mapped[str] = mapped_column(index=True)
    bio: Mapped[str | None] = mapped_column(nullable=True, default=None)

    posts: Mapped[list["Posts"]] = relationship(back_populates="user")


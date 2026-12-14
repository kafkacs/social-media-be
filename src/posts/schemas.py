from pydantic import BaseModel, ConfigDict, Field

from src.comments.schemas import CommentRead


class PostRead(BaseModel):
    id: int
    title: str
    body: str
    user_id: int
    comments: list[CommentRead] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)

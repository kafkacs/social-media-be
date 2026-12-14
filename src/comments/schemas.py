from pydantic import BaseModel, ConfigDict


class CommentRead(BaseModel):
    id: int
    body: str
    post_id: int
    user_id: int

    model_config = ConfigDict(from_attributes=True)

from pydantic import BaseModel, ConfigDict


class UserRead(BaseModel):
    id: int
    name: str
    username: str
    bio: str | None

    model_config = ConfigDict(from_attributes=True)


class CreateUser(BaseModel):
    name: str
    username: str
    bio: str | None = None

class DeleteUser(BaseModel):
    id: int

class UpdateUser(BaseModel):
    id: int
    name: str | None = None
    username: str | None = None
    bio: str | None = None    
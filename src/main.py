from fastapi import FastAPI

from src import models
from src.core.database import engine
from src.posts.router import router as posts_router
from src.users.router import router as users_router


app = FastAPI()
models.Base.metadata.create_all(bind=engine)
app.include_router(posts_router)
app.include_router(users_router)

@app.get("/")
def get_home():
    return {"message": "Welcome to the Home Page!"}
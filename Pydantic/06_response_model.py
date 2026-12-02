
from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    published: bool


@app.get("/posts", response_model=list[PostResponse])
def get_posts():

    posts = [
        {
            "id": 1,
            "title": "Learning FastAPI",
            "content": "Understanding response models",
            "published": True,
            "admin_password": "secret123"
        },
        {
            "id": 2,
            "title": "Learning Python",
            "content": "Building backend applications",
            "published": False,
            "admin_password": "secret456"
        }
    ]

    return posts

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class PostCreate(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    content: str = Field(min_length=10)
    published: bool = True

class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    published: bool

posts = []

@app.post("/posts", response_model=PostResponse)
def create_post(post: PostCreate):

    new_post = {
        "id": len(posts) + 1,
        "title": post.title,
        "content": post.content,
        "published": post.published
    }

    posts.append(new_post)

    return new_post

@app.get("/posts", response_model=list[PostResponse])
def get_posts():
    return posts
from fastapi import FastAPI
from pydantic import BaseModel , Field

app = FastAPI()

class Post(BaseModel):
    name : str = Field(
        min_length=2,
        max_length=100,
        description="enter your name"
    )
    title : str = Field(
        min_length=10,
        max_length=100
    )

@app.post("/post")
def home(post : Post):
    print(post)
    return {
        "message": "Post received successfully",
        "name" : post.name,
        "post": post.title
    }


from fastapi import FastAPI 
from pydantic import BaseModel , Field

app = FastAPI()

class Post(BaseModel):
    name : str = Field (
        min_length=5,
        max_length=100
    )

    post_info : str = Field (
        min_length=5,
        max_length=200
    )

    published : bool = True

@app.post("/post")
def posts_page(post : Post):

    return {
        "message": " Post Uploded Successfully",
        "Name": post.name,
        "Post_Info": post.post_info,
        "Published" : post.published
    }
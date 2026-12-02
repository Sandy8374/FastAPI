from fastapi import FastAPI
from pydantic import BaseModel , Field

app = FastAPI()

posts = []
next_id = 1

class Post(BaseModel):
    name : str = Field(
        min_length=2,
        max_length=100
    )
    title: str = Field(
        min_length=2,
        max_length=100
    )

@app.post("/post")
def post_creation(data : Post):
    global next_id
    data_post = {
        "id" : next_id,
        "name" : data.name,
        "title" : data.title 
    }
    posts.append(data_post)
    next_id+=1
    return data_post

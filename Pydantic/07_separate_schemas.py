from fastapi import FastAPI
from pydantic import BaseModel , Field

app = FastAPI()

class PostCreate(BaseModel):
    name : str 
    title : str

class PostResponse(BaseModel):
    name : str
    title : str
    id : int

posts = []

@app.post("/post",response_model=PostResponse)
def post_create(data : PostCreate):
    post_data = {
        "id" : len(posts) + 1,
        "name" : data.name,
        "title" : data.title,
        "admin_email" : "admin@123.com",
        "admin_password" : "admin123"
    }
    posts.append(post_data)

    return post_data
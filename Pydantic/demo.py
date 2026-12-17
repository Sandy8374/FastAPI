from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

class  Postvalidate(BaseModel):
    name : str
    description : str 

class Postcreate(BaseModel):
    name : str 
    age : int 
    description : str 


    
posts = []
@app.post("/posts" , response_model=Postvalidate)
def post_create(post : Postcreate):
    post_new = {
        "id" : len(posts) + 1,
        "name" : post.name,
        "age" : post.age,
        "description" : post.description
    }

    posts.append(post_new)
    return post_new

@app.get("/get_posts" , response_model=list[Postvalidate])
def get_posts():
    return posts
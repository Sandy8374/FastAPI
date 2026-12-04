from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")

class PostCreate(BaseModel):
    title: str
    content: str

posts = [
    {
        "id": 1,
        "title": "First Post",
        "content": "Learning FastAPI"
    },
    {
        "id": 2,
        "title": "Second Post",
        "content": "Learning JavaScript"
    }
]



@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="posts.html",
        context={"posts": posts}
    )

@app.post("/posts")
def create_post(post: PostCreate):

    new_post = {
        "id": len(posts) + 1,
        "title": post.title,
        "content": post.content
    }

    posts.append(new_post)

    return new_post
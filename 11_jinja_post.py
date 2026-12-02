from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")

posts = [
    {"id": 1, "title": "Learn Python", "content": "Python basics"},
    {"id": 2, "title": "Learn FastAPI", "content": "FastAPI basics"},
    {"id": 3, "title": "Learn SQL", "content": "SQL basics"},
]


@app.get("/posts/{post_id}")
def get_post(
    request: Request,
    post_id: Annotated[int, Path(gt=0)]
):
    for post in posts:
        if post["id"] == post_id:
            return templates.TemplateResponse(
                request=request,
                name="post_detail.html",
                context={"post": post}
            )

    raise HTTPException(
        status_code=404,
        detail="Post not found"
    )
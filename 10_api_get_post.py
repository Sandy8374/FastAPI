from typing import Annotated

from fastapi import FastAPI, HTTPException, Path

app = FastAPI()

posts = [
    {"id": 1, "title": "Learn Python", "content": "Python basics"},
    {"id": 2, "title": "Learn FastAPI", "content": "FastAPI basics"},
    {"id": 3, "title": "Learn SQL", "content": "SQL basics"},
]

@app.get("/api/posts/{post_id}")
def get_post(post_id: Annotated[int, Path(gt=0)]):

    for post in posts:
        if post["id"] == post_id:
            return post

    raise HTTPException(
        status_code=404,
        detail="Post not found"
    )
from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def get_posts():
    return {"message": "Get all posts"}


@router.post("/")
def create_post():
    return {"message": "Create a post"}
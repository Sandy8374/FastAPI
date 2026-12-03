from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas

from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/users/", response_model=schemas.UserResponse)
def create_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    new_user = models.User(
        name=user.name,
        email=user.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@app.post("/posts/", response_model=schemas.PostResponse)
def create_post(
    post: schemas.PostCreate,
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(
        models.User.id == post.owner_id
    ).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    new_post = models.Post(
        title=post.title,
        content=post.content,
        published=post.published,
        owner_id=post.owner_id
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post

@app.get("/posts/{post_id}", response_model=schemas.PostResponse)
def get_post(
    post_id: int,
    db: Session = Depends(get_db)
):
    post = db.query(models.Post).filter(
        models.Post.id == post_id
    ).first()

    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    return post

@app.put("/posts/{post_id}", response_model=schemas.PostResponse)
def update_post(
    post_id: int,
    post_data: schemas.PostUpdate,
    db: Session = Depends(get_db)
):
    # 1. Retrieve existing post
    post = db.query(models.Post).filter(
        models.Post.id == post_id
    ).first()

    # 2. Check whether post exists
    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    # 3. Update all fields
    post.title = post_data.title
    post.content = post_data.content
    post.published = post_data.published

    # 4. Save changes
    db.commit()

    # 5. Refresh database values
    db.refresh(post)

    # 6. Return updated post
    return post

@app.patch("/posts/{post_id}", response_model=schemas.PostResponse)
def patch_post(
    post_id: int,
    post_data: schemas.PostPatch,
    db: Session = Depends(get_db)
):
    # 1. Retrieve existing post
    post = db.query(models.Post).filter(
        models.Post.id == post_id
    ).first()

    # 2. Check whether post exists
    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    # 3. Get only fields sent by the user
    update_data = post_data.model_dump(exclude_unset=True)

    # 4. Update only those fields
    for field, value in update_data.items():
        setattr(post, field, value)

    # 5. Save changes
    db.commit()

    # 6. Refresh database values
    db.refresh(post)

    # 7. Return updated post
    return post

@app.delete("/posts/{post_id}")
def delete_post(
    post_id: int,
    db: Session = Depends(get_db)
):
    # 1. Retrieve post
    post = db.query(models.Post).filter(
        models.Post.id == post_id
    ).first()

    # 2. Check whether post exists
    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    # 3. Delete post
    db.delete(post)

    # 4. Save deletion
    db.commit()

    # 5. Return response
    return {
        "message": "Post deleted successfully"
    }

@app.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    # 1. Retrieve user
    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    # 2. Check whether user exists
    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    # 3. Delete user
    db.delete(user)

    # 4. Save deletion
    db.commit()

    # 5. Return response
    return {
        "message": "User and associated posts deleted successfully"
    }
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.database import Base, engine, get_db
from app.models import User
from app.schemas import UserCreate, UserResponse
from app.password import hash_password

from app.schemas import UserLogin, TokenResponse
from app.password import verify_password
from app.token import create_access_token


app = FastAPI()


# Create database tables
Base.metadata.create_all(bind=engine)


@app.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):

    # 1. Check whether email already exists
    existing_user = db.scalar(
        select(User).where(User.email == user_data.email)
    )

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    # 2. Hash the password
    hashed_password = hash_password(user_data.password)

    # 3. Create SQLAlchemy User object
    new_user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hashed_password
    )

    # 4. Add user to database session
    db.add(new_user)

    # 5. Save changes
    try:
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    # 6. Return registered user
    return new_user

@app.post("/login", response_model=TokenResponse)
def login_user(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):

    # 1. Find user using email
    user = db.scalar(
        select(User).where(User.email == user_data.email)
    )

    # 2. Check whether user exists
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # 3. Verify password using Argon2
    if not verify_password(
        user_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # 4. Generate JWT
    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    # 5. Return token
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
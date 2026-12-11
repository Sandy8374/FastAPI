from pydantic import BaseModel, Field, ConfigDict


class UserCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    email: str = Field(min_length=5, max_length=255)

    password: str = Field(min_length=8)


class UserResponse(BaseModel):

    id: int
    name: str
    email: str

    model_config = ConfigDict(from_attributes=True)

class UserLogin(BaseModel):

    email: str = Field(min_length=5, max_length=255)

    password: str = Field(min_length=1)

class TokenResponse(BaseModel):

    access_token: str

    token_type: str = "bearer"
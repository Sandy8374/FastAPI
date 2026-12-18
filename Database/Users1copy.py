from sqlalchemy import create_engine , String , ForeignKey  
from sqlalchemy.orm import DeclarativeBase , Session , Mapped , mapped_column , relationship
from pydantic import BaseModel , Field , ConfigDict

class Base(DeclarativeBase):
    pass

class Users(Base):
    __tablename__ = "users_table"

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(100))
    posts : Mapped[list["Post"]] = relationship(back_populates="users")

class UserCreate(BaseModel):
    name : str = Field(
        min_length=5,
        max_length=100
    )

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id : int 
    name : str

class Post(Base):
    __tablename__ = "post_table"

    id : Mapped[int] = mapped_column(primary_key=True)
    title : Mapped[str] = mapped_column(String(100))
    user_id : Mapped[int] = mapped_column(ForeignKey("users_table.id"))
    users : Mapped["Users"] = relationship(back_populates="posts")

DATABASE_URL = "sqlite:///practice.db"
engine = create_engine(DATABASE_URL)

Base.metadata.create_all(engine)

request_data = UserCreate(name="Sandeep")

with Session(engine) as session:
    user_object = Users(name = request_data.name)

    session.add(user_object)
    session.commit()

    response = UserResponse.model_validate(user_object)
    print(response.model_dump())



    
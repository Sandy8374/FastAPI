from sqlalchemy import create_engine , String , ForeignKey
from sqlalchemy.orm import DeclarativeBase , Session , Mapped , mapped_column , relationship

class Base(DeclarativeBase):
    pass

class Users(Base):
    __tablename__ = "users_table"

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(100))
    posts : Mapped[list["Post"]] = relationship(back_populates="users")

class Post(Base):
    __tablename__ = "post_table"

    id : Mapped[int] = mapped_column(primary_key=True)
    title : Mapped[str] = mapped_column(String(100))
    user_id : Mapped[int] = mapped_column(ForeignKey("users_table.id"))
    users : Mapped["Users"] = relationship(back_populates="posts")

DATABASE_URL = "sqlite:///practice.db"
engine = create_engine(DATABASE_URL)

Base.metadata.create_all(engine)

with Session(engine) as session:
    user_object = Users(name="Sandeep")
    user_object.posts.append(Post(title="FIrst Post"))
    user_object.posts.append(Post(title="Second Post"))

    session.add(user_object)
    session.commit()

    for post in user_object.posts:
        print(post.title)
        print(post.id)
    print("First Post Author:", user_object.posts[0].users.name)
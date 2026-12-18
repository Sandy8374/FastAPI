from sqlalchemy import String , create_engine , ForeignKey
from sqlalchemy.orm import DeclarativeBase , Mapped , mapped_column , Session , relationship

class Base(DeclarativeBase):
    pass

class Users(Base):
    __tablename__ = "users_demo"
    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(100))
    age : Mapped[int]
    posts : Mapped[list["Post"]] = relationship(back_populates="user")

class Post(Base):
    __tablename__ = "post_demo"

    id : Mapped[int] = mapped_column(primary_key=True)
    title : Mapped[str] = mapped_column(String(200))
    user_id : Mapped[int] = mapped_column(ForeignKey("users_demo.id"))
    user : Mapped["Users"] = relationship(back_populates="posts")


DATABASE_URL = "sqlite:///demo.db"

engine = create_engine(DATABASE_URL)

Base.metadata.create_all(engine)

with Session(engine) as session:
    user = Users(name = "Sandeep" , age = 24)

    user.posts.append(Post(title = "Title first"))
    user.posts.append(Post(title = "Title Second"))

    for post in user.posts:
        print(post.title)
    print("First post's author:", user.posts[0].user.name)
    
from sqlalchemy import String , create_engine , select
from sqlalchemy.orm import DeclarativeBase , Mapped , mapped_column , Session

class Base(DeclarativeBase):
    pass

class Post(Base):

    __tablename__ = "posts"

    id:Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(100))
    post_data : Mapped[str] = mapped_column(String(10000))

DATABASE_URL   = "sqlite:///exercise5post.db"
engine = create_engine(DATABASE_URL)


with Session(engine) as session:
    post = session.get(Post,1)
    if post is not None:
        post.name = "sandy"
        session.commit()
        print("user name updated :", post.name)
    else:
        print("user name not found")


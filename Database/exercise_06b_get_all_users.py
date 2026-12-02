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
    statement = select(Post)
    posts = session.scalars(statement).all()
    for post in posts:
        print(post.id , post.name , post.post_data)


from sqlalchemy import String , create_engine 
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
    post_1 = session.get(Post,2)
    if post_1 != None:
        print("user is found")
        print("post_id:" ,post_1.id)
        print("name:",post_1.name)
        print("post:",post_1.post_data)
    else:
        print("user not found")



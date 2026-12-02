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
Base.metadata.create_all(engine)

with Session(engine) as session:
    post_1 = Post(id=2, name="Rohit" , post_data="This is my second post")
    session.add(post_1)
    session.commit()
    print("Row inserted successfully")
    print("user_id",post_1.id)



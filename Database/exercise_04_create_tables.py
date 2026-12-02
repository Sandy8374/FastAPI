from sqlalchemy import create_engine , String
from sqlalchemy.orm import DeclarativeBase , Mapped , mapped_column

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(100))
    post : Mapped[str]

DATABASE_URL = "sqlite:///exervise4.db"
engine = create_engine(DATABASE_URL)

Base.metadata.create_all(engine)

print("table creted successfully")
from pydantic import BaseModel

class User(BaseModel):
    username : str
    email : str
    age : int
    published : bool | None = None 

user = User(
    username="Sandy",
    email = "sandeep@gmail.com",
    age = 24
)

print(user.username)
print(user.email)
print(user.age)
from pydantic import BaseModel

class Userpost(BaseModel):
    username : str
    email : str
    age : int
    status : str = "Active"

user = Userpost(
    username = "sandy",
    email = "sandeep@gmail.com",
    age = 24
)

print(user.age)
print(user.email)
print(user.username)
print(user.status)
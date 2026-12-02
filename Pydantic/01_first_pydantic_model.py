from pydantic import BaseModel

class Post(BaseModel):
    name : str
    post : str

post = Post(
    name = "Sandeep",
    post = "I am posting a post in Twitter"
)
print(post.name)
print(post)
print(post.post)
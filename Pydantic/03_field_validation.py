from pydantic import BaseModel , Field

class Post(BaseModel):
    name : str = Field(
        min_length=10,
        max_length=100,
        description="Name of the User"
    )
    post : str = Field(
        min_length=11,
        max_length=100
    )
    rating : int = Field(
        gt=1,
        le=5
    )

post = Post(
    name = "sandeep thimancherla",
    post = "This is post regarding twitter",
    rating = 2
)

print(post)
from fastapi import FastAPI , Request , HTTPException , Path
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import Annotated

app = FastAPI()

@app.get("/")
def home():
    return {
        "name" : "sandeep"
    }

@app.get("/about" , name="about")
def about(request: Request):
    return templates.TemplateResponse(
            request,
            "about.html",
            {}
    )

user_list = [
    {"id":1 , "name":"sandeep"},
    {"id":2 , "name":"Sandy"},
    {"id":3 , "name":"Rohit"}
]

@app.get("/users")
def users():
    return user_list

@app.get("/check")
def check_request(request : Request):
    return {
        "body":request.body,
        "method" : request.method,
        "Url" : request.url
    }

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


templates = Jinja2Templates(directory="templates")

@app.get("/layout")
def layout_page(request : Request):
    username = "sandeep"
    return templates.TemplateResponse(
        request,
        "home.html",
        {"user_list" : user_list}
    )

@app.get("/posts/{post_id}")
def posts_page(request : Request , post_id: int):
    return {
        "url" : request.url,
        "post_id":post_id,
        "type_post_id":str(type(post_id))
    }

@app.get("/users/{user_no}")
def post_no_page(request:Request , user_no : Annotated[int , Path(gt=0)]):
    for user in user_list:
        if user["id"] == user_no:
            return templates.TemplateResponse(
                    request=request,
                    name="home.html",
                    context={"user":user}
            )
    
    raise HTTPException(
        status_code=404,
        detail="User not found"
    )
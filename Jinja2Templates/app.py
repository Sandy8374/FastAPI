from fastapi import FastAPI , Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

users = [
   { "name": "sandeep" , "id": 1 },
   {"name": "sandy" , "id":2}
]

# register get endpoint at root url
@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/about")
def about():
    return {"name": "I am about"}

@app.get("/users")
def users_info():
    return users

@app.get("/request_demo")
def request_func(request: Request):
    return {
        "url" : request.url,
        "method" : request.method,
        "headers" : request.headers
    }

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name='static'
)

templates = Jinja2Templates(directory="templates")

@app.get("/hello" , name="hello")
def load_html(request : Request):
    
    return templates.TemplateResponse(
        request,
        "home.html",
        {
            "users" : users
        }
    )

@app.get("/layout" , name="layout_page")
def layout_page(request: Request):
    return templates.TemplateResponse(
        request,
        "layout.html",
        {}
    )

@app.get("/posts/{post_id}")
def posts(post_id : int):
    return {
        "post_id":post_id,
        "type" : str(type(post_id))
    }
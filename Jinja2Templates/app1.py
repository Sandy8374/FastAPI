from fastapi import FastAPI , Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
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
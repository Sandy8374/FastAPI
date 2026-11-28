from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request : Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {}
    )

@app.get("/about", name="about")
def about(request: Request):
    return templates.TemplateResponse(
        request,
        "about.html",
        {}
    )
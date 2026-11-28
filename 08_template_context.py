from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates

app = FastAPI()

template = Jinja2Templates(directory="templates")

@app.get('/')
def home(request : Request):
    username = "Sandeep"
    return template.TemplateResponse(
        request,
        "hello.html",
        {"username" : username}
    )
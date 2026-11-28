from fastapi import FastAPI , Request
from fastapi.templating import Jinja2Templates

app = FastAPI()


templates = Jinja2Templates(directory="templates")

posts = [
    {'id':1,
     'name':"Sandeep"},
     {
         "id":2,
         'name':"sandy"
     }

]

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {
            'posts':posts
    })

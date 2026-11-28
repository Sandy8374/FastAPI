from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"Message" : "Hello World"}

@app.get("/about")
def about():
    return {"name":"I am Sandeep"}


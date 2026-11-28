from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def home():
    return "Hello World"

@app.get("/get")
def about():
    return "I am Sandeep"
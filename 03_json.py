from fastapi import FastAPI

app = FastAPI()

posts = [
    {'id':1, "name":"Sandeep"},
    {'id':2 , "name": "Sandy"}
]

@app.get("/")
def home():
    return posts
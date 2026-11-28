from fastapi import FastAPI
app = FastAPI()
@app.get("/post/{post_id}")
def home(post_id):
    return {
        'post_id':post_id
    }

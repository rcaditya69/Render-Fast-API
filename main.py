from fastapi import FastAPI

app = FastAPI()

@app.get("/home")
def greetings():
    return {
        "message":"Deploying fast API app"
    }
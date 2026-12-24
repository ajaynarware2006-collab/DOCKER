from fastapi import FastAPI

app = FastAPI(title="TaskFlow API")


@app.get("/")
def home():
    return {"message": "Welcome to TaskFlow API"}
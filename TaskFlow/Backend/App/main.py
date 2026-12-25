from fastapi import FastAPI
from app.database import test_connection

app = FastAPI(title="TaskFlow API")


@app.get("/")
def home():
    return {"message": "Welcome to TaskFlow API"}


@app.get("/db-test")
def database_test():
    result = test_connection()

    return {
        "database_status": "Connected",
        "test_result": result
    }
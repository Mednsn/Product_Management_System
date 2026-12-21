
from fastapi import FastAPI

app = FastAPI(
    title="Product Management System API",
    description="API for managing products and categories",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Product Management System API"
    }

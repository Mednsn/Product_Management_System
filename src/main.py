
from fastapi import FastAPI
from src.core.exceptions import register_exception_handlers


app = FastAPI(
    title="Product Management System API",
    description="API for managing products and categories",
    version="1.0.0"
)

register_exception_handlers(app)

@app.get("/")
def home():
    return {
        "message": "Welcome to Product Management System API"
    }


from fastapi import FastAPI
from src.core.exceptions import register_exception_hundler

from src.categories.router import router as category_router
from src.products.router import router as product_router



app = FastAPI(
    title="Product Management System API",
    description="API for managing products and categories",
    version="1.0.0"
)

register_exception_hundler(app)

app.include_router(category_router)
app.include_router(product_router)


@app.get("/")
def home():
    return {"message": "Welcome to Product Management System API"}

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from src.auth.exceptions import InvalidCredentialsException

from src.categories.exceptions import ( CategoryNotFoundException, CategoryAlreadyExistsException, CategoryHasProductsException )

from src.products.exceptions import ProductNotFoundException


def register_exception_hundler(app: FastAPI):

    @app.exception_handler(InvalidCredentialsException)
    async def invalid_credentials_handler(
        request: Request,
        exc: InvalidCredentialsException
    ):
        return JSONResponse(
            status_code=401,
            content={"detail": "Invalid username or password"}
        )

    @app.exception_handler(CategoryNotFoundException)
    async def category_not_found_handler(
        request: Request,
        exc: CategoryNotFoundException
    ):
        return JSONResponse(
            status_code=404,
            content={"detail": "Category not found"}
        )

    @app.exception_handler(CategoryAlreadyExistsException)
    async def category_exists_handler(
        request: Request,
        exc: CategoryAlreadyExistsException
    ):
        return JSONResponse(
            status_code=409,
            content={"detail": "Category name already exists"}
        )

    @app.exception_handler(CategoryHasProductsException)
    async def category_has_products_handler(
        request: Request,
        exc: CategoryHasProductsException
    ):
        return JSONResponse(
            status_code=409,
            content={"detail": "Cannot delete category containing products"}
        )

    @app.exception_handler(ProductNotFoundException)
    async def product_not_found_handler(
        request: Request,
        exc: ProductNotFoundException
    ):
        return JSONResponse(
            status_code=404,
            content={"detail": "Product not found"}
        )

from fastapi import APIRouter, Depends, status

from src.products.schemas import ( ProductCreate, ProductUpdate, ProductResponse )
from src.products.service import ProductService
from src.products.dependencies import get_product_service
from src.products.mapper import map_product_to_response
from src.auth.dependencies import get_current_admin


router = APIRouter(
    prefix="/products",
    tags=["Products"],
    dependencies=[Depends(get_current_admin)]
)

@router.post(
    "/",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def create_product(
    data: ProductCreate,
    service: ProductService = Depends(get_product_service)
):
    product = service.create_product(data)
    return map_product_to_response(product)


@router.get(
    "/",
    response_model=list[ProductResponse]
)
def get_all_products(
    service: ProductService = Depends(get_product_service)
):
    products = service.get_all_products()
    return [map_product_to_response(product) for product in products]


@router.get(
    "/{product_id}",
    response_model=ProductResponse
)
def get_product(
    product_id: int,
    service: ProductService = Depends(get_product_service)
):
    product = service.get_product(product_id)
    return map_product_to_response(product)


@router.get(
    "/category/{category_id}",
    response_model=list[ProductResponse]
)
def get_products_by_category(
    category_id: int,
    service: ProductService = Depends(get_product_service)
):
    products = service.get_products_by_category(category_id)
    return [map_product_to_response(product) for product in products]


@router.put(
    "/{product_id}",
    response_model=ProductResponse
)
def update_product(
    product_id: int,
    data: ProductUpdate,
    service: ProductService = Depends(get_product_service)
):
    product = service.update_product(product_id, data)
    return map_product_to_response(product)


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_product(
    product_id: int,
    service: ProductService = Depends(get_product_service)
):
    service.delete_product(product_id)
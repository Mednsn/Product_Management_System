from fastapi import APIRouter, Depends, status

from src.categories.schemas import ( CategoryCreate, CategoryUpdate, CategoryResponse )
from src.categories.service import CategoryService
from src.categories.dependencies import get_category_service
from src.categories.mapper import map_category_to_response
from src.auth.dependencies import get_current_admin


router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
    dependencies=[Depends(get_current_admin)]
)

@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_category(
    data: CategoryCreate,
    service: CategoryService = Depends(get_category_service)
):
    category = service.create_category(data)
    return map_category_to_response(category)


@router.get(
    "/",
    response_model=list[CategoryResponse]
)
def get_all_categories(
    service: CategoryService = Depends(get_category_service)
):
    categories = service.get_all_categories()
    return [map_category_to_response(category) for category in categories]


@router.get(
    "/{category_id}",
    response_model=CategoryResponse
)
def get_category(
    category_id: int,
    service: CategoryService = Depends(get_category_service)
):
    category = service.get_category(category_id)
    return map_category_to_response(category)


@router.put(
    "/{category_id}",
    response_model=CategoryResponse
)
def update_category(
    category_id: int,
    data: CategoryUpdate,
    service: CategoryService = Depends(get_category_service)
):
    category = service.update_category(category_id, data)
    return map_category_to_response(category)


@router.delete(
    "/{category_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_category(
    category_id: int,
    service: CategoryService = Depends(get_category_service)
):
    service.delete_category(category_id)
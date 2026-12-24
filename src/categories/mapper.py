from src.categories.models import Category
from src.categories.schemas import CategoryResponse


def map_category_to_response(
    category: Category
) -> CategoryResponse:

    return CategoryResponse(
        id=category.id,
        name=category.name
    )
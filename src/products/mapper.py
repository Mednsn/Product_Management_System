from src.products.models import Product
from src.products.schemas import ProductResponse


def map_product_to_response(
    product: Product
) -> ProductResponse:

    return ProductResponse(
        id=product.id,
        name=product.name,
        price=product.price,
        category_id=product.category_id
    )

from fastapi import Depends
from sqlalchemy.orm import Session

from src.core.database import get_db
from src.products.service import ProductService
from src.products.service_impl import ProductServiceImpl


def get_product_service(
    db: Session = Depends(get_db)
) -> ProductService:

    return ProductServiceImpl(db)


from fastapi import Depends
from sqlalchemy.orm import Session

from src.core.database import get_db
from src.categories.service import CategoryService
from src.categories.service_impl import CategoryServiceImpl


def get_category_service(
    db: Session = Depends(get_db)
) -> CategoryService:

    return CategoryServiceImpl(db)

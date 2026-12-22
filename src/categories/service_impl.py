
from sqlalchemy.orm import Session

from src.categories.models import Category
from src.categories.schemas import CategoryCreate, CategoryUpdate
from src.categories.repository import CategoryRepository
from src.categories.service import CategoryService
from src.categories.exceptions import ( CategoryNotFoundException, CategoryAlreadyExistsException, CategoryHasProductsException )

class CategoryServiceImpl(CategoryService):

    def __init__(self, db: Session):
        self.repository = CategoryRepository(db)

    def create_category(self, data: CategoryCreate):
        existing_category = self.repository.get_by_name(data.name)

        if existing_category:
            raise CategoryAlreadyExistsException()

        category = Category(name=data.name)

        return self.repository.create(category)

    def get_category(self, category_id: int):
        category = self.repository.get_by_id(category_id)

        if not category:
            raise CategoryNotFoundException()

        return category

    def get_all_categories(self):
        return self.repository.get_all()

    def update_category(self, category_id: int, data: CategoryUpdate):
        category = self.get_category(category_id)

        existing_category = self.repository.get_by_name(data.name)

        if existing_category and existing_category.id != category_id:
            raise CategoryAlreadyExistsException()

        category.name = data.name

        return self.repository.update(category)

    def delete_category(self, category_id: int):
        category = self.get_category(category_id)

        if category.products:
            raise CategoryHasProductsException()

        self.repository.delete(category)

        return {"message": "Category deleted successfully"}

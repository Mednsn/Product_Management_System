
from abc import ABC, abstractmethod

from src.categories.schemas import CategoryCreate, CategoryUpdate


class CategoryService(ABC):

    @abstractmethod
    def create_category(self, data: CategoryCreate):
        pass

    @abstractmethod
    def get_category(self, category_id: int):
        pass

    @abstractmethod
    def get_all_categories(self):
        pass

    @abstractmethod
    def update_category(self, category_id: int, data: CategoryUpdate):
        pass

    @abstractmethod
    def delete_category(self, category_id: int):
        pass

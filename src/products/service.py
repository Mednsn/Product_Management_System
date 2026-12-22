
from abc import ABC, abstractmethod

from src.products.schemas import ProductCreate, ProductUpdate


class ProductService(ABC):

    @abstractmethod
    def create_product(self, data: ProductCreate):
        pass

    @abstractmethod
    def get_product(self, product_id: int):
        pass

    @abstractmethod
    def get_all_products(self):
        pass

    @abstractmethod
    def get_products_by_category(self, category_id: int):
        pass

    @abstractmethod
    def update_product(self, product_id: int, data: ProductUpdate):
        pass

    @abstractmethod
    def delete_product(self, product_id: int):
        pass

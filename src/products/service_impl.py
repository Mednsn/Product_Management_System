
from sqlalchemy.orm import Session

from src.products.models import Product
from src.products.schemas import ProductCreate, ProductUpdate
from src.products.repository import ProductRepository
from src.products.service import ProductService
from src.categories.repository import CategoryRepository
from src.products.exceptions import ProductNotFoundException
from src.categories.exceptions import CategoryNotFoundException



class ProductServiceImpl(ProductService):

    def __init__(self, db: Session):
        self.product_repository = ProductRepository(db)
        self.category_repository = CategoryRepository(db)

    def create_product(self, data: ProductCreate):
        category = self.category_repository.get_by_id(data.category_id)

        if not category:
            raise CategoryNotFoundException()

        product = Product(
            name=data.name,
            price=data.price,
            category_id=data.category_id
        )

        return self.product_repository.create(product)

    def get_product(self, product_id: int):
        product = self.product_repository.get_by_id(product_id)

        if not product:
            raise ProductNotFoundException()

        return product

    def get_all_products(self):
        return self.product_repository.get_all()

    def get_products_by_category(self, category_id: int):
        category = self.category_repository.get_by_id(category_id)

        if not category:
            raise CategoryNotFoundException()

        return self.product_repository.get_by_category(category_id)

    def update_product(self, product_id: int, data: ProductUpdate):
        product = self.get_product(product_id)

        category = self.category_repository.get_by_id(data.category_id)

        if not category:
            raise CategoryNotFoundException()

        product.name = data.name
        product.price = data.price
        product.category_id = data.category_id

        return self.product_repository.update(product)

    def delete_product(self, product_id: int):
        product = self.get_product(product_id)

        self.product_repository.delete(product)

        return {"message": "Product deleted successfully"}

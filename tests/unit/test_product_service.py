from unittest.mock import Mock

import pytest

from src.products.service_impl import ProductServiceImpl
from src.products.schemas import ProductCreate
from src.products.exceptions import ProductNotFoundException
from src.categories.exceptions import CategoryNotFoundException

from src.products.models import Product
from src.categories.models import Category


def test_create_product_success():
    mock_db = Mock()

    service = ProductServiceImpl(mock_db)

    mock_product_repository = Mock()
    mock_category_repository = Mock()

    service.product_repository = mock_product_repository
    service.category_repository = mock_category_repository

    mock_category = Mock()
    mock_category.id = 1

    mock_category_repository.get_by_id.return_value = mock_category

    created_product = Mock()
    created_product.id = 1
    created_product.name = "Laptop"
    created_product.price = 1200
    created_product.category_id = 1

    mock_product_repository.create.return_value = created_product

    data = ProductCreate(
        name="Laptop",
        price=1200,
        category_id=1
    )

    result = service.create_product(data)

    assert result.id == 1
    assert result.name == "Laptop"
    assert result.category_id == 1

    mock_category_repository.get_by_id.assert_called_once_with(1)
    mock_product_repository.create.assert_called_once()


def test_create_product_category_not_found():
    mock_db = Mock()

    service = ProductServiceImpl(mock_db)

    mock_product_repository = Mock()
    mock_category_repository = Mock()

    service.product_repository = mock_product_repository
    service.category_repository = mock_category_repository

    mock_category_repository.get_by_id.return_value = None

    data = ProductCreate(
        name="Laptop",
        price=1200,
        category_id=99
    )

    with pytest.raises(CategoryNotFoundException):
        service.create_product(data)

    mock_product_repository.create.assert_not_called()

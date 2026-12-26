
from unittest.mock import Mock

import pytest
from src.categories.exceptions import ( CategoryNotFoundException, CategoryAlreadyExistsException, CategoryHasProductsException )
from src.categories.service_impl import CategoryServiceImpl
from src.categories.schemas import CategoryCreate
from src.categories.models import Category
from src.products.models import Product

def test_create_category_success():

    # Arrange
    mock_db = Mock()
    service = CategoryServiceImpl(mock_db)

    mock_repository = Mock()
    service.repository = mock_repository

    mock_repository.get_by_name.return_value = None

    created_category = Mock()
    created_category.id = 1
    created_category.name = "Electronics"

    mock_repository.create.return_value = created_category

    data = CategoryCreate(name="Electronics")

    # Act
    result = service.create_category(data)

    # Assert
    assert result.id == 1
    assert result.name == "Electronics"

    mock_repository.get_by_name.assert_called_once_with("Electronics")
    mock_repository.create.assert_called_once()


def test_create_category_already_exists():

    # Arrange
    mock_db = Mock()
    service = CategoryServiceImpl(mock_db)

    mock_repository = Mock()
    service.repository = mock_repository

    existing_category = Mock()
    mock_repository.get_by_name.return_value = existing_category

    data = CategoryCreate(name="Electronics")

    # Act & Assert
    with pytest.raises(CategoryAlreadyExistsException):
        service.create_category(data)

    mock_repository.create.assert_not_called()

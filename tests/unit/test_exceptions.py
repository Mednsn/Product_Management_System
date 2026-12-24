import pytest

from src.categories.exceptions import CategoryNotFoundException


def test_category_not_found_exception():

    with pytest.raises(CategoryNotFoundException):
        raise CategoryNotFoundException()
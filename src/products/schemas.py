
from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    price: float = Field(gt=0)
    category_id: int


class ProductUpdate(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    price: float = Field(gt=0)
    category_id: int


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    category_id: int

    model_config = ConfigDict(from_attributes=True)

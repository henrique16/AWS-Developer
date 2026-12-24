from product.Product_Category import Product_Category
from product.Product_DS import Product_DS
from pydantic import BaseModel, Field, field_validator
from decimal import Decimal
from product.Product_Data_Validation import Save_Product_Data_Validation

class _Save_Product_Model(BaseModel):
  id: str | None = Field(default=None, description="Product id")
  description: str = Field(min_length=1, max_length=1000, description="Product description")
  price: Decimal = Field(gt=0, max_digits=10, decimal_places=2, description="Product price")
  category: str = Field(min_length=1, max_length=20, description="Product category")

  @field_validator('id')
  @classmethod
  def id_must_be_none(cls, value):
    if value:
      raise ValueError("Product id is not allowed to be set on save")
    return value

  @field_validator('category')
  @classmethod
  def category_must_be_Product_Category(cls, value):
    if value not in Product_Category:
      raise ValueError(f"Invalid category: {value}. Must be one of {Product_Category}")
    return value

class Product_Data_Validation_Pydantic(Save_Product_Data_Validation):
  async def validate_on_save(self, product: Product_DS) -> None:
    _Save_Product_Model.model_validate(product.to_dict())

from enum import Enum
from typing import cast

class Product_Category(Enum):
  ELECTRONICS = "electronics"
  CLOTHING = "clothing"
  FOOD = "food"
  BOOKS = "books"
  OTHER = "other"

  def get_value(self):
    return self.value

  @staticmethod
  def get_category_by_value(value: str):
    return cast(Product_Category | None, Product_Category._value2member_map_.get(value))

from enum import Enum

class Product_Category(Enum):
  ELECTRONICS = "electronics"
  CLOTHING = "clothing"
  FOOD = "food"
  BOOKS = "books"
  OTHER = "other"

  def get_value(self):
    return self.value

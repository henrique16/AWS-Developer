from product.Product_Category import Product_Category
from product.Product_DS import Product_DS
from product.Product_Data_Validation import Save_Product_Data_Validation, Update_Product_Data_Validation

class Product_Data_Validation_Test(Save_Product_Data_Validation, Update_Product_Data_Validation):
  async def validate_on_save(self, product: Product_DS) -> None:
    if product.id:
      raise ValueError("Product ID is not allowed to be set on save")
    if not product.description:
      raise ValueError("Product description is required")
    _validate_price(product.price)
    _validate_category(product.category)

  async def validate_on_update(self, product: Product_DS) -> None:
    if not product.id:
      raise ValueError("Product ID is required")
    if product.price:
      _validate_price(product.price)
    if product.category:
      _validate_category(product.category)

def _validate_price(price: float) -> None:
  if not price:
    raise ValueError("Product price is required")
  if price <= 0:
      raise ValueError("Product price must be greater than 0")

def _validate_category(category: Product_Category) -> None:
  if not category:
    raise ValueError("Product category is required")
  if category not in Product_Category:
    raise ValueError("Product category must be a valid category")

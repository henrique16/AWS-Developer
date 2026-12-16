from product.Product_DS import Product_DS
from product.Product_Repository import Product_Repository


class Product_Repository_Mock(Product_Repository):
  async def list_products(self) -> list[Product_DS]:
    return [
      Product_DS(id="product_1", description="Description of Product 1", price=100), 
      Product_DS(id="product_2", description="Description of Product 2", price=200)
    ]
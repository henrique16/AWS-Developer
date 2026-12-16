from product.Product_Category import Product_Category
from product.Product_DS import Product_DS
from product.Product_Repository import Repository_Product_Category, Repository_Product_Query, Repository_Product_List

PRODUCTS = {
  "product_1": Product_DS(id="product_1", description="Description of Product 1", price=100, category=Product_Category.ELECTRONICS),
  "product_2": Product_DS(id="product_2", description="Description of Product 2", price=200, category=Product_Category.CLOTHING)
}

class Product_Repository_Mock(Repository_Product_Category, Repository_Product_Query, Repository_Product_List):
  async def list_all(self) -> list[Product_DS]:
    return [product for product in PRODUCTS.values()]

  async def get(self, id: str) -> Product_DS | None:
    return PRODUCTS.get(id)

  async def get_by_category(self, category: Product_Category) -> list[Product_DS]:
    return [product for product in PRODUCTS.values() if product.category == category]

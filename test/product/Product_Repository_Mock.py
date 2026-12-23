from product.Product_Category import Product_Category
from product.Product_DS import Product_DS
from product.Product_Repository import (
  Product_Delete,
  Product_List,
  Product_Query,
  Product_List_By_Category,
  Product_Save,
  Product_Update
)
import uuid

PRODUCTS = {
  "product_1": Product_DS(id="product_1", description="Description of Product 1", price=100, category=Product_Category.ELECTRONICS),
  "product_2": Product_DS(id="product_2", description="Description of Product 2", price=200, category=Product_Category.CLOTHING)
}

class Product_Repository_Mock(Product_List, Product_Query, Product_List_By_Category, Product_Save, Product_Delete, Product_Update):
  async def list_all(self) -> list[Product_DS]:
    return [product for product in PRODUCTS.values()]

  async def get(self, id: str) -> Product_DS | None:
    return PRODUCTS.get(id)

  async def get_by_category(self, category: Product_Category) -> list[Product_DS]:
    return [product for product in PRODUCTS.values() if product.category == category]

  async def save(self, product: Product_DS) -> Product_DS:
    product.id = str(uuid.uuid4())
    PRODUCTS[product.id] = product
    return PRODUCTS[product.id]

  async def delete(self, id: str) -> None:
    del PRODUCTS[id]

  async def update(self, product: Product_DS) -> Product_DS:
    if product.description:
      PRODUCTS[product.id].description = product.description
    if product.price:
      PRODUCTS[product.id].price = product.price
    if product.category:
      PRODUCTS[product.id].category = product.category
    return PRODUCTS[product.id]

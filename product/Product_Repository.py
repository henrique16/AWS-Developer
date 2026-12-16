from typing import Protocol
from product.Product_Category import Product_Category
from .Product_DS import Product_DS

class Repository_Product_List(Protocol):
  async def list_all(self) -> list[Product_DS]:
    ...

class Repository_Product_Query(Protocol):
  async def get(self, id: str) -> Product_DS | None:
    ...

class Repository_Product_Category(Protocol):
  async def get_by_category(self, category: Product_Category) -> list[Product_DS]:
    ...

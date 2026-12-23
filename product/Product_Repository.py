from typing import Protocol
from product.Product_Category import Product_Category
from .Product_DS import Product_DS

class Product_List(Protocol):
  async def list_all(self) -> list[Product_DS]:
    ...

class Product_Query(Protocol):
  async def get(self, id: str) -> Product_DS | None:
    ...

class Product_List_By_Category(Protocol):
  async def get_by_category(self, category: Product_Category) -> list[Product_DS]:
    ...

class Product_Save(Protocol):
  async def save(self, product: Product_DS) -> Product_DS:
    ...

class Product_Update(Protocol):
  async def update(self, product: Product_DS) -> Product_DS:
    ...

class Product_Delete(Protocol):
  async def delete(self, id: str) -> None:
    ...

from typing import Protocol
from .Product_DS import Product_DS

class Product_Repository(Protocol):
  async def list_products(self) -> list[Product_DS]:
    ...

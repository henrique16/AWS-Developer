from product.Product_DS import Product_DS
from typing import Protocol

class Save_Product_Data_Validation(Protocol):
  async def validate_on_save(self, product: Product_DS) -> None:
    ...

class Update_Product_Data_Validation(Protocol):
  async def validate_on_update(self, product: Product_DS) -> None:
    ...

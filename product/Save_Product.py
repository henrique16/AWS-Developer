from product.Product_DS import Product_DS
from product.Product_Repository import Product_Save

class Save_Product:
  def __init__(self, repository: Product_Save):
    self.repository = repository

  async def execute(self, product: Product_DS) -> Product_DS:
    return await self.repository.save(product)

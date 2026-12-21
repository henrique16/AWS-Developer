from product.Product_Repository import Product_Delete

class Delete_Product:
  def __init__(self, repository: Product_Delete):
    self.repository = repository

  async def execute(self, id: str) -> None:
    await self.repository.delete(id)

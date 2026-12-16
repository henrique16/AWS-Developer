from .Product_DS import Product_DS
from .Product_Repository import Repository_Product_Query

class Get_Product():
  def __init__(self, repository: Repository_Product_Query):
    self.repository = repository

  async def execute(self, id: str) -> Product_DS | None:
    return await self.repository.get(id)

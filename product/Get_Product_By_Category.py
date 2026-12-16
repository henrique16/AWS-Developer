from .Product_Category import Product_Category
from .Product_DS import Product_DS
from .Product_Repository import Repository_Product_Category

class Get_Product_By_Category():
  def __init__(self, repository: Repository_Product_Category):
    self.repository = repository

  async def execute(self, category: Product_Category) -> list[Product_DS]:
    return await self.repository.get_by_category(category)

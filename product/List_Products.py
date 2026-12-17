from .Product_Repository import Product_List

class List_Products():
  def __init__(self, repository: Product_List):
    self.repository = repository

  async def execute(self):
    products = await self.repository.list_all()
    return products

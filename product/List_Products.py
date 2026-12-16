from .Product_Repository import Repository_Product_List

class List_Products():
  def __init__(self, repository: Repository_Product_List):
    self.repository = repository

  async def execute(self):
    products = await self.repository.list_all()
    return products

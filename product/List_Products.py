from .Product_Repository import Product_Repository

class List_Products():
  def __init__(self, repository: Product_Repository):
    self.repository = repository

  async def execute(self):
    return self.repository.list_products()

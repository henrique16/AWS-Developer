from product.Product_DS import Product_DS
from product.Product_Repository import Product_Update
from product.Product_Data_Validation import Update_Product_Data_Validation

class Update_Product:
  def __init__(self, repository: Product_Update, validation: Update_Product_Data_Validation):
    self.repository = repository
    self.validation = validation

  async def execute(self, product: Product_DS) -> Product_DS:
    await self.validation.validate_on_update(product)
    return await self.repository.update(product)
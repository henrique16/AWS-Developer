from product.Product_DS import Product_DS
from product.Product_Repository import Product_Save
from product.Product_Data_Validation import Save_Product_Data_Validation

class Save_Product:
  def __init__(self, repository: Product_Save, validation: Save_Product_Data_Validation):
    self.repository = repository
    self.validation = validation

  async def execute(self, product: Product_DS) -> Product_DS:
    await self.validation.validate_on_save(product)
    return await self.repository.save(product)

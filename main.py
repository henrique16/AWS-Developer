from product.Delete_Product import Delete_Product
from product.List_Products import List_Products
from product.Get_Product import Get_Product
from product.Get_Product_By_Category import Get_Product_By_Category
from product.Product_Category import Product_Category
from product.Product_DS import Product_DS
from product.Save_Product import Save_Product
from product.Update_Product import Update_Product
from test.product.Product_Repository_Mock import Product_Repository_Mock
from test.product.Product_Data_Validation_Test import Product_Data_Validation_Test
import asyncio

from utils.Value_Conversion import convert_to_decimal

_product_repository = Product_Repository_Mock()
_product_validation = Product_Data_Validation_Test()
list_product = List_Products(_product_repository).execute
get_product = Get_Product(_product_repository).execute
get_product_by_category = Get_Product_By_Category(_product_repository).execute
save_product = Save_Product(_product_repository, _product_validation).execute
delete_product = Delete_Product(_product_repository).execute
update_product = Update_Product(_product_repository, _product_validation).execute

PRODUCTS = {
  "product_1": Product_DS(id="product_1", description="Description of Product 1", price=100, category=Product_Category.ELECTRONICS),
  "product_2": Product_DS(id="product_2", description="Description of Product 2", price=200, category=Product_Category.CLOTHING)
}

async def main():
  try:
    product = Product_DS(id="product_1", description="Description of Product 1", price=100, category=Product_Category.ELECTRONICS)
    dict_product = product.to_dict()
    dict_product.update({
      "created_at": "test"
    })
    print(dict_product)
    product = Product_DS.from_dict(dict_product)
    print(product)
    
    #price = convert_to_decimal(str(4545.4222))
    #print(price)
    #product = await save_product(Product_DS(
    #  id="",
    #  description="Test product",
    #  price=100,
    #  category=Product_Category.ELECTRONICS
    #))
    #print(product)
#
    #product = await update_product(Product_DS(
    #  id=product.id,
    #  description="",
    #  price="",
    #  category=Product_Category.BOOKS
    #))
    #print(product)
#
    #await delete_product(product.id)
#
    #products = await list_product()
    #print(products)
  except Exception as e:
    print("ERROR")
    print(e)

if __name__ == "__main__":
  asyncio.run(main())

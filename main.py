from product.Delete_Product import Delete_Product
from product.List_Products import List_Products
from product.Get_Product import Get_Product
from product.Get_Product_By_Category import Get_Product_By_Category
from product.Product_Category import Product_Category
from product.Product_DS import Product_DS
from product.Save_Product import Save_Product
from test.product.Product_Repository_Mock import Product_Repository_Mock
import asyncio

_product_repository = Product_Repository_Mock()
list_product = List_Products(_product_repository).execute
get_product = Get_Product(_product_repository).execute
get_product_by_category = Get_Product_By_Category(_product_repository).execute
save_product = Save_Product(_product_repository).execute
delete_product = Delete_Product(_product_repository).execute

PRODUCTS = {
  "product_1": Product_DS(id="product_1", description="Description of Product 1", price=100, category=Product_Category.ELECTRONICS),
  "product_2": Product_DS(id="product_2", description="Description of Product 2", price=200, category=Product_Category.CLOTHING)
}

async def main():
  #await save_product(Product_DS(
  #  id="",
  #  description="Description of Product 4",
  #  price=300,
  #  category=Product_Category.FOOD
  #))

  products = await list_product()
  print(products)

  await delete_product("")

  products = await list_product()
  print(products)

if __name__ == "__main__":
  asyncio.run(main())

from product.List_Products import List_Products
from product.Get_Product import Get_Product
from product.Get_Product_By_Category import Get_Product_By_Category
from product.Product_Category import Product_Category
from product.Product_DS import Product_DS
from test.product.Product_Repository_Mock import Product_Repository_Mock
import asyncio

_product_repository = Product_Repository_Mock()
list_product = List_Products(_product_repository).execute
get_product = Get_Product(_product_repository).execute
get_product_by_category = Get_Product_By_Category(_product_repository).execute

async def main():
  a = {}
  keys = list(a.keys())
  key = keys[0] if keys else ""
  print(key)
if __name__ == "__main__":
  asyncio.run(main())

from product.List_Products import List_Products
from test.product.Product_Repository_Mock import Product_Repository_Mock
import asyncio

async def main():
  product_repository = Product_Repository_Mock()
  list_product = List_Products(product_repository)

  try:
    products = await list_product.execute()
    print(products)
  except Exception as e:
    print(f"Error: {e}")

if __name__ == "__main__":
  asyncio.run(main())

from product.List_Products import List_Products
from product.Get_Product import Get_Product
from product.Get_Product_By_Category import Get_Product_By_Category
from product.Product_Category import Product_Category
from test.product.Product_Repository_Mock import Product_Repository_Mock
import asyncio

async def main():
  product_repository = Product_Repository_Mock()
  list_product = List_Products(product_repository)
  get_product = Get_Product(product_repository)
  get_product_by_category = Get_Product_By_Category(product_repository)

  try:
    products = await list_product.execute()
    print(products)

    print("--------------------------------")
    print("List of Products")
    for product in products:
      print(f"ID: {product.id}")
      print(f"Description: {product.description}")
      print(f"Price: {product.price}")
      print(f"Category: {product.category}")
      print("--------------------------------")


    product = await get_product.execute("product_1")
    print(product)

    print("--------------------------------")
    print("Product")
    if product:
      print(f"ID: {product.id}")
      print(f"Description: {product.description}")
      print(f"Price: {product.price}")
      print(f"Category: {product.category}")
    else:
      print("Product not found")
    print("--------------------------------")

    products_by_category = await get_product_by_category.execute(Product_Category.CLOTHING)
    print(products_by_category)

    print("--------------------------------")
    print("Products by Category")
    for product in products_by_category:
      print(f"ID: {product.id}")
      print(f"Description: {product.description}")
      print(f"Price: {product.price}")
      print(f"Category: {product.category}")
      print("--------------------------------")

  except Exception as e:
    print(f"Error: {e}")

if __name__ == "__main__":
  asyncio.run(main())

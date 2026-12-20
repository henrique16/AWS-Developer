import asyncio
from main import list_product
from aws_api_utils import create_default_response
from product.Product_DS import Product_DS

async def async_handler(event, context):
  print("--------------------------------")
  print("Get Products")
  print(event)
  print(context)
  print("--------------------------------")
  product_list = await list_product()
  dict_product_list = [get_dict_product(product) for product in product_list]
  return create_default_response(200, dict_product_list)

def get_dict_product(product: Product_DS):
  return {**product.to_dict(), "category": product.category.get_value()}

def handler(event, context):
  return asyncio.run(async_handler(event, context))
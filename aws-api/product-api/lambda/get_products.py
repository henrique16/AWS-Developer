import asyncio
from main import list_product 

async def async_handler(event, context):
  print("--------------------------------")
  print("Get Products")
  print(event)
  print(context)
  print("--------------------------------")
  return await list_product.execute()

def handler(event, context):
  return asyncio.run(async_handler(event, context))
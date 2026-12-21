import asyncio
import json
from aws_api_utils import create_default_response
from product.Product_DS import Product_DS
from main import save_product

async def _async_handler(event, context):
  body = event.get("body")

  if not body:
    return create_default_response(400, {"error": "Body is required"})

  try:
    body_dict = json.loads(body) if isinstance(body, str) else body
    product = Product_DS(**body_dict)
  except Exception as e:
    return create_default_response(400, {"error": f"Invalid product data: {e}"})

  await save_product(product)

  return create_default_response(200, {"message": "Product saved successfully"})

def handler(event, context):
  return asyncio.run(_async_handler(event, context))

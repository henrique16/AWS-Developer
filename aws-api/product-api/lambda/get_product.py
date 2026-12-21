from aws_api_utils import create_default_response
from main import get_product
from product_utils import get_dict_product
import asyncio

async def _async_handler(event, context):
  path_parameters = event.get("pathParameters", {})
  product_id = path_parameters.get("id")

  if not product_id:
    return create_default_response(400, { "error": "Product ID is required" })

  product = await get_product(product_id)
  
  if not product:
    return create_default_response(404, { "error": f"Product {product_id} not found" })

  return create_default_response(200, get_dict_product(product))

def handler(event, context):
  return asyncio.run(_async_handler(event, context))

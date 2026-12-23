import asyncio
from aws_api_utils import create_default_response

def handler(event, context):
  return asyncio.run(_async_handler(event, context))

async def _async_handler(event, context):
  return create_default_response(200, "Product deleted successfully")

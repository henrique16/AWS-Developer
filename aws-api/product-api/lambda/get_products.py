import asyncio
from main import list_product, get_product_by_category
from aws_api_utils import create_default_response
from product_utils import get_dict_product
from product.Product_Category import Product_Category

async def _async_handler(event, context):
  query_string_parameters = event.get("queryStringParameters") or {}
  keys = list(query_string_parameters.keys())
  key = keys[0] if keys else ""
  value = query_string_parameters.get(key, "")

  try:
    use_case = _map_use_case(key, value)
  except ValueError as e:
    return create_default_response(400, { "error": str(e) })

  product_list = await use_case
  dict_product_list = [get_dict_product(product) for product in product_list]
  
  return create_default_response(200, dict_product_list)

def _map_use_case(key: str, value: str):
  match key:
    case "category":
      category = Product_Category.get_category_by_value(value)

      if not category:
        raise ValueError("Invalid category")

      return get_product_by_category(category)

    case _:
      return list_product()

def handler(event, context):
  return asyncio.run(_async_handler(event, context))

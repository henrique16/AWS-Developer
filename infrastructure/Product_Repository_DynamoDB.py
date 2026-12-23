from product.Product_Category import Product_Category
from product.Product_DS import Product_DS
from product.Product_Repository import (
  Product_List,
  Product_Query,
  Product_List_By_Category,
  Product_Save,
  Product_Update,
  Product_Delete
)
import boto3
import uuid
from decimal import Decimal
from datetime import datetime, timezone
from botocore.exceptions import ClientError
from utils.Value_Conversion import convert_decimal_to_float, convert_to_decimal

_product_table = boto3.resource('dynamodb').Table("Products")

class Product_Repository_DynamoDB(Product_List, Product_Query, Product_List_By_Category, Product_Save, Product_Update, Product_Delete):
  async def list_all(self) -> list[Product_DS]:
    return []

  async def get(self, id: str) -> Product_DS | None:
    try:
      dict_product = _product_table.get_item(Key={"id": id}).get("Item")

      if not dict_product:
        return None
        
      price = convert_decimal_to_float(dict_product.get("price"))
      return Product_DS.from_dict({**dict_product, "price": price})
    except Exception as e:
      raise TypeError(f"Error getting the product {id} from table: {e}")

  async def get_by_category(self, category: Product_Category) -> list[Product_DS]:
    return []

  async def save(self, product: Product_DS) -> Product_DS:
    try:
      dict_product = product.to_dict()
      price = dict_product.get("price") or 0
      decimal_price = convert_to_decimal(str(price))
      timestamp = datetime.now(timezone.utc).isoformat()
      dict_product.update({
        "id": str(uuid.uuid4()),
        "price": decimal_price,
        "created_at": timestamp,
        "updated_at": timestamp,
        "updated_by": dict_product.get("user_arn") or ""
      })

      response = _product_table.put_item(Item=dict_product)

      print(f"The database response was: {response}")
      print(f"The saved product was: {dict_product}")
      
      dict_product.update({
        "price": convert_decimal_to_float(decimal_price)
      })

      print(f"The converted product was: {dict_product}")

      return Product_DS.from_dict(dict_product)
      
    except Exception as e:
      print(f"Error loading the product table: {e}")
      raise TypeError(f"Error saving the product in table: {e}")

  async def update(self, product: Product_DS) -> Product_DS:
    return product

  async def delete(self, id: str) -> None:
    return None

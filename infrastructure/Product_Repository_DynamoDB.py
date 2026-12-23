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
import boto3.dynamodb.conditions
import uuid
from decimal import Decimal
from datetime import datetime, timezone
from botocore.exceptions import ClientError
from utils.Value_Conversion import convert_to_decimal

#_product_table = boto3.resource('dynamodb').Table("Products")

class Product_Repository_DynamoDB(Product_List, Product_Query, Product_List_By_Category, Product_Save, Product_Update, Product_Delete):
  async def list_all(self) -> list[Product_DS]:
    return []

  async def get(self, id: str) -> Product_DS | None:
    return None

  async def get_by_category(self, category: Product_Category) -> list[Product_DS]:
    return []

  async def save(self, product: Product_DS) -> Product_DS:
    dict_product = product.to_dict()
    price = dict_product.get("price") or 0
    decimal_price = convert_to_decimal(str(price))
    timestamp = datetime.now(timezone.utc).isoformat()
    dict_product.update({
      "price": decimal_price,
      "created_at": timestamp,
      "updated_at": timestamp,
      "updated_by": dict_product.get("user_arn") or ""
    })

    return Product_DS.from_dict(dict_product)

  async def update(self, product: Product_DS) -> Product_DS:
    return product

  async def delete(self, id: str) -> None:
    return None

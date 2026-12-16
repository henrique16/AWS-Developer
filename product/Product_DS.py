from dataclasses import dataclass
from .Product_Category import Product_Category

@dataclass
class Product_DS:
  id: str
  description: str
  price: float
  category: Product_Category

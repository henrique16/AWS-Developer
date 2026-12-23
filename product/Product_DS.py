from __future__ import annotations
from dataclasses import dataclass
from .Product_Category import Product_Category

@dataclass
class Product_DS:
  id: str
  description: str
  price: float
  category: Product_Category

  def to_dict(self):
    return self.__dict__

  @classmethod
  def from_dict(cls, data: dict) -> Product_DS:
    return cls(**data)
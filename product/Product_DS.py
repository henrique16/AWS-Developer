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
    return {**self.__dict__, "category": self.category.get_value() if self.category else None}

  @classmethod
  def from_dict(cls, data: dict) -> Product_DS:
    known = Product_DS.__dataclass_fields__.keys()
    kwargs = {k: data[k] for k in known}
    if not isinstance(kwargs["category"], Product_Category):
      kwargs["category"] = Product_Category.get_category_by_value(kwargs["category"])
    obj = cls(**kwargs)
    return obj
from decimal import Decimal

def convert_to_decimal(value: str) -> Decimal:
  return Decimal(value)

def convert_decimal_to_float(value: Decimal) -> float:
  return float(value)

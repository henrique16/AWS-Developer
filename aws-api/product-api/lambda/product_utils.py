from product.Product_DS import Product_DS

def get_dict_product(product: Product_DS):
  return {**product.to_dict(), "category": product.category.get_value()}

import asyncio
from product.Product_DS import Product_DS

PRODUCTS = {
  "product_1": Product_DS(id="product_1", description="Description of Product 1", price=100, category=Product_Category.ELECTRONICS),
  "product_2": Product_DS(id="product_2", description="Description of Product 2", price=200, category=Product_Category.CLOTHING)
}

async def main():
  try:
    print(Product_DS.from_dict({"id": "product_1", "description": "Description of Product 1", "price": 100, "category": "electronics"}))

    #print(Product_Category.get_category_by_value("abc"))

    #product = Product_DS(id="", description="Description of Product 1", price=100, category=Product_Category.ELECTRONICS)
    #dict_product = product.to_dict()
    #dict_product.update({
    #  "test": "test"
    #})
    #print(dict_product)
    #product = Product_DS.from_dict(dict_product)
    #print(product)

    #product = await save_product(Product_DS(id="", description="Description of Product 1", price=100, category=Product_Category.ELECTRONICS))
    #print(product)
  except Exception as e:
    print("ERROR")
    print(e)

if __name__ == "__main__":
  asyncio.run(main())

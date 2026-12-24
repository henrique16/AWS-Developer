import asyncio
from infrastructure.product.Product_Data_Validation_Pydantic import Product_Data_Validation_Pydantic
from product.Product_Category import Product_Category
from product.Product_DS import Product_DS
from test.product.Product_DS_Test import from_dict_test_failure, to_dict_test_success, from_dict_test_success, to_dict_test_failure

PRODUCTS = {
  "product_1": Product_DS(id="", description="", price=10.111111, category=""),
  "product_2": Product_DS(id="product_2", description="Description of Product 2", price=200, category=Product_Category.CLOTHING)
}

async def main():
  try:
    await Product_Data_Validation_Pydantic().validate_on_save(PRODUCTS["product_1"])

    #to_dict_test_success()
    #from_dict_test_success()
    #to_dict_test_failure()
    #from_dict_test_failure()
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

from product.Product_Category import Product_Category
from product.Product_DS import Product_DS

product_1 = Product_DS(id="1", description="Test Product", price=100, category=Product_Category.ELECTRONICS)
product_2 = Product_DS(id="2", description="Test Product 2", price=102, category=Product_Category.BOOKS)
product_3 = Product_DS(id="3", description="Test Product 3", price=103, category=Product_Category.CLOTHING)

def to_dict_test_success():
  dict_product_1 = product_1.to_dict()
  dict_product_2 = product_2.to_dict()
  dict_product_3 = product_3.to_dict()

  print("Dict Product 1:", dict_product_1)
  print("")
  print("Dict Product 2:", dict_product_2)
  print("")
  print("Dict Product 3:", dict_product_3)
  print("-")
  print("-")
  print("-")

def from_dict_test_success():
  dict_product_1 = product_1.to_dict()
  dict_product_2 = product_2.to_dict()
  dict_product_3 = product_3.to_dict()

  product_1_from_dict = Product_DS.from_dict(dict_product_1)
  print("Product 1 from Dict:", product_1_from_dict)
  print("")
  product_2_from_dict = Product_DS.from_dict(dict_product_2)
  print("Product 2 from Dict:", product_2_from_dict)
  print("")
  product_3_from_dict = Product_DS.from_dict(dict_product_3)
  print("Product 3 from Dict:", product_3_from_dict)
  print("-")
  print("-")
  print("-")

def to_dict_test_failure():
  product_1 = Product_DS(id="1", description="Test Product", price=100, category=Product_Category.ELECTRONICS)
  product_2 = Product_DS(id="2", description="Test Product 2", price=102, category=Product_Category.BOOKS)
  product_3 = Product_DS(id="3", description="Test Product 3", price=103, category=Product_Category.CLOTHING)

  dict_product_1 = product_1.to_dict()
  dict_product_2 = product_2.to_dict()
  dict_product_3 = product_3.to_dict()

  dict_product_1.update({
    "id":"",
    "description":"",
    "price":0,
    "category":"",
    "test": "test"
  })
  dict_product_2.update({
    "category":"ABC",
    "test": "test"
  })
  dict_product_3.update({
    "category":"ABC",
    "test": "test"
  })

  print("Dict Product 1:", dict_product_1)
  print("")
  print("Dict Product 2:", dict_product_2)
  print("")
  print("Dict Product 3:", dict_product_3)
  print("-")
  print("-")
  print("-")

def from_dict_test_failure():
  dict_product_1 = product_1.to_dict()
  dict_product_2 = product_2.to_dict()
  dict_product_3 = product_3.to_dict()

  dict_product_1.update({
    "category":"",
    "test": "test"
  })
  dict_product_2.update({
    "category":"ABC",
    "test": "test"
  })
  dict_product_3.update({
    "category":"ABC",
    "test": "test"
  })

  product_1_from_dict = Product_DS.from_dict(dict_product_1)
  print("Product 1 from Dict:", product_1_from_dict)
  print("")
  product_2_from_dict = Product_DS.from_dict(dict_product_2)
  print("Product 2 from Dict:", product_2_from_dict)
  print("")
  product_3_from_dict = Product_DS.from_dict(dict_product_3)
  print("Product 3 from Dict:", product_3_from_dict)
  print("-")
  print("-")
  print("-")

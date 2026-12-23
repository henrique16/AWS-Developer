from infrastructure.Product_Repository_DynamoDB import Product_Repository_DynamoDB
from product.Delete_Product import Delete_Product
from product.Get_Product import Get_Product
from product.Get_Product_By_Category import Get_Product_By_Category
from product.List_Products import List_Products
from product.Save_Product import Save_Product
from product.Update_Product import Update_Product
from test.product.Product_Data_Validation_Test import Product_Data_Validation_Test
#from test.product.Product_Repository_Mock import Product_Repository_Mock

#_product_repository = Product_Repository_Mock()
_product_repository = Product_Repository_DynamoDB()
_product_validation = Product_Data_Validation_Test()
list_product = List_Products(_product_repository).execute
get_product = Get_Product(_product_repository).execute
get_product_by_category = Get_Product_By_Category(_product_repository).execute
save_product = Save_Product(_product_repository, _product_validation).execute
delete_product = Delete_Product(_product_repository).execute
update_product = Update_Product(_product_repository, _product_validation).execute

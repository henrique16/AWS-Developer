from aws_cdk import (
  # Duration,
  Stack,
  aws_lambda,
  aws_apigateway,
  CfnOutput,
  aws_dynamodb,
  # aws_sqs as sqs,
)
from constructs import Construct
import shutil
from pathlib import Path

class ProductApiStack(Stack):
  def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
    super().__init__(scope, construct_id, **kwargs)
    # The code that defines your stack goes her
    # example resource
    # queue = sqs.Queue(
    #     self, "ProductApiQueue",
    #     visibility_timeout=Duration.seconds(300),
    # )

    # Set up the DynamoDB table
    products_table = aws_dynamodb.Table(self, "ProductsTable",
      table_name="Products",
      partition_key=aws_dynamodb.Attribute(name="id", type=aws_dynamodb.AttributeType.STRING),
      billing_mode=aws_dynamodb.BillingMode.PAY_PER_REQUEST
    )
    # Set up the global secondary index
    products_table.add_global_secondary_index(
      index_name="category-index",
      partition_key=aws_dynamodb.Attribute(name="category", type=aws_dynamodb.AttributeType.STRING)
    )

    # Set up the Lambda functions
    runtime = _get_lambda_runtime()
    code = _get_lambda_code()

    self.get_products = aws_lambda.Function(
      self, "GetProducts",
      runtime=runtime,
      code=code,
      handler="get_products.handler",
    )
    # Grant read data permission to the get_products Lambda function
    products_table.grant_read_data(self.get_products)

    self.get_product = aws_lambda.Function(
      self, "GetProduct",
      runtime=runtime,
      code=code,
      handler="get_product.handler"
    )
    # Grant read data permission to the get_product Lambda function
    products_table.grant_read_data(self.get_product)

    self.save_product = aws_lambda.Function(
      self, "SaveProduct",
      runtime=runtime,
      code=code,
      handler="save_product.handler"
    )
    # Grant write data permission to the save_product Lambda function
    products_table.grant_write_data(self.save_product)

    self.update_product = aws_lambda.Function(
      self, "UpdateProduct",
      runtime=runtime,
      code=code,
      handler="update_product.handler"
    )
    # Grant write data permission to the update_product Lambda function
    products_table.grant_write_data(self.update_product)

    self.delete_product = aws_lambda.Function(
      self, "DeleteProduct",
      runtime=runtime,
      code=code,
      handler="delete_product.handler"
    )

    self.options = aws_lambda.Function(
      self, "Options",
      runtime=runtime,
      code=code,
      handler="options.handler"
    )

    # Set up the API Gateway
    api = aws_apigateway.RestApi(
      self, "ProductsAPI",
      deploy_options=aws_apigateway.StageOptions(stage_name="dev")
    )

    # Set up the resources
    products = api.root.add_resource("products")
    products.add_method("GET", aws_apigateway.LambdaIntegration(self.get_products))

    products.add_method("POST", aws_apigateway.LambdaIntegration(self.save_product))
    products.add_method("OPTIONS", aws_apigateway.LambdaIntegration(self.options))
    
    product_id = products.add_resource("{id}")
    product_id.add_method("GET", aws_apigateway.LambdaIntegration(self.get_product))
    product_id.add_method("DELETE", aws_apigateway.LambdaIntegration(self.delete_product))
    product_id.add_method("OPTIONS", aws_apigateway.LambdaIntegration(self.options))

    CfnOutput(self, "ProductsApiUrl", value=api.url)

def _get_lambda_runtime():
  return aws_lambda.Runtime.PYTHON_3_10

def _get_lambda_code():
  return aws_lambda.Code.from_asset(_bundle_lambda_asset())

def _bundle_lambda_asset():
  product_api_root = Path(__file__).resolve().parents[1]
  aws_api_root = Path(__file__).resolve().parents[2]
  repo_root = Path(__file__).resolve().parents[3]
  staging = product_api_root / ".lambda-bundle"
  print(f"Product API Root: {product_api_root}")
  print(f"AWS API Root: {aws_api_root}")
  print(f"Repo Root: {repo_root}")
  print(f"Staging: {staging}")

  if staging.exists():
    shutil.rmtree(staging)
  staging.mkdir()
  (staging / "infrastructure").mkdir()
  (staging / "utils").mkdir()

  for handler_file in (product_api_root / "lambda").glob("*.py"):
    print(f"Bundling: {handler_file}")
    shutil.copy2(handler_file, staging / handler_file.name)

  shutil.copy2(repo_root / "main.py", staging / "main.py")

  shutil.copytree(
    repo_root / "product",
    staging / "product",
    ignore=shutil.ignore_patterns("__pycache__"),
  )

  shutil.copytree(
    repo_root / "test",
    staging / "test",
    ignore=shutil.ignore_patterns("__pycache__"),
  )

  shutil.copy2(repo_root / "infrastructure/Product_Repository_DynamoDB.py", staging / "infrastructure/Product_Repository_DynamoDB.py")
  shutil.copy2(repo_root / "utils/Value_Conversion.py", staging / "utils/Value_Conversion.py")

  return str(staging)

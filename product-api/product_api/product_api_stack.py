from aws_cdk import (
  # Duration,
  Stack,
  aws_lambda,
  aws_apigateway
  # aws_sqs as sqs,
)
from constructs import Construct

class ProductApiStack(Stack):
  def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
    super().__init__(scope, construct_id, **kwargs)
    # The code that defines your stack goes her
    # example resource
    # queue = sqs.Queue(
    #     self, "ProductApiQueue",
    #     visibility_timeout=Duration.seconds(300),
    # )

    runtime = aws_lambda.Runtime.PYTHON_3_10
    code=aws_lambda.Code.from_asset("lambda")

    self.get_products = aws_lambda.Function(
      self, "GetProducts",
      runtime=runtime,
      code=code,
      handler="get_products.handler"
    )

    self.get_product = aws_lambda.Function(
      self, "GetProduct",
      runtime=runtime,
      code=code,
      handler="get_product.handler"
    )

    self.get_products_by_category = aws_lambda.Function(
      self, "GetProductsByCategory",
      runtime=runtime,
      code=code,
      handler="get_products_by_category.handler"
    )

    api = aws_apigateway.RestApi(
      self, "ProductsAPI",
      deploy_options=aws_apigateway.StageOptions(stage_name="dev")
    )

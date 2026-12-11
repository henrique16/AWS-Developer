import sys

import boto3
from botocore.exceptions import (
  BotoCoreError,
  ClientError,
  NoCredentialsError,
  PartialCredentialsError,
)

def list_buckets():
  s3 = boto3.client("s3")
  paginator = s3.get_paginator("list_buckets")
  for page in paginator.paginate():
    print(page)
    for bucket in page["Buckets"]:
      print(bucket)

def main() -> int:
  try:
    list_buckets()
    return 0
  except (NoCredentialsError, PartialCredentialsError):
    print(
      "AWS credentials are missing or incomplete. "
      "Configure them with `aws configure`, or set AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.",
      file=sys.stderr,
    )
    return 1
  except ClientError as error:
    detail = error.response.get("Error", {})
    code = detail.get("Code", "Unknown")
    message = detail.get("Message", str(error))
    print(f"S3 request failed ({code}): {message}", file=sys.stderr)
    return 1
  except BotoCoreError as error:
    print(f"S3 request failed: {error}", file=sys.stderr)
    return 1

if __name__ == "__main__":
  sys.exit(main())

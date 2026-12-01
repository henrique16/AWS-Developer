import boto3

session = boto3.Session(profile_name="dev")

print(session.get_credentials().method)

s3 = session.client("s3")

print(s3.list_buckets())

#
#paginator = s3.get_paginator("list_objects_v2")
#for page in paginator.paginate(Bucket=bucket):
#  for obj in page.get("Contents", []):
#    print(f"{obj['Key']} {obj['Size']}")


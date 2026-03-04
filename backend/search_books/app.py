import os
import json
import boto3
from boto3.dynamodb.conditions import Attr

TABLE = os.environ.get("TABLE_NAME")
db = boto3.resource("dynamodb")

def handler(event, context):
    q = (event.get("queryStringParameters") or {}).get("q")
    table = db.Table(TABLE)
    if not q:
        res = table.scan(Limit=100)
        items = res.get("Items", [])
    else:
        filt = Attr("title").contains(q) | Attr("author").contains(q) | Attr("description").contains(q)
        res = table.scan(FilterExpression=filt)
        items = res.get("Items", [])[:100]
    return {"statusCode": 200, "body": json.dumps(items)}

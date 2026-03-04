import os
import json
import boto3

TABLE = os.environ.get("TABLE_NAME")
db = boto3.resource("dynamodb")

def handler(event, context):
    book_id = (event.get("pathParameters") or {}).get("id")
    if not book_id:
        return {"statusCode": 400, "body": json.dumps({"error": "id required"})}
    table = db.Table(TABLE)
    table.delete_item(Key={"bookId": book_id})
    return {"statusCode": 200, "body": json.dumps({"ok": True})}

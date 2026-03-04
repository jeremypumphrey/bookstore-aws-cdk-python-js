import os
import json
import uuid
import boto3

TABLE = os.environ.get("TABLE_NAME")
db = boto3.resource("dynamodb")

def handler(event, context):
    body = {}
    try:
        body = json.loads(event.get("body") or "{}")
    except Exception:
        pass
    title = body.get("title")
    if not title:
        return {"statusCode": 400, "body": json.dumps({"error": "title required"})}
    book = {
        "bookId": str(uuid.uuid4()),
        "title": title,
        "author": body.get("author", ""),
        "description": body.get("description", "")
    }
    table = db.Table(TABLE)
    table.put_item(Item=book)
    return {"statusCode": 200, "body": json.dumps(book)}

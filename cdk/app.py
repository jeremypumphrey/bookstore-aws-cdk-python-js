#!/usr/bin/env python3
 from aws_cdk import App
 from bookstore_stack import BookstoreStack
 import os

 app = App()
 BookstoreStack(app, "BookstoreStack",
                env={
                    "region": os.getenv("CDK_DEFAULT_REGION", "us-east-1"),
                })
 app.synth()

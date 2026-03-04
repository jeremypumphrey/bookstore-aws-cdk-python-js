from aws_cdk import (
    Stack,
    Duration,
    RemovalPolicy,
    CfnOutput,
)
from constructs import Construct
from aws_cdk import aws_dynamodb as dynamodb
from aws_cdk import aws_lambda as _lambda
from aws_cdk import aws_s3 as s3
from aws_cdk import aws_s3_deployment as s3deploy
from aws_cdk import aws_cloudfront as cloudfront
from aws_cdk import aws_cloudfront_origins as origins

# Alpha modules for HTTP API
from aws_cdk import aws_apigatewayv2_alpha as apigwv2
from aws_cdk import aws_apigatewayv2_integrations_alpha as integrations

import os

class BookstoreStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs):
        super().__init__(scope, construct_id, **kwargs)

        # DynamoDB table
        table = dynamodb.Table(self, "BooksTable",
            partition_key=dynamodb.Attribute(name="bookId", type=dynamodb.AttributeType.STRING),
            billing_mode=dynamodb.BillingMode.PAY_PER_REQUEST,
            removal_policy=RemovalPolicy.DESTROY,
            table_name="BookstoreBooks"
        )

        # Lambda common props
        lambda_env = { "TABLE_NAME": table.table_name }

        add_fn = _lambda.Function(self, "AddBookFn",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="app.handler",
            code=_lambda.Code.from_asset(os.path.join(os.path.dirname(__file__), "..", "backend", "add_book")),
            timeout=Duration.seconds(10),
            environment=lambda_env,
            function_name="Bookstore-AddBook"
        )

        search_fn = _lambda.Function(self, "SearchBooksFn",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="app.handler",
            code=_lambda.Code.from_asset(os.path.join(os.path.dirname(__file__), "..", "backend", "search_books")),
            timeout=Duration.seconds(10),
            environment=lambda_env,
            function_name="Bookstore-SearchBooks"
        )

        delete_fn = _lambda.Function(self, "DeleteBookFn",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="app.handler",
            code=_lambda.Code.from_asset(os.path.join(os.path.dirname(__file__), "..", "backend", "delete_book")),
            timeout=Duration.seconds(10),
            environment=lambda_env,
            function_name="Bookstore-DeleteBook"
        )

        table.grant_read_write_data(add_fn)
        table.grant_read_data(search_fn)
        table.grant_write_data(delete_fn)

        # HTTP API
        http_api = apigwv2.HttpApi(self, "BookstoreHttpApi", api_name="BookstoreApi")

        add_integration = integrations.LambdaProxyIntegration(handler=add_fn)
        search_integration = integrations.LambdaProxyIntegration(handler=search_fn)
        delete_integration = integrations.LambdaProxyIntegration(handler=delete_fn)

        http_api.add_routes(path="/books", methods=[apigwv2.HttpMethod.POST], integration=add_integration)
        http_api.add_routes(path="/books", methods=[apigwv2.HttpMethod.GET], integration=search_integration)
        http_api.add_routes(path="/books/{id}", methods=[apigwv2.HttpMethod.DELETE], integration=delete_integration)

        # Frontend hosting: S3 + CloudFront
        site_bucket = s3.Bucket(self, "SiteBucket",
            website_index_document="index.html",
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=True,
            public_read_access=False
        )

        distribution = cloudfront.Distribution(self, "SiteDistribution",
            default_behavior={"origin": origins.S3Origin(site_bucket)},
            default_root_object="index.html"
        )

        s3deploy.BucketDeployment(self, "DeployFrontend",
            sources=[s3deploy.Source.asset(os.path.join(os.path.dirname(__file__), "..", "frontend", "dist"))],
            destination_bucket=site_bucket,
            distribution=distribution,
            distribution_paths=["/*"]
        )

        CfnOutput(self, "HttpApiUrl", value=http_api.api_endpoint)
        CfnOutput(self, "CloudFrontUrl", value=f"https://{distribution.distribution_domain_name}")

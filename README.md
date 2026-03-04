# Bookstore Monorepo — AWS CDK (Python) + Vue Frontend

Minimal repo that deploys:
- Frontend: Vue 3 (Vite) -> S3 + CloudFront
- Backend: Python AWS Lambda functions (add/search/delete)
- Database: DynamoDB
- IaC: AWS CDK v2 (Python)

Quick flow:
1. Install CDK dependencies: `python -m pip install -r cdk/requirements.txt`
2. Bootstrap (first time): `cd cdk && cdk bootstrap`
3. Build frontend: `cd frontend && VITE_API_BASE=<temp_api> npm install && npm run build`
4. Deploy: `cd cdk && cdk synth && cdk deploy`

Notes:
- This is a minimal starter. For packaging Lambda deps, use Docker bundling or Lambda Layers.
- The CDK stack expects built frontend assets in `frontend/dist` for S3 deployment.

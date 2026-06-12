# Proyecto 4 — API Serverless

## Objetivo

API REST serverless con Lambda + API Gateway HTTP API, DynamoDB, desplegada con SAM o CDK.

## Requisitos

- Lambda handler TypeScript (NestJS lambda adapter o functions individuales)
- API Gateway HTTP API
- DynamoDB tabla on-demand
- IAM roles least privilege
- CloudWatch Logs habilitados

## Arquitectura

```
Client → API Gateway HTTP API → Lambda → DynamoDB
```

## Implementación

### Endpoints ejemplo

- `GET /items` — list
- `POST /items` — create
- `GET /items/{id}` — get one

### Deploy

```bash
# CDK
cdk deploy ApiServerlessStack

# o SAM
sam build && sam deploy --guided
```

## Verificación

```bash
curl https://API_ID.execute-api.region.amazonaws.com/items
```

## Costos

~$0 con Free Tier (1M Lambda, DynamoDB 25GB).

## Entregables

- Código Lambda/Handlers
- CDK/SAM template
- Tests integración básicos

# Dominios del examen — AWS Certified Developer Associate (DVA-C02)

## Distribución

| Dominio | % | Enfoque desarrollador |
|---------|---|----------------------|
| Development with AWS Services | 32% | Lambda, API GW, DynamoDB, SDK, CI |
| Security | 26% | IAM, KMS, Cognito, encryption |
| Deployment | 24% | CFN, CDK, CodeDeploy, Beanstalk |
| Troubleshooting & Optimization | 18% | CloudWatch, X-Ray, performance |

## Mapa módulo → dominio

| Módulo academia | Dominio principal |
|-----------------|-------------------|
| 02-iam, 14-secrets | Security |
| 08-lambda, 09-api-gw, 06-dynamodb | Development |
| 20-cfn, 21-cdk, 22-ci-cd | Deployment |
| 15-cloudwatch, 16-cloudtrail | Troubleshooting |
| 03-ec2, 04-s3, 05-rds | Development + Deployment |
| 10-sqs, 11-sns, 12-eventbridge | Development |

## Servicios MUST KNOW

### Tier 1 (dominancia en examen)
- IAM (roles, policies, STS)
- Lambda (triggers, concurrency, DLQ)
- API Gateway (REST, authorizers)
- DynamoDB (keys, GSI, streams)
- S3 (policies, presigned, events)
- CloudFormation / CDK
- CloudWatch (logs, metrics, alarms)

### Tier 2 (frecuente)
- SQS, SNS, EventBridge
- RDS (Multi-AZ, replicas)
- VPC (subnets, SG, endpoints)
- KMS, Secrets Manager
- CodePipeline, CodeBuild
- X-Ray, CloudTrail
- ECS, ECR, Fargate

### Tier 3 (awareness)
- Step Functions
- Elastic Beanstalk
- SAM
- Cognito (auth flows básicos)

## Puntuación

- Escala: 100–1000
- Aprobado: **720+**
- 65 preguntas, 130 minutos
- Sin penalización por incorrectas

## Estrategia de repaso por semana

| Semana programa | Repaso dominio |
|-----------------|----------------|
| 4, 8, 12 | Development |
| 6, 10, 14 | Security |
| 18, 22 | Deployment |
| 16, 20, 23 | Troubleshooting + simulacros |

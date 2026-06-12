# Proyecto 9 — Plataforma SaaS Multi-Tenant

## Objetivo

API multi-tenant con aislamiento por tenant: datos segregados (partition key `tenantId`), auth Cognito, rate limiting API GW, billing awareness.

## Requisitos

- Amazon Cognito User Pool + JWT authorizer API GW
- DynamoDB single-table: `PK=TENANT#id`, `SK=ENTITY#type#id`
- Lambda authorizer o Cognito authorizer
- Usage plans API Gateway por tier (free/pro)
- S3 prefix por tenant: `s3://bucket/{tenantId}/`
- CloudWatch métricas por tenant (custom metrics)
- IaC CDK production-grade

## Arquitectura

```
Cognito → API GW (usage plan) → Lambda → DynamoDB (tenant partition)
                ↓
         S3 (tenant prefix)
                ↓
         CloudWatch (tenant metrics)
```

## Patrones multi-tenant

| Estrategia | Este proyecto |
|------------|---------------|
| Silo | DB por tenant (no — costoso) |
| Pool | Tabla compartida con tenantId (sí) |
| Bridge | Híbrido (awareness) |

## Implementación

1. Cognito pool con custom attribute `tenantId`
2. Post-confirmation Lambda asigna tenant
3. Middleware NestJS valida tenant del JWT
4. IAM fine-grained opcional con ABAC

## Verificación

- [ ] Tenant A no accede datos Tenant B
- [ ] Rate limit distinto por usage plan
- [ ] Audit log con tenantId en cada request

## Costos

~$20–50/mes dev con Cognito free tier 50k MAU.

## Entregables

- Documento aislamiento tenant
- Pen test checklist básico
- Demo video o screenshots 2 tenants
- CDK stacks completos

Este proyecto demuestra nivel **Associate+** y diferencia tu perfil en entrevistas.

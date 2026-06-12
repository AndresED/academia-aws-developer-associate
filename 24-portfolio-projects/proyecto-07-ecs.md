# Proyecto 7 — Microservicios en ECS

## Objetivo

Dos microservicios NestJS en ECS Fargate, ALB path-based routing, ECR para imágenes, auto scaling.

## Requisitos

- 2 servicios: `users-api`, `orders-api`
- ECR repos privados
- ECS Fargate cluster
- ALB: `/users/*` → users, `/orders/*` → orders
- Task definitions con env desde Secrets Manager
- Auto scaling por CPU

## Arquitectura

```
ALB → users-service (Fargate) → DynamoDB users
ALB → orders-service (Fargate) → DynamoDB orders
ECR ← CI push images
```

## Implementación

1. Build y push Docker a ECR
2. ECS services en private subnets
3. ALB en public subnets
4. Service discovery opcional (Cloud Map)

## Verificación

```bash
curl ALB/users/health
curl ALB/orders/health
```

## Costos

Fargate ~$15–40/mes dev. Parar services cuando no uses.

## Entregables

- 2 repos Docker
- Task definitions
- CDK stack ECS
- CI script push ECR

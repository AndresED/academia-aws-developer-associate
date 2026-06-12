# Proyectos de Portafolio — AWS Developer Associate

9 proyectos progresivos que demuestran competencia real como AWS Developer. Cada proyecto incluye consola + IaC (CDK en proyectos 8–9).

## Índice

| # | Proyecto | Dificultad | Módulos base |
|---|----------|------------|--------------|
| 1 | [Sitio estático S3](./proyecto-01-s3-static.md) | Básico | 04-s3 |
| 2 | [API REST en EC2](./proyecto-02-api-ec2.md) | Intermedio | 03-ec2, 07-vpc |
| 3 | [API REST + RDS](./proyecto-03-api-rds.md) | Intermedio | 05-rds, 07-vpc |
| 4 | [API Serverless](./proyecto-04-serverless-api.md) | Intermedio | 08-lambda, 09-api-gw |
| 5 | [Sistema colas SQS](./proyecto-05-sqs.md) | Intermedio | 10-sqs, 08-lambda |
| 6 | [Arquitectura event-driven](./proyecto-06-event-driven.md) | Avanzado | 11-sns, 12-eventbridge |
| 7 | [Microservicios ECS](./proyecto-07-ecs.md) | Avanzado | 17-ecr, 18-ecs, 19-fargate |
| 8 | [Sistema completo CDK](./proyecto-08-cdk-full.md) | Avanzado | 21-cdk |
| 9 | [SaaS Multi-Tenant](./proyecto-09-saas-multitenant.md) | Experto | Todos |

## Criterios de evaluación

Usa [sistema-feedback.md](../sistema-feedback.md) al entregar cada proyecto.

## Estructura recomendada de repo

```
portfolio/
├── proyecto-01-s3/
│   ├── README.md
│   ├── architecture.png
│   ├── infrastructure/     # CDK cuando aplique
│   └── screenshots/
└── ...
```

## Timeline integrado

| Mes | Proyectos |
|-----|-----------|
| 1 | P1, inicio P2 |
| 2 | P2, P3, inicio P4 |
| 3 | P4, P5 |
| 4 | P6 |
| 5 | P7 |
| 6 | P8, P9 |

## Para LinkedIn / CV

Cada proyecto debe tener README con:
- Problema de negocio
- Arquitectura
- Servicios AWS usados
- Lecciones aprendidas
- Link a repo (opcional)

# Proyecto 2 — API REST desplegada en EC2

## Objetivo

Desplegar API NestJS en EC2 con Docker, Security Groups correctos, y acceso vía ALB (opcional) o IP pública en dev.

## Requisitos

- API NestJS con health endpoint `GET /health`
- Docker image en EC2
- Security Group: solo 80/443 desde ALB o tu IP
- Key pair para SSH (solo dev) o Session Manager
- User IAM role en EC2 (no access keys en app)

## Arquitectura

```
Internet → ALB → EC2 (Docker/NestJS) → (sin DB en v1)
```

## Implementación

### Fase 1 — EC2 manual

1. Launch Amazon Linux 2023 t3.micro
2. Instalar Docker
3. `docker run` imagen NestJS
4. SG: inbound 3000 solo desde tu IP

### Fase 2 — ALB

1. Target group → EC2 instance
2. ALB listener 80 → target group
3. SG: ALB acepta 80/443; EC2 solo desde ALB SG

### Fase 3 — IaC

CloudFormation o CDK: VPC mínima, EC2, SG, ALB.

## Verificación

```bash
curl http://ALB_DNS/health
# {"status":"ok"}
```

## Costos

~$0–15/mes (Free Tier EC2 750h). ALB ~$16/mes si activo.

## Entregables

- Dockerfile NestJS
- Diagrama arquitectura
- Scripts deploy
- Evidencia curl/Postman

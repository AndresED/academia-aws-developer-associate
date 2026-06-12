# Proyecto 3 — API REST con RDS

## Objetivo

API NestJS con PostgreSQL en RDS, conexión segura desde EC2/ECS en subnet privada, secrets en Secrets Manager.

## Requisitos

- RDS PostgreSQL (db.t3.micro, single-AZ dev)
- EC2 o ECS en private subnet
- NAT Gateway o VPC endpoints (awareness costos)
- TypeORM/Prisma con connection string desde Secrets Manager
- Backups automáticos habilitados

## Arquitectura

```
ALB (public) → EC2/ECS (private) → RDS (private)
                      ↓
              Secrets Manager (DB creds)
```

## Implementación

1. VPC con public + private subnets
2. RDS en private subnet, SG solo desde app SG
3. NestJS module Config + Secrets Manager SDK
4. Migraciones Prisma/TypeORM en deploy

## Verificación

- [ ] API CRUD funcional
- [ ] RDS no accesible desde internet
- [ ] Credenciales no en código ni env file en repo

## Costos

RDS micro Free Tier 12 meses. NAT Gateway ~$32/mes — considerar VPC endpoints o lab temporal.

## Entregables

- Entity + migration ejemplo
- Diagrama VPC
- IaC stack completo

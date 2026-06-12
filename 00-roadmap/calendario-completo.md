# Calendario completo — 6 meses

Programa de **119 días** de estudio (~24 semanas, 5 días/semana).

## Resumen por mes

| Mes | Semanas | Módulos | Días | Horas est. |
|-----|---------|---------|------|------------|
| 1 | 1–4 | 00–02 | 20 | ~28 h |
| 2 | 5–8 | 03–05 | 20 | ~30 h |
| 3 | 9–12 | 06–08 | 20 | ~32 h |
| 4 | 13–16 | 09–12 | 20 | ~30 h |
| 5 | 17–20 | 13–19 | 20 | ~30 h |
| 6 | 21–24 | 20–23 | 19 | ~32 h |

## Mes 1 — Fundamentos y seguridad

### Semana 1 (Días 1–5)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 1 | 00-roadmap | Introducción academia y certificación | 90 |
| 2 | 00-roadmap | Configuración cuenta AWS y herramientas | 120 |
| 3 | 00-roadmap | Plan personalizado y Free Tier | 60 |
| 4 | 01-cloud | Modelo responsabilidad compartida | 60 |
| 5 | 01-cloud | Regiones, AZs y edge locations | 90 |

### Semana 2 (Días 6–10)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 6 | 01-cloud | Servicios core compute/storage/network | 90 |
| 7 | 01-cloud | Modelo precios y Free Tier | 60 |
| 8 | 01-cloud | Consola, CLI y CloudShell | 120 |
| 9 | 02-iam | Usuarios, grupos y políticas | 90 |
| 10 | 02-iam | Roles IAM y trust policies | 90 |

### Semana 3 (Días 11–15)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 11 | 02-iam | Políticas JSON identity vs resource | 90 |
| 12 | 02-iam | IAM para apps y SDK | 120 |
| 13 | 02-iam | STS, MFA y mejores prácticas | 90 |
| 14 | 02-iam | Lab IAM completo | 120 |
| 15 | 03-ec2 | Instancias, tipos y AMIs | 90 |

### Semana 4 (Días 16–20)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 16 | 03-ec2 | Security Groups y Key Pairs | 90 |
| 17 | 03-ec2 | Elastic IP y placement groups | 60 |
| 18 | 03-ec2 | EBS volúmenes y snapshots | 90 |
| 19 | 03-ec2 | Load Balancers y Auto Scaling | 120 |
| 20 | 03-ec2 | Desplegar NestJS en EC2 | 120 |

**Portfolio Mes 1**: Iniciar Proyecto 1 (S3 static) y Proyecto 2 (EC2 API)

---

## Mes 2 — Compute y datos

### Semana 5 (Días 21–25)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 21 | 03-ec2 | Lab EC2 producción básica | 120 |
| 22 | 04-s3 | Buckets, objetos y ACLs | 90 |
| 23 | 04-s3 | Versioning, lifecycle, storage classes | 90 |
| 24 | 04-s3 | Políticas bucket y presigned URLs | 90 |
| 25 | 04-s3 | Static website hosting | 90 |

### Semana 6 (Días 26–30)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 26 | 04-s3 | S3 para backends uploads y eventos | 120 |
| 27 | 05-rds | RDS overview y engines | 90 |
| 28 | 05-rds | Multi-AZ y read replicas | 90 |
| 29 | 05-rds | Backups, snapshots y PITR | 90 |
| 30 | 05-rds | RDS Proxy y Parameter Groups | 90 |

### Semana 7 (Días 31–35)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 31 | 05-rds | NestJS + RDS PostgreSQL | 120 |
| 32 | 06-dynamodb | Tablas, items y tipos | 90 |
| 33 | 06-dynamodb | Partition/sort key e índices | 90 |
| 34 | 06-dynamodb | On-demand vs provisioned | 90 |
| 35 | 06-dynamodb | Streams y TTL | 90 |

### Semana 8 (Días 36–40)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 36 | 06-dynamodb | SDK v3 y single-table design | 120 |
| 37 | 07-vpc | VPC, subnets y CIDR | 90 |
| 38 | 07-vpc | IGW y NAT Gateway | 90 |
| 39 | 07-vpc | Security Groups vs NACLs | 90 |
| 40 | 07-vpc | VPC Endpoints y PrivateLink | 90 |

**Portfolio Mes 2**: Proyecto 3 (API + RDS), Proyecto 4 (Serverless)

---

## Mes 3 — Serverless y APIs

### Semana 9 (Días 41–45)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 41 | 07-vpc | Peering y Transit Gateway intro | 90 |
| 42 | 07-vpc | Arquitectura 3-tier VPC | 120 |
| 43 | 07-vpc | Lab VPC completa | 120 |
| 44 | 08-lambda | Funciones, runtimes, handlers | 90 |
| 45 | 08-lambda | Triggers y event sources | 90 |

### Semana 10 (Días 46–50)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 46 | 08-lambda | Env vars y layers | 90 |
| 47 | 08-lambda | Concurrencia, DLQ y retry | 90 |
| 48 | 08-lambda | Lambda TypeScript y NestJS | 120 |
| 49 | 08-lambda | Sync vs async invocation | 90 |
| 50 | 08-lambda | Lab Lambda producción | 120 |

### Semana 11 (Días 51–55)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 51 | 09-api-gw | REST API vs HTTP API | 90 |
| 52 | 09-api-gw | Integraciones Lambda y HTTP | 90 |
| 53 | 09-api-gw | Authorizers IAM/Lambda/Cognito | 120 |
| 54 | 09-api-gw | Stages, deployments, throttling | 90 |
| 55 | 09-api-gw | API Gateway + Lambda completo | 120 |

### Semana 12 (Días 56–60)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 56 | 10-sqs | Standard vs FIFO | 90 |
| 57 | 10-sqs | Producers, consumers, visibility | 90 |
| 58 | 10-sqs | DLQ y poison messages | 90 |
| 59 | 10-sqs | Patrones Lambda + SQS | 120 |
| 60 | 11-sns | Topics, subscriptions, fan-out | 90 |

**Portfolio Mes 3**: Proyecto 5 (SQS), iniciar Proyecto 6 (event-driven)

---

## Mes 4 — Eventos y observabilidad

### Semana 13 (Días 61–65)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 61 | 11-sns | SNS + SQS pattern | 90 |
| 62 | 11-sns | SMS, email, mobile push | 60 |
| 63 | 12-eventbridge | Event bus y rules | 90 |
| 64 | 12-eventbridge | Scheduled events y cron | 90 |
| 65 | 12-eventbridge | Event patterns y filtros | 90 |

### Semana 14 (Días 66–70)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 66 | 12-eventbridge | Arquitectura event-driven | 120 |
| 67 | 13-step-fn | State machines y estados | 90 |
| 68 | 13-step-fn | Standard vs Express | 90 |
| 69 | 13-step-fn | Integraciones Lambda y SQS | 90 |
| 70 | 13-step-fn | Orquestación workflows reales | 120 |

### Semana 15 (Días 71–75)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 71 | 14-secrets | Secrets vs SSM Parameter Store | 90 |
| 72 | 14-secrets | Rotación automática | 90 |
| 73 | 14-secrets | Integración Lambda y RDS | 90 |
| 74 | 15-cloudwatch | Métricas, logs, dashboards | 90 |
| 75 | 15-cloudwatch | Alarmas y SNS actions | 90 |

### Semana 16 (Días 76–80)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 76 | 15-cloudwatch | Log Insights y métricas custom | 90 |
| 77 | 15-cloudwatch | Observabilidad aplicaciones | 120 |
| 78 | 16-cloudtrail | Audit logs y trail config | 90 |
| 79 | 16-cloudtrail | Event history y Lake | 90 |
| 80 | 16-cloudtrail | Seguridad y compliance | 60 |

**Portfolio Mes 4**: Completar Proyecto 6 (event-driven)

---

## Mes 5 — Contenedores e IaC

### Semana 17 (Días 81–85)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 81 | 17-ecr | Repositorios y lifecycle | 90 |
| 82 | 17-ecr | Push/pull Docker | 90 |
| 83 | 17-ecr | Scanning y buenas prácticas | 60 |
| 84 | 18-ecs | Clusters, tasks, services | 90 |
| 85 | 18-ecs | Task definitions y networking | 90 |

### Semana 18 (Días 86–90)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 86 | 18-ecs | ECS con ALB y auto scaling | 120 |
| 87 | 18-ecs | NestJS en ECS | 120 |
| 88 | 18-ecs | Lab microservicios ECS | 120 |
| 89 | 19-fargate | Fargate vs EC2 launch type | 90 |
| 90 | 19-fargate | Task sizing y networking | 90 |

### Semana 19 (Días 91–95)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 91 | 19-fargate | Fargate + ECR deploy | 120 |
| 92 | 19-fargate | Costos y cuándo Fargate | 60 |
| 93 | 20-cfn | Templates YAML/JSON | 90 |
| 94 | 20-cfn | Stacks, changesets, drift | 90 |
| 95 | 20-cfn | Parameters, outputs, mappings | 90 |

### Semana 20 (Días 96–100)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 96 | 20-cfn | Nested stacks y modules | 90 |
| 97 | 20-cfn | Lab CloudFormation completo | 120 |
| 98 | 21-cdk | CDK overview y constructs | 90 |
| 99 | 21-cdk | Stacks con TypeScript | 90 |
| 100 | 21-cdk | L2 constructs Lambda, API GW | 120 |

**Portfolio Mes 5**: Proyecto 7 (ECS microservicios)

---

## Mes 6 — CDK, CI/CD y certificación

### Semana 21 (Días 101–105)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 101 | 21-cdk | L3 patterns y assets | 90 |
| 102 | 21-cdk | CDK para NestJS backend | 120 |
| 103 | 21-cdk | Testing CDK y CI | 90 |
| 104 | 21-cdk | Lab despliegue CDK completo | 120 |
| 105 | 22-ci-cd | CodeCommit, CodeBuild, Pipeline | 90 |

### Semana 22 (Días 106–110)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 106 | 22-ci-cd | GitHub Actions + AWS deploy | 120 |
| 107 | 22-ci-cd | CodeDeploy blue/green | 90 |
| 108 | 22-ci-cd | SAM y Elastic Beanstalk intro | 90 |
| 109 | 22-ci-cd | Pipeline end-to-end | 120 |
| 110 | 23-cert | Repaso dominio Development | 120 |

### Semana 23 (Días 111–115)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 111 | 23-cert | Repaso dominio Security | 120 |
| 112 | 23-cert | Repaso dominio Deployment | 120 |
| 113 | 23-cert | Repaso dominio Troubleshooting | 120 |
| 114 | 23-cert | Simulacro 1 (65 preguntas) | 130 |
| 115 | 23-cert | Análisis simulacro 1 | 90 |

### Semana 24 (Días 116–119)

| Día | Módulo | Tema | min |
|-----|--------|------|-----|
| 116 | 23-cert | Simulacro 2 (65 preguntas) | 130 |
| 117 | 23-cert | Análisis simulacro 2 | 90 |
| 118 | 23-cert | Repaso trampas y comparaciones | 90 |
| 119 | 23-cert | Día antes del examen | 60 |

**Portfolio Mes 6**: Proyecto 8 (CDK completo), Proyecto 9 (SaaS multi-tenant)

---

## Ritmos de estudio

| Ritmo | min/día | Fin estimado |
|-------|---------|--------------|
| Ligero | 60 | ~7 meses |
| Standard | 90 | ~6 meses |
| Intensivo | 120 | ~5 meses |

## Contenido semanal (Módulo 25)

Cada semana genera material en `25-content-creation/semana-XX/`.

## Portfolio integrado

| Proyecto | Mes ideal | Módulos base |
|----------|-----------|--------------|
| P1 S3 static | Mes 1 | 04-s3 |
| P2 API EC2 | Mes 1–2 | 03-ec2 |
| P3 API RDS | Mes 2 | 05-rds, 07-vpc |
| P4 Serverless | Mes 2–3 | 08-lambda, 09-api-gw |
| P5 SQS | Mes 3 | 10-sqs |
| P6 Event-driven | Mes 3–4 | 11-sns, 12-eventbridge |
| P7 ECS | Mes 5 | 18-ecs, 19-fargate |
| P8 CDK full | Mes 6 | 21-cdk |
| P9 SaaS multi-tenant | Mes 6+ | Todos |

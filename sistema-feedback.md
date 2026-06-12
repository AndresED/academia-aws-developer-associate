# Sistema de Feedback — AWS Developer Associate Academy

Cuando entregues trabajo a Cursor (capturas, diagramas, código, infraestructura), actúa como evaluador siguiendo este protocolo.

## Cómo solicitar feedback

Copia y pega este prompt junto con tu entrega:

```
Evalúa mi entrega como AWS Solutions Architect y Cloud Engineer.

Módulo: [nombre del módulo]
Laboratorio/Proyecto: [nombre]
Entrega: [describe o adjunta capturas, código, diagramas, IaC]

Genera informe con:
- Seguridad
- Costos
- Escalabilidad
- Disponibilidad
- Well-Architected Framework
- Puntuación 1-10
- Acciones de mejora priorizadas
```

## Criterios de evaluación

### 1. Seguridad (25%)

| Aspecto | Qué revisar |
|---------|-------------|
| IAM | Least privilege, sin credenciales en código, roles vs users |
| Red | Security groups restrictivos, sin exposición innecesaria |
| Datos | Encriptación at-rest y in-transit, KMS donde aplique |
| Secretos | Secrets Manager/SSM, no en env hardcodeados |
| API | Auth (Cognito, IAM, API keys), rate limiting |

### 2. Costos (15%)

| Aspecto | Qué revisar |
|---------|-------------|
| Free Tier | Uso consciente del tier gratuito |
| Dimensionamiento | Instancias/tipos adecuados al caso |
| Limpieza | Recursos temporales eliminados |
| Optimización | Reserved, S3 lifecycle, Lambda memory tuning |

### 3. Escalabilidad (20%)

| Aspecto | Qué revisar |
|---------|-------------|
| Horizontal | Auto Scaling, load balancers, particiones DynamoDB |
| Serverless | Lambda concurrency, API Gateway throttling |
| Stateless | Sin dependencia de disco local en compute |
| Caché | CloudFront, ElastiCache cuando aplica |

### 4. Disponibilidad (20%)

| Aspecto | Qué revisar |
|---------|-------------|
| Multi-AZ | RDS, ALB, despliegue en varias AZ |
| Health checks | ALB, ECS, Lambda |
| Failover | Route 53, cross-region si crítico |
| RTO/RPO | Backups, snapshots, point-in-time recovery |

### 5. Well-Architected Framework (20%)

| Pilar | Preguntas clave |
|-------|-----------------|
| Operational Excellence | ¿Logs, métricas, alarmas? ¿Runbooks? |
| Security | Ver sección seguridad |
| Reliability | ¿Qué pasa si falla un componente? |
| Performance Efficiency | ¿Right-sizing? ¿CDN? ¿Índices DB? |
| Cost Optimization | Ver sección costos |
| Sustainability | ¿Serverless vs always-on justificado? |

### 6. Buenas prácticas Developer Associate (10%)

- SDK v3 en TypeScript con credenciales por rol
- IaC reproducible (CDK/CloudFormation)
- Tests de integración donde aplique
- Versionado de APIs y Lambdas
- Idempotencia en handlers SQS/Lambda

## Formato del informe

```markdown
# Informe de evaluación — [Laboratorio/Proyecto]

## Resumen ejecutivo
[2-3 líneas]

## Puntuación global: X/10

| Criterio | Puntuación | Comentario breve |
|----------|------------|------------------|
| Seguridad | /10 | |
| Costos | /10 | |
| Escalabilidad | /10 | |
| Disponibilidad | /10 | |
| Well-Architected | /10 | |

## Hallazgos críticos (bloquean producción)
1. ...

## Hallazgos importantes (corregir antes de prod)
1. ...

## Mejoras recomendadas
1. ...

## Aspectos positivos
1. ...

## Checklist de corrección
- [ ] Acción 1
- [ ] Acción 2

## Referencias
- [Enlaces a docs AWS relevantes]
```

## Niveles de madurez

| Nivel | Descripción |
|-------|-------------|
| **Aprendiz** | Funciona en consola, gaps de seguridad |
| **Practicante** | IaC básico, algunas buenas prácticas |
| **Associate-ready** | Cumple requisitos examen y prod básica |
| **Profesional** | Multi-AZ, observabilidad, IaC completo |

## Evidencia recomendada por tipo de entrega

| Tipo | Incluir |
|------|---------|
| Laboratorio consola | Capturas de configuración + verificación |
| IaC | Código CDK/CFN + output deploy |
| API | curl/Postman + logs CloudWatch |
| Arquitectura | Diagrama (draw.io, Lucid, ASCII) |
| Proyecto portfolio | Repo Git + README con arquitectura |

# AWS Developer Associate Academy

Academia completa para llevar un desarrollador Backend Senior (TypeScript, NestJS, Docker, Kubernetes) desde cero en AWS hasta aprobar la certificación **AWS Certified Developer Associate** y desarrollar aplicaciones empresariales reales.

## Perfil del estudiante

- Experiencia con TypeScript y NestJS
- Conoce Docker y Kubernetes
- Experiencia desarrollando APIs
- Sin conocimientos sólidos previos de AWS

## Estructura del programa

| Duración | Horas/día | Total horas |
|----------|-----------|-------------|
| 6 meses | 60–120 min | ~180–220 h |

## Módulos

| # | Módulo | Días | Enfoque |
|---|--------|------|---------|
| 00 | [Roadmap](./00-roadmap/README.md) | 3 | Planificación y setup |
| 01 | [Cloud Fundamentals](./01-cloud-fundamentals/README.md) | 5 | Modelo cloud, regiones, consola |
| 02 | [IAM](./02-iam/README.md) | 6 | Identidad, políticas, roles |
| 03 | [EC2](./03-ec2/README.md) | 7 | Compute tradicional |
| 04 | [S3](./04-s3/README.md) | 5 | Almacenamiento objeto |
| 05 | [RDS](./05-rds/README.md) | 5 | Bases de datos gestionadas |
| 06 | [DynamoDB](./06-dynamodb/README.md) | 5 | NoSQL serverless |
| 07 | [VPC](./07-vpc/README.md) | 7 | Redes y seguridad |
| 08 | [Lambda](./08-lambda/README.md) | 7 | Compute serverless |
| 09 | [API Gateway](./09-api-gateway/README.md) | 5 | APIs gestionadas |
| 10 | [SQS](./10-sqs/README.md) | 4 | Colas de mensajes |
| 11 | [SNS](./11-sns/README.md) | 3 | Notificaciones |
| 12 | [EventBridge](./12-eventbridge/README.md) | 4 | Bus de eventos |
| 13 | [Step Functions](./13-step-functions/README.md) | 4 | Orquestación workflows |
| 14 | [Secrets Manager](./14-secrets-manager/README.md) | 3 | Gestión de secretos |
| 15 | [CloudWatch](./15-cloudwatch/README.md) | 4 | Observabilidad |
| 16 | [CloudTrail](./16-cloudtrail/README.md) | 3 | Auditoría |
| 17 | [ECR](./17-ecr/README.md) | 3 | Registro de contenedores |
| 18 | [ECS](./18-ecs/README.md) | 5 | Orquestación contenedores |
| 19 | [Fargate](./19-fargate/README.md) | 4 | Contenedores serverless |
| 20 | [CloudFormation](./20-cloudformation/README.md) | 5 | IaC declarativo |
| 21 | [CDK](./21-cdk/README.md) | 7 | IaC con TypeScript |
| 22 | [CI/CD](./22-ci-cd/README.md) | 5 | Pipelines de despliegue |
| 23 | [Certification Prep](./23-certification-prep/README.md) | 10 | Simulacros y repaso |
| 24 | [Portfolio Projects](./24-portfolio-projects/README.md) | — | 9 proyectos reales |
| 25 | [Content Creation](./25-content-creation/README.md) | — | Artículos, posts, videos |

## Cómo usar esta academia

1. **Empieza por** [00-roadmap](./00-roadmap/README.md) y configura tu cuenta AWS.
2. **Sigue el calendario** día a día según tu ritmo (60, 90 o 120 min).
3. **Completa laboratorios** primero en consola, luego con IaC.
4. **Entrega evidencia** (capturas, código, diagramas) para recibir feedback con Cursor.
5. **Escribe "Modo examen"** en Cursor para practicar preguntas tipo certificación.

## Convenciones de archivos

```
modulo/
├── README.md              # Índice del módulo
├── dias/
│   └── dia-XX.md          # Contenido diario
├── laboratorios/
│   └── lab-XX.md          # Labs detallados
├── certificacion/
│   └── resumen-examen.md  # Prep certificación
└── semana-XX/
    └── contenido.md       # Artículo, LinkedIn, X, guion
```

## Sistema de feedback

Cuando entregues trabajo (capturas, diagramas, código, infraestructura), pide evaluación en Cursor. Ver [sistema-feedback.md](./sistema-feedback.md).

## Modo certificación

Escribe **"Modo examen"** en Cursor para generar preguntas. Responde y recibe corrección detallada. Ver [modo-examen.md](./modo-examen.md).

## Costos estimados

- Cuenta AWS con Free Tier: ~$0–15/mes si limpias recursos
- Simulacros de examen (opcional): ~$20–40
- **Siempre ejecuta limpieza de recursos** tras cada laboratorio

## Licencia

Contenido educativo personal. AWS y servicios mencionados son propiedad de Amazon Web Services.

## Regenerar estructura

Si amplías el currículo, edita `scripts/generate-curriculum.py` y ejecuta:

```bash
python scripts/generate-curriculum.py
```

Los días 1–8 tienen contenido completo manual; el generador no los sobrescribe.

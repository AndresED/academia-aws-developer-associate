#!/usr/bin/env python3
"""Generador de estructura de la academia AWS Developer Associate."""

import os
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

# Calendario: (modulo_dir, modulo_nombre, dias con titulo y duracion)
CURRICULUM = [
    ("00-roadmap", "Roadmap y Setup", [
        ("Introducción a la academia y certificación", 90),
        ("Configuración cuenta AWS y herramientas", 120),
        ("Plan de estudio personalizado y Free Tier", 60),
    ]),
    ("01-cloud-fundamentals", "Cloud Fundamentals", [
        ("Modelo de responsabilidad compartida", 60),
        ("Regiones, AZs y edge locations", 90),
        ("Servicios core: compute, storage, networking", 90),
        ("Modelo de precios y Free Tier", 60),
        ("Consola AWS, CLI y CloudShell", 120),
    ]),
    ("02-iam", "IAM", [
        ("Usuarios, grupos y políticas IAM", 90),
        ("Roles IAM y trust policies", 90),
        ("Políticas JSON: identity vs resource", 90),
        ("IAM para aplicaciones y SDK", 120),
        ("STS, MFA y mejores prácticas", 90),
        ("Laboratorio IAM completo", 120),
    ]),
    ("03-ec2", "EC2", [
        ("Instancias, tipos y AMIs", 90),
        ("Security Groups y Key Pairs", 90),
        ("Elastic IP y placement groups", 60),
        ("EBS: volúmenes y snapshots", 90),
        ("Load Balancers y Auto Scaling", 120),
        ("Desplegar NestJS en EC2", 120),
        ("Lab EC2 producción básica", 120),
    ]),
    ("04-s3", "S3", [
        ("Buckets, objetos y ACLs", 90),
        ("Versioning, lifecycle y storage classes", 90),
        ("Políticas bucket y presigned URLs", 90),
        ("Static website hosting", 90),
        ("S3 para backends: uploads y eventos", 120),
    ]),
    ("05-rds", "RDS", [
        ("RDS overview y engines", 90),
        ("Multi-AZ y read replicas", 90),
        ("Backups, snapshots y PITR", 90),
        ("RDS Proxy y Parameter Groups", 90),
        ("NestJS + RDS PostgreSQL", 120),
    ]),
    ("06-dynamodb", "DynamoDB", [
        ("Tablas, items y tipos de datos", 90),
        ("Partition key, sort key e índices", 90),
        ("Capacity modes: on-demand vs provisioned", 90),
        ("DynamoDB Streams y TTL", 90),
        ("SDK v3 y patrones single-table", 120),
    ]),
    ("07-vpc", "VPC", [
        ("VPC, subnets y CIDR", 90),
        ("Internet Gateway y NAT Gateway", 90),
        ("Security Groups vs NACLs", 90),
        ("VPC Endpoints y PrivateLink", 90),
        ("Peering y Transit Gateway intro", 90),
        ("Arquitectura 3-tier en VPC", 120),
        ("Lab VPC completa", 120),
    ]),
    ("08-lambda", "Lambda", [
        ("Funciones, runtimes y handlers", 90),
        ("Triggers y event sources", 90),
        ("Variables de entorno y layers", 90),
        ("Concurrencia, DLQ y retry", 90),
        ("Lambda con TypeScript y NestJS", 120),
        ("Patrones: sync vs async invocation", 90),
        ("Lab Lambda producción", 120),
    ]),
    ("09-api-gateway", "API Gateway", [
        ("REST API vs HTTP API", 90),
        ("Integraciones Lambda y HTTP", 90),
        ("Authorizers: IAM, Lambda, Cognito", 120),
        ("Stages, deployments y throttling", 90),
        ("API Gateway + Lambda completo", 120),
    ]),
    ("10-sqs", "SQS", [
        ("Standard vs FIFO queues", 90),
        ("Producers, consumers y visibility timeout", 90),
        ("DLQ y poison messages", 90),
        ("Patrones con Lambda y SQS", 120),
    ]),
    ("11-sns", "SNS", [
        ("Topics, subscriptions y fan-out", 90),
        ("SNS + SQS pattern", 90),
        ("SMS, email y mobile push", 60),
    ]),
    ("12-eventbridge", "EventBridge", [
        ("Event bus y rules", 90),
        ("Scheduled events y cron", 90),
        ("Event patterns y filtros", 90),
        ("Arquitectura event-driven", 120),
    ]),
    ("13-step-functions", "Step Functions", [
        ("State machines y estados", 90),
        ("Standard vs Express workflows", 90),
        ("Integraciones con Lambda y SQS", 90),
        ("Orquestación de workflows reales", 120),
    ]),
    ("14-secrets-manager", "Secrets Manager", [
        ("Secrets vs SSM Parameter Store", 90),
        ("Rotación automática", 90),
        ("Integración con Lambda y RDS", 90),
    ]),
    ("15-cloudwatch", "CloudWatch", [
        ("Métricas, logs y dashboards", 90),
        ("Alarmas y SNS actions", 90),
        ("Log Insights y métricas custom", 90),
        ("Observabilidad de aplicaciones", 120),
    ]),
    ("16-cloudtrail", "CloudTrail", [
        ("Audit logs y trail configuration", 90),
        ("Event history y Lake", 90),
        ("Seguridad y compliance", 60),
    ]),
    ("17-ecr", "ECR", [
        ("Repositorios y lifecycle policies", 90),
        ("Push/pull imágenes Docker", 90),
        ("Scanning y mejores prácticas", 60),
    ]),
    ("18-ecs", "ECS", [
        ("Clusters, tasks y services", 90),
        ("Task definitions y networking", 90),
        ("ECS con ALB y auto scaling", 120),
        ("NestJS en ECS", 120),
        ("Lab microservicios ECS", 120),
    ]),
    ("19-fargate", "Fargate", [
        ("Fargate vs EC2 launch type", 90),
        ("Task sizing y networking", 90),
        ("Fargate + ECR deploy", 120),
        ("Costos y cuándo usar Fargate", 60),
    ]),
    ("20-cloudformation", "CloudFormation", [
        ("Templates YAML/JSON", 90),
        ("Stacks, changesets y drift", 90),
        ("Parameters, outputs y mappings", 90),
        ("Nested stacks y modules", 90),
        ("Lab CloudFormation completo", 120),
    ]),
    ("21-cdk", "CDK", [
        ("CDK overview y constructs", 90),
        ("Stacks con TypeScript", 90),
        ("L2 constructs: Lambda, API GW", 120),
        ("L3 patterns y assets", 90),
        ("CDK para NestJS backend", 120),
        ("Testing CDK y CI", 90),
        ("Lab despliegue CDK completo", 120),
    ]),
    ("22-ci-cd", "CI/CD", [
        ("CodeCommit, CodeBuild, CodePipeline", 90),
        ("GitHub Actions + AWS deploy", 120),
        ("CodeDeploy y blue/green", 90),
        ("SAM y Elastic Beanstalk intro", 90),
        ("Pipeline completo end-to-end", 120),
    ]),
    ("23-certification-prep", "Certification Prep", [
        ("Repaso dominio Development", 120),
        ("Repaso dominio Security", 120),
        ("Repaso dominio Deployment", 120),
        ("Repaso dominio Troubleshooting", 120),
        ("Simulacro 1 (65 preguntas)", 130),
        ("Análisis simulacro 1", 90),
        ("Simulacro 2 (65 preguntas)", 130),
        ("Análisis simulacro 2", 90),
        ("Repaso trampas y comparaciones", 90),
        ("Día antes del examen", 60),
    ]),
]

DAY_TEMPLATE = """# Día {global_day:03d} — {title}

| Campo | Valor |
|-------|-------|
| Módulo | {module_name} |
| Semana | {week} |
| Mes | {month} |
| Duración | {duration} minutos |
| Nivel | {level} |

## Objetivo

Al completar este día serás capaz de aplicar los conceptos de **{title}** en escenarios reales de desarrollo backend en AWS.

## Conceptos

- Ver teoría del módulo en [README del módulo](../README.md)
- Conceptos específicos del día: {title}

## Teoría

> 📖 Contenido detallado: consulta el README del módulo y los laboratorios asociados.
> Los días 1–8 incluyen teoría completa; amplía con documentación AWS según el checklist.

### Puntos clave

1. Relaciona este tema con tu experiencia en NestJS/TypeScript
2. Identifica el servicio AWS equivalente a lo que ya usas on-premise o en K8s
3. Anota límites, precios y trampas de examen en tu cuaderno

## Caso empresarial

**Empresa**: TechFlow SaaS — plataforma B2B con APIs NestJS  
**Problema**: Necesitan adoptar AWS manteniendo prácticas de seguridad y costos controlados  
**Restricciones**: Free Tier donde sea posible, datos en `eu-west-1`, sin credenciales en código

## Ejemplo real

Empresas como Stripe, Netflix y Airbnb usan los servicios de este módulo para escalar APIs y reducir operaciones de infraestructura.

## Laboratorio guiado

**Objetivo**: Implementar {title} en consola AWS  
**Duración estimada**: {lab_duration} min

1. Revisa el laboratorio del módulo en `laboratorios/`
2. Sigue los pasos de consola
3. Documenta con capturas
4. Verifica según tabla del lab

## Laboratorio individual

**Reto**: Replica el laboratorio guiado sin mirar los pasos; luego implementa la variante IaC.

**Criterios de éxito**:
- [ ] Recurso creado y verificado
- [ ] Seguridad: least privilege aplicado
- [ ] Limpieza de recursos completada
- [ ] (Opcional) Versión IaC funcionando

## Preguntas tipo examen

1. En el contexto de {module_short}, ¿cuál es la práctica recomendada por AWS para aplicaciones backend?
   - A) Usar root account en producción
   - B) Credenciales hardcodeadas en el repositorio
   - C) Roles IAM con least privilege
   - D) Security group con todo el tráfico abierto

2. ¿Qué pilar del Well-Architected Framework se relaciona más con el coste de este servicio?
   - A) Security
   - B) Cost Optimization
   - C) Sustainability
   - D) Operational Excellence

3. Para un desarrollador Associate, ¿qué diferencia es crítica en este módulo?
   - A) Solo la consola vs CLI
   - B) Límites del servicio, integraciones y modelo de permisos
   - C) Solo el precio por hora
   - D) El color del icono en la consola

<details>
<summary>Respuestas</summary>

1. **C** — Roles IAM con least privilege es la práctica correcta; nunca root ni credenciales en código.
2. **B** — Cost Optimization cubre right-sizing, Free Tier y limpieza de recursos.
3. **B** — El examen evalúa integraciones, límites y permisos, no detalles superficiales.

</details>

## Checklist

- [ ] Leí y entendí la teoría del día
- [ ] Completé el laboratorio guiado
- [ ] Completé el laboratorio individual
- [ ] Respondí las preguntas tipo examen
- [ ] Limpié recursos AWS (si aplica)
- [ ] Anoté dudas para repaso

## Recursos adicionales

- [AWS Documentation](https://docs.aws.amazon.com/)
- [AWS Skill Builder — Developer Associate](https://skillbuilder.aws/)

## Siguiente día

→ Continúa con el siguiente archivo en `dias/` o el siguiente módulo según el [calendario](../../00-roadmap/calendario-completo.md).
"""

MODULE_README = """# Módulo {num:02d} — {name}

## Descripción

{description}

## Objetivos del módulo

{objectives}

## Días de estudio

| Día global | Archivo | Tema | Duración |
|------------|---------|------|----------|
{day_table}

## Laboratorios

| Lab | Archivo | Descripción |
|-----|---------|-------------|
| 1 | `laboratorios/lab-01.md` | Laboratorio principal del módulo |

## Certificación

- [Resumen para examen](./certificacion/resumen-examen.md)
- [Flashcards](./certificacion/flashcards.md)
- [Simulacro](./certificacion/simulacro.md)

## Proyecto de portafolio relacionado

{portfolio}

## Prerrequisitos

{prereq}

## Siguiente módulo

→ [{next_module}](../{next_dir}/README.md)
"""

MODULE_META = {
    "00-roadmap": ("Roadmap y configuración inicial", "Planificar tu camino hacia la certificación.", "—", "Ninguno"),
    "01-cloud-fundamentals": ("Fundamentos de cloud AWS", "Comprender el modelo cloud y servicios base.", "—", "Cuenta AWS"),
    "02-iam": ("Identity and Access Management", "Seguridad e identidad en AWS.", "Proyecto 1 (S3 static)", "01-cloud-fundamentals"),
    "03-ec2": ("Elastic Compute Cloud", "Compute virtual tradicional.", "Proyecto 2 (API en EC2)", "02-iam"),
    "04-s3": ("Simple Storage Service", "Almacenamiento objeto escalable.", "Proyecto 1", "02-iam"),
    "05-rds": ("Relational Database Service", "Bases de datos gestionadas.", "Proyecto 3 (API + RDS)", "03-ec2, 07-vpc"),
    "06-dynamodb": ("DynamoDB", "NoSQL serverless.", "Proyecto 4 (Serverless API)", "02-iam"),
    "07-vpc": ("Virtual Private Cloud", "Redes aisladas en AWS.", "—", "01-cloud-fundamentals"),
    "08-lambda": ("AWS Lambda", "Compute serverless.", "Proyecto 4", "02-iam, 07-vpc"),
    "09-api-gateway": ("API Gateway", "APIs gestionadas.", "Proyecto 4", "08-lambda"),
    "10-sqs": ("Simple Queue Service", "Colas de mensajes.", "Proyecto 5", "08-lambda"),
    "11-sns": ("Simple Notification Service", "Notificaciones y fan-out.", "Proyecto 6", "10-sqs"),
    "12-eventbridge": ("Amazon EventBridge", "Bus de eventos.", "Proyecto 6", "11-sns"),
    "13-step-functions": ("AWS Step Functions", "Orquestación de workflows.", "Proyecto 6", "08-lambda, 12-eventbridge"),
    "14-secrets-manager": ("Secrets Manager", "Gestión de secretos.", "Proyecto 9", "02-iam"),
    "15-cloudwatch": ("Amazon CloudWatch", "Observabilidad.", "—", "08-lambda"),
    "16-cloudtrail": ("AWS CloudTrail", "Auditoría de API.", "—", "02-iam"),
    "17-ecr": ("Elastic Container Registry", "Registro Docker.", "Proyecto 7", "Docker"),
    "18-ecs": ("Elastic Container Service", "Orquestación contenedores.", "Proyecto 7", "17-ecr, 07-vpc"),
    "19-fargate": ("AWS Fargate", "Contenedores serverless.", "Proyecto 7", "18-ecs"),
    "20-cloudformation": ("AWS CloudFormation", "IaC declarativo.", "Proyecto 8", "Todos anteriores"),
    "21-cdk": ("AWS CDK", "IaC con TypeScript.", "Proyecto 8", "20-cloudformation"),
    "22-ci-cd": ("CI/CD en AWS", "Pipelines de despliegue.", "Proyecto 8", "21-cdk"),
    "23-certification-prep": ("Preparación certificación", "Simulacros y repaso final.", "—", "Todos módulos"),
    "24-portfolio-projects": ("Proyectos portafolio", "9 proyectos reales.", "Todos", "Módulos según proyecto"),
    "25-content-creation": ("Creación de contenido", "Artículos, posts, videos.", "—", "Semanal"),
}


def week_and_month(global_day: int) -> tuple[int, int]:
    week = (global_day - 1) // 5 + 1
    month = (global_day - 1) // 20 + 1
    return week, month


def level_for_module(module_dir: str) -> str:
    if module_dir in ("00-roadmap", "01-cloud-fundamentals", "02-iam"):
        return "Fundamentos"
    if module_dir in ("23-certification-prep"):
        return "Certificación"
    if module_dir in ("21-cdk", "22-ci-cd", "18-ecs"):
        return "Avanzado"
    return "Intermedio"


def main():
    global_day = 0
    module_dirs = [m[0] for m in CURRICULUM]

    for idx, (module_dir, module_name, days) in enumerate(CURRICULUM):
        module_path = BASE / module_dir
        dias_path = module_path / "dias"
        lab_path = module_path / "laboratorios"
        cert_path = module_path / "certificacion"

        for p in [dias_path, lab_path, cert_path]:
            p.mkdir(parents=True, exist_ok=True)

        day_rows = []
        for i, (title, duration) in enumerate(days, 1):
            global_day += 1
            week, month = week_and_month(global_day)
            day_file = dias_path / f"dia-{global_day:03d}.md"

            if not day_file.exists() or global_day > 8:
                content = DAY_TEMPLATE.format(
                    global_day=global_day,
                    title=title,
                    module_name=module_name,
                    week=week,
                    month=month,
                    duration=duration,
                    level=level_for_module(module_dir),
                    module_short=module_name,
                    lab_duration=min(duration, 90),
                )
                if global_day > 8:
                    day_file.write_text(content, encoding="utf-8")

            day_rows.append(
                f"| {global_day} | [dia-{global_day:03d}.md](./dias/dia-{global_day:03d}.md) | {title} | {duration} min |"
            )

        meta = MODULE_META.get(module_dir, ("", "", "—", ""))
        next_dir = module_dirs[idx + 1] if idx + 1 < len(module_dirs) else None
        next_name = CURRICULUM[idx + 1][1] if idx + 1 < len(CURRICULUM) else "Fin del programa"

        objectives = "\n".join(f"- {d[0]}" for d in days[:5])
        if len(days) > 5:
            objectives += f"\n- ... y {len(days) - 5} temas más"

        readme = MODULE_README.format(
            num=int(module_dir.split("-")[0]),
            name=module_name,
            description=meta[0],
            objectives=objectives,
            day_table="\n".join(day_rows),
            portfolio=meta[2],
            prereq=meta[3],
            next_module=next_name,
            next_dir=next_dir or "README",
        )
        (module_path / "README.md").write_text(readme, encoding="utf-8")

        # Lab placeholder
        lab_file = lab_path / "lab-01.md"
        if not lab_file.exists():
            lab_file.write_text(
                f"# Lab 01 — {module_name}\n\n"
                f"Ver plantilla en `../../templates/plantilla-laboratorio.md`.\n\n"
                f"Implementar laboratorio principal de {module_name}: consola + IaC.\n",
                encoding="utf-8",
            )

        # Cert files placeholder
        for cert_name in ["resumen-examen.md", "flashcards.md", "simulacro.md"]:
            cert_file = cert_path / cert_name
            if not cert_file.exists():
                cert_file.write_text(
                    f"# {cert_name.replace('.md', '').replace('-', ' ').title()} — {module_name}\n\n"
                    f"Contenido en desarrollo. Ver `../../templates/plantilla-certificacion.md`.\n",
                    encoding="utf-8",
                )

    print(f"Generados {global_day} días en {len(CURRICULUM)} módulos.")


if __name__ == "__main__":
    main()

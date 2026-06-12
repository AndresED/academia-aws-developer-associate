# Semana 01 — Contenido para publicar

**Módulos cubiertos**: 00-roadmap, 01-cloud-fundamentals (inicio)  
**Conceptos principales**: Developer Associate exam, Well-Architected, Shared Responsibility, AWS setup

---

## Artículo Medium

**Título**: De Backend NestJS a AWS Developer Associate: el mapa que nadie te da en el bootcamp

**Subtítulo**: Cómo un desarrollador TypeScript puede certificarse en AWS sin empezar desde cero en programación.

### Introducción

Si ya desarrollas APIs con NestJS, Docker y Kubernetes, no estás empezando de cero al preparar AWS Developer Associate. Estás traduciendo skills que ya tienes a servicios gestionados. La diferencia: en AWS el examen no pregunta "¿qué es una API?" sino "¿qué servicio usar, cómo securizarlo y cómo desplegarlo con IaC?".

### Lo que el examen realmente evalúa

El DVA-C02 tiene cuatro dominios: Development (32%), Security (26%), Deployment (24%) y Troubleshooting (18%). No es Solutions Architect. El foco es código, SDK, Lambda, DynamoDB, CI/CD — tu día a día como backend.

### Well-Architected para desarrolladores

Los seis pilares no son solo para arquitectos. Como developer, Operational Excellence significa logs y alarmas en tu Lambda. Security significa IAM roles, no access keys en el repo. Cost Optimization significa elegir Lambda vs EC2 con datos, no intuición.

### Tu stack vs AWS

| Ya sabes | En AWS |
|----------|--------|
| NestJS en K8s | ECS Fargate o Lambda |
| PostgreSQL | RDS |
| Redis queue | SQS |
| GitHub Actions | CodePipeline |

### Conclusión y CTA

La certificación valida que puedes construir en AWS, no solo leer documentación. Mi plan: 6 meses, 90 minutos diarios, laboratorios en consola primero y CDK después. Si estás en el mismo camino, comparte qué servicio te genera más curiosidad.

**Tags**: AWS, Cloud Computing, Developer Associate, NestJS, Backend

---

## Publicación LinkedIn

```
🚀 Empecé mi camino hacia AWS Certified Developer Associate.

Como backend con NestJS y TypeScript, descubrí que no empiezo de cero:
ya sé APIs, contenedores y CI. Lo nuevo es el mapa de servicios AWS.

Esta semana cubrí:

✅ Estructura del examen DVA-C02 (720+ para aprobar)
✅ Well-Architected Framework aplicado a developers
✅ Setup seguro: MFA, IAM admin, billing alerts
✅ AWS CLI + primer contacto con S3

💡 Insight clave: el examen no es "memorizar servicios" —
es elegir el servicio correcto, securizarlo y desplegarlo con IaC.

¿Qué servicio AWS usas más en backend? Lambda, ECS o EC2?

#AWS #CloudComputing #Developer #NestJS #Backend #Certification
```

---

## Hilo X

```
Tweet 1/7 🧵
Acabo de arrancar AWS Developer Associate como backend NestJS.

Lo que nadie te cuenta al empezar:

Tweet 2/7
El examen DVA-C02 pesa 32% en "Development with AWS Services".
No es arquitectura pura — es Lambda, API GW, DynamoDB, SDK.

Tweet 3/7
Shared Responsibility Model:
AWS = hypervisor, hardware, servicios gestionados.
Tú = datos, IAM, código, Security Groups.
En Lambda, AWS parchea el runtime. En EC2, tú el OS.

Tweet 4/7
Trampa de examen: IAM es GLOBAL. EC2 y RDS son REGIONALES.
CloudFront usa EDGE LOCATIONS, no AZs.

Tweet 5/7
Setup día 1 obligatorio:
• MFA en root (solo emergencias)
• IAM admin con MFA
• Billing alert $10
• NUNCA access keys en Git

Tweet 6/7
Free Tier no es infinito. NAT Gateway ~$32/mes si lo dejas on.
Lambda 1M requests/mes = always free tier.

Tweet 7/7
Si preparas el examen, guarda este hilo.
Próximo: IAM deep dive — donde muchos suspenden.

¿Lambda o ECS para tu API? 👇
```

---

## Guion para video

**Duración**: 10 minutos  
**Título YouTube**: AWS Developer Associate para backends NestJS — Semana 1 | Roadmap completo

### Hook (0:00–0:30)
"Si desarrollas APIs con NestJS y quieres certificarte en AWS, esta semana te ahorra meses de estudio perdido."

### Contexto (0:30–1:30)
- Para quién: backend senior, TypeScript, sin AWS sólido
- Qué cubrimos: examen, setup, fundamentos cloud

### Parte 1 — El examen (1:30–3:30)
- DVA-C02, 65 preguntas, 720 mínimo
- 4 dominios con porcentajes
- Demo: Skill Builder exam outline

### Parte 2 — Setup seguro (3:30–6:00)
- Pantalla: MFA root, IAM user, billing alert
- CLI: `aws sts get-caller-identity`
- Error común: root en día a día

### Parte 3 — Fundamentos (6:00–8:30)
- Shared Responsibility diagram
- Region vs AZ vs Edge
- EC2 vs Lambda vs S3 en 2 minutos

### Cierre (8:30–10:00)
- Resumen 3 bullets
- CTA: academia en GitHub, comentar próximo tema
- Exam tip: IAM global, NAT Gateway costoso

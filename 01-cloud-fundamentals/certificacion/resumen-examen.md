# Certificación — Cloud Fundamentals

## Resumen para examen

### Conceptos clave

1. **Shared Responsibility Model**: AWS = cloud; cliente = data, config, app
2. **Region vs AZ vs Edge**: regional services vs global (IAM, CloudFront)
3. **Compute tiers**: EC2 (IaaS), Lambda (serverless), ECS/Fargate (containers)
4. **Storage**: S3 objeto, EBS bloque EC2, EFS NFS
5. **Pricing**: On-Demand, Reserved, Spot; Lambda pay-per-use
6. **Free Tier**: 12 months vs Always Free
7. **Well-Architected**: 6 pilares

### Números importantes

| Concepto | Valor |
|----------|-------|
| Pilares Well-Architected | 6 |
| Puntuación mínima examen | 720 |
| Preguntas examen | 65 |
| Duración examen | 130 min |

## Flashcards

| Pregunta | Respuesta |
|----------|-----------|
| ¿Quién parchea OS en Lambda? | AWS |
| ¿Quién configura SG en EC2? | Cliente |
| ¿IAM es global o regional? | Global |
| ¿EC2 es global o regional? | Regional |
| ¿Más barato para batch interrumpible? | Spot Instances |
| ¿CDN de AWS? | CloudFront (edge locations) |

## Preguntas de examen

### Pregunta 1
¿Cuál describe mejor el modelo de responsabilidad compartida?
- A) AWS responsable de todo
- B) Cliente responsable de todo
- C) AWS seguridad OF cloud; cliente seguridad IN cloud
- D) Solo aplica a EC2

**Respuesta**: C

### Pregunta 2
¿Qué servicio es global?
- A) RDS
- B) EBS
- C) IAM
- D) Lambda

**Respuesta**: C — IAM es global.

### Pregunta 3
Para minimizar costo de compute variable con picos:
- A) Reserved Instances 3 años
- B) Lambda on-demand
- C) Dedicated Host
- D) On-Demand EC2 máximo tamaño

**Respuesta**: B — Lambda escala a cero y cobra por uso.

## Trampas frecuentes

1. **S3 bucket name** es globalmente único pero bucket está en una región
2. **Edge locations** ≠ AZ ≠ Regions
3. **EBS** cobra provisioned capacity, no solo usado
4. **NAT Gateway** costoso — no confundir con Internet Gateway (gratis, solo attachment)

## Comparaciones importantes

| Aspecto | EC2 | Lambda |
|---------|-----|--------|
| Modelo | IaaS | Serverless |
| Scaling | Manual/ASG | Automático |
| Idle cost | Sí | No |
| Cold start | No | Sí |
| Cuándo elegir | Control total, long-running | Event-driven, variable traffic |

| Aspecto | S3 | EBS |
|---------|----|----|
| Tipo | Objeto | Bloque |
| Attach a EC2 | No (API) | Sí |
| Uso | Files, static, backup | OS disk |

## Simulacro

1. ¿Pilar Well-Architected para least privilege? → Security
2. ¿Servicio para CDN? → CloudFront
3. ¿Pricing batch tolerante fallos? → Spot
4. ¿CLI filter JSON? → --query JMESPath
5. ¿Región EU para GDPR? → eu-west-1, eu-central-1, etc.

<details>
<summary>Respuestas simulacro</summary>

1. Security
2. CloudFront
3. Spot Instances
4. --query
5. Cualquier región EU según requisito legal específico

</details>

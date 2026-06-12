# Simulacro 01 — 65 preguntas (muestra representativa)

**Duración**: 130 minutos  
**Instrucciones**: Responde sin mirar respuestas. Luego usa `Modo examen` en Cursor para corrección detallada.

Este archivo incluye **15 preguntas muestra**. Para simulacro completo, combina con preguntas de cada módulo `certificacion/simulacro.md` o Skill Builder.

---

## Preguntas (muestra 1–15)

### 1
Una Lambda function necesita leer de S3 y escribir en DynamoDB. ¿Cómo debe obtener permisos?
- A) Access keys en variables de entorno
- B) IAM role attached to Lambda execution role
- C) Root user credentials
- D) Bucket policy only

### 2
¿Qué SQS feature garantiza orden y exactly-once processing?
- A) Standard queue
- B) FIFO queue
- C) DLQ
- D) Visibility timeout

### 3
API Gateway REST API vs HTTP API — ¿cuál suele ser más barato y simple?
- A) REST API siempre
- B) HTTP API
- C) Ambos igual
- D) Solo Private API

### 4
DynamoDB GSI vs LSI — ¿cuál puede tener partition key diferente a la tabla?
- A) LSI
- B) GSI
- C) Ambos
- D) Ninguno

### 5
¿Qué servicio audita llamadas API a servicios AWS?
- A) CloudWatch
- B) CloudTrail
- C) X-Ray
- D) Config

### 6
CloudFormation drift detection — ¿qué detecta?
- A) Cambios manuales fuera del template
- B) Errores de sintaxis YAML
- C) Costos del stack
- D) Logs de Lambda

### 7
Lambda async invocation failure — ¿qué opciones de retry?
- A) Solo sync retry
- B) Retry policy + DLQ
- C) Solo CloudWatch alarm
- D) No hay retry

### 8
S3 presigned URL — ¿quién genera?
- A) CloudFront
- B) Cliente con credenciales IAM que tienen s3:GetObject
- C) Cualquier usuario anónimo
- D) Route 53

### 9
ECS Fargate vs EC2 launch type — ¿quién gestiona los servers en Fargate?
- A) Cliente
- B) AWS
- C) Kubernetes
- D) Docker Hub

### 10
KMS envelope encryption — ¿qué encripta la data key?
- A) Data key encripta master key
- B) Master key encripta data key; data key encripta data
- C) Solo IAM
- D) S3 encripta KMS

### 11
CodeDeploy blue/green — beneficio principal?
- A) Menor costo
- B) Deploy con rollback rápido
- C) Sin ALB
- D) Solo Lambda

### 12
X-Ray vs CloudWatch Logs — diferencia?
- A) Igual
- B) X-Ray tracing distribuido; Logs texto/métricas
- C) X-Ray solo EC2
- D) Logs solo Lambda

### 13
VPC Endpoint para S3 — beneficio?
- A) Acceso S3 sin salir a internet/NAT
- B) Bucket público
- C) Menor latencia global
- D) Encryption automática

### 14
Cognito User Pool vs Identity Pool — User Pool para?
- A) Acceso AWS resources con IAM roles
- B) Autenticación de usuarios (sign-up/sign-in)
- C) Solo SAML enterprise
- D) API keys

### 15
Developer exam — dominio con mayor peso?
- A) Security 50%
- B) Development with AWS Services ~32%
- C) Migration 40%
- D) Networking 30%

---

## Respuestas rápidas (auto-evaluación)

| # | Respuesta |
|---|-----------|
| 1 | B |
| 2 | B |
| 3 | B |
| 4 | B |
| 5 | B |
| 6 | A |
| 7 | B |
| 8 | B |
| 9 | B |
| 10 | B |
| 11 | B |
| 12 | B |
| 13 | A |
| 14 | B |
| 15 | B |

**Scoring muestra**: 15/15 = continúa simulacro completo. <12/15 = repasa módulos marcados.

Para simulacro completo de 65: repite 4 rondas de 15 + módulos certificación.

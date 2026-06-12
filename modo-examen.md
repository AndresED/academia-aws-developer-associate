# Modo Examen — AWS Certified Developer Associate

## Cómo activar

Escribe en Cursor:

```
Modo examen
```

O con tema específico:

```
Modo examen — Lambda y API Gateway (5 preguntas)
```

## Cómo responder

Responde con el formato:

```
1. A
2. B
...
```

O explica tu razonamiento si prefieres modo estudio.

## Cómo recibir corrección

Después de responder, escribe:

```
Corrige mis respuestas del modo examen
```

Cursor evaluará cada respuesta con:
- ✅ o ❌
- Explicación de la opción correcta
- Por qué las otras opciones son incorrectas
- Concepto clave para repasar

## Formato de preguntas

Las preguntas simulan el examen real:

- **Tipo**: opción múltiple (1 o más respuestas correctas)
- **Dificultad**: Associate level
- **Dominios del examen**:
  1. Development with AWS Services (32%)
  2. Security (26%)
  3. Deployment (24%)
  4. Troubleshooting and Optimization (18%)

## Dominios y servicios cubiertos

| Dominio | Servicios principales |
|---------|----------------------|
| Development | Lambda, API Gateway, DynamoDB, S3, SDK, Cognito |
| Security | IAM, KMS, Secrets Manager, Cognito, encryption |
| Deployment | CloudFormation, CDK, CodeDeploy, Elastic Beanstalk, SAM |
| Troubleshooting | CloudWatch, X-Ray, CloudTrail, logs |

## Modos de práctica

| Comando | Descripción |
|---------|-------------|
| `Modo examen` | 5 preguntas aleatorias |
| `Modo examen — simulacro 65` | Simulacro completo (65 preguntas, 130 min) |
| `Modo examen — dominio Security` | Solo dominio seguridad |
| `Modo examen — trampas IAM` | Preguntas sobre trampas frecuentes |
| `Modo examen — escenario` | Pregunta larga tipo caso real |

## Trampas frecuentes del examen

1. **IAM**: política vs role vs user vs group — ¿quién asume el role?
2. **S3**: permisos bucket vs object; Block Public Access vs bucket policy
3. **Lambda**: timeout vs async invocation; DLQ vs retry
4. **DynamoDB**: partition key vs sort key; GSI vs LSI; eventual vs strong consistency
5. **API Gateway**: REST vs HTTP API; authorizer types
6. **SQS**: standard vs FIFO; visibility timeout vs retention
7. **CloudFormation**: drift detection; stack policies vs IAM
8. **KMS**: envelope encryption; key policies vs IAM policies

## Simulacros incluidos en la academia

| Ubicación | Contenido |
|-----------|-----------|
| `23-certification-prep/simulacros/` | Simulacros completos |
| Cada módulo `certificacion/simulacro.md` | Simulacro por tema |
| `23-certification-prep/flashcards.md` | Repaso rápido |

## Consejos para el día del examen

1. Lee **todas** las opciones antes de elegir
2. Busca palabras clave: "más cost-effective", "mínimo esfuerzo", "más seguro"
3. Elimina opciones obviamente incorrectas primero
4. Preguntas de "orden de pasos" — AWS suele penalizar saltos de seguridad
5. Tiempo: ~2 min por pregunta; marca dudas y revisa al final

## Puntuación del examen real

- 65 preguntas, 130 minutos
- Escala 100–1000; **mínimo 720** para aprobar
- Sin penalización por respuestas incorrectas

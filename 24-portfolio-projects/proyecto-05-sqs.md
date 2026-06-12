# Proyecto 5 — Sistema de colas con SQS

## Objetivo

Procesamiento async: API recibe pedido → SQS → Lambda consumer procesa → DynamoDB actualiza estado.

## Requisitos

- SQS Standard queue + DLQ
- Lambda producer (API) y consumer
- Visibility timeout configurado
- Idempotencia en consumer
- Métricas CloudWatch (ApproximateNumberOfMessages)

## Arquitectura

```
API Lambda → SQS Queue → Consumer Lambda → DynamoDB
                ↓ (failures)
              DLQ Queue
```

## Implementación

1. Crear main queue + DLQ con redrive policy
2. Producer: `SendMessage` tras validar request
3. Consumer: procesar, delete message on success
4. Alarm si DLQ > 0 messages

## Verificación

- [ ] Mensajes procesados end-to-end
- [ ] Mensaje inválido va a DLQ
- [ ] Re-procesar DLQ documentado

## Costos

~$0 Free Tier (1M SQS requests).

## Entregables

- Diagrama flujo async
- Código producer/consumer
- CloudWatch alarm screenshot

# Proyecto 6 — Arquitectura orientada a eventos

## Objetivo

Sistema event-driven con SNS fan-out, EventBridge rules, y múltiples consumidores Lambda.

## Requisitos

- EventBridge custom bus o default bus
- SNS topic para notificaciones email (opcional)
- EventBridge rule filtra por `source` y `detail-type`
- Step Functions opcional para workflow multi-paso
- CloudWatch logs correlacionados

## Arquitectura

```
Order API → EventBridge (OrderCreated)
              ├── Lambda: Inventory
              ├── Lambda: Notification (→ SNS)
              └── Lambda: Analytics
```

## Caso de negocio

E-commerce: al crear orden, actualizar stock, enviar email, registrar analytics — sin orquestador central frágil.

## Implementación

1. Definir event schema versionado
2. `PutEvents` desde API Lambda
3. 3 rules con patterns distintos
4. SNS subscription email para alertas admin

## Verificación

- [ ] Un evento dispara múltiples targets
- [ ] Event pattern filtra correctamente
- [ ] Schema documentado en README

## Costos

~$0–5/mes dev.

## Entregables

- Event schema JSON
- Diagrama event flow
- IaC completo

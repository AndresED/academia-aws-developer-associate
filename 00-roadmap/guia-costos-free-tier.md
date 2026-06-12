# Guía de costos y Free Tier

## Principios

1. **Siempre limpiar** recursos tras cada laboratorio
2. **Usar regiones** con Free Tier completo (`us-east-1` suele tener todo)
3. **Activar Billing Alerts** en día 2
4. **No dejar** EC2, RDS, NAT Gateway corriendo overnight sin necesidad

## Free Tier destacado (12 meses desde creación cuenta)

| Servicio | Free Tier típico |
|----------|------------------|
| EC2 | 750 h/mes t2.micro/t3.micro |
| S3 | 5 GB storage, 20k GET, 2k PUT |
| Lambda | 1M requests/mes, 400k GB-seg |
| API Gateway | 1M calls/mes (12 meses) |
| RDS | 750 h db.t2.micro, 20 GB |
| DynamoDB | 25 GB storage, 25 RCU/WCU |
| CloudWatch | 5 GB logs, 10 métricas custom |
| ECR | 500 MB/mes (12 meses) |

## Recursos costosos — usar con cuidado

| Recurso | Costo aprox. | Alternativa barata |
|---------|--------------|-------------------|
| NAT Gateway | ~$32/mes + data | VPC endpoints, salir por IGW en dev |
| RDS Multi-AZ | 2x instancia | Single-AZ en labs |
| ALB | ~$16/mes + LCU | Sin ALB en labs simples |
| Fargate | Por vCPU/memoria | Lambda o EC2 micro en dev |

## Billing alerts recomendados

```bash
# Crear alarm presupuesto $10 USD (consola Billing → Budgets)
# Email cuando forecast > 80% del presupuesto
```

## Costo estimado academia completa

| Escenario | Costo total 6 meses |
|-----------|---------------------|
| Disciplinado (limpia siempre) | $0–30 |
| Olvidos ocasionales | $30–80 |
| NAT/RDS siempre on | $100+ |

## Checklist antes de dormir

- [ ] EC2 instances stopped o terminated
- [ ] RDS deleted (si lab terminado)
- [ ] NAT Gateway deleted
- [ ] S3 buckets empty + deleted (si temporal)
- [ ] Lambda no crítico — OK dejar (casi gratis)

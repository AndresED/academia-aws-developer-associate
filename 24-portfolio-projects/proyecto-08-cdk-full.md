# Proyecto 8 — Sistema completo desplegado con CDK

## Objetivo

Monorepo con CDK que despliega stack completo: VPC, Lambda/API GW, DynamoDB, S3, CloudWatch, CI pipeline.

## Requisitos

- CDK app TypeScript multi-stack o nested stacks
- Environments: `dev`, `staging` (context)
- Tests CDK (`assertions`)
- GitHub Actions: lint → test → cdk deploy
- Outputs exportados (API URL, bucket name)

## Arquitectura

```
GitHub Actions → CDK Deploy
    → NetworkStack (VPC)
    → DataStack (DynamoDB, S3)
    → ApiStack (Lambda, API GW)
    → ObservabilityStack (alarms, dashboards)
```

## Implementación

```bash
npm run build
npx cdk synth
npx cdk deploy --all --context env=dev
```

## Verificación

- [ ] `cdk diff` sin sorpresas
- [ ] Pipeline verde en GitHub
- [ ] Destroy limpia todo: `cdk destroy --all`

## Costos

Variable; dev ~$10–30/mes. Destroy cuando no uses.

## Entregables

- Monorepo CDK completo
- README deploy
- Architecture decision records (ADR) breves

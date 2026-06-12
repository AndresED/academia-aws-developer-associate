# Proyecto 1 — Sitio estático en S3

## Objetivo

Desplegar un sitio web estático (landing + assets) en S3 con hosting web, opcional CloudFront, y políticas de seguridad correctas.

## Requisitos

- HTML/CSS/JS estático (o export de Angular)
- Bucket privado o público solo para website hosting
- HTTPS vía CloudFront (opcional en fase 1)
- IaC con CDK o CloudFormation (fase 2)

## Arquitectura

```
Usuario → CloudFront (HTTPS) → S3 (origin, OAI/OAC)
```

Sin CloudFront (fase 1):

```
Usuario → S3 Website Endpoint (HTTP)
```

## Implementación

### Fase 1 — Consola

1. Crear bucket con website hosting enabled
2. Subir `index.html`, `error.html`, assets
3. Configurar bucket policy para lectura pública solo en objects (o usar CloudFront OAC)
4. Probar URL website endpoint

### Fase 2 — CloudFront

1. Crear distribución con S3 origin
2. Default root object: `index.html`
3. Custom error responses para SPA (403 → index.html)
4. HTTPS con certificado default CloudFront

### Fase 3 — IaC (CDK)

```typescript
// Stack: StaticSiteStack
// - S3 bucket (block public, OAC)
// - CloudFront distribution
// - Deploy con BucketDeployment
```

## Verificación

- [ ] Sitio accesible vía URL
- [ ] HTTPS activo (si CloudFront)
- [ ] No hay bucket público innecesario
- [ ] IaC despliega sin cambios manuales

## Costos

~$0–1/mes con Free Tier y tráfico bajo.

## Entregables

- README con arquitectura
- Screenshots
- URL del sitio (o screenshot si privado)
- Código IaC

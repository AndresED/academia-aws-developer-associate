# Lab 01 — Setup seguro de cuenta AWS

| Campo | Valor |
|-------|-------|
| Módulo | 00-roadmap |
| Dificultad | Básico |
| Duración | 90 minutos |
| Costo estimado | $0 |

## Contexto empresarial

Cualquier empresa que migra a AWS debe establecer una **cuenta segura** antes del primer deploy. Sin MFA, billing alerts y usuarios IAM, un error puede comprometer la cuenta o generar costos inesperados.

## Requerimientos

### Funcionales
- RF1: Cuenta AWS operativa
- RF2: IAM admin user con MFA
- RF3: AWS CLI configurada con perfil `dev`
- RF4: Billing alert a $10 USD

### No funcionales
- Seguridad: MFA obligatorio, sin access keys en repositorio
- Costo: $0 si solo configuración

## Arquitectura

```
┌─────────────────────────────────────────┐
│           Cuenta AWS                    │
│  ┌─────────┐    ┌──────────────────┐   │
│  │ Root    │    │ IAM User admin-dev│   │
│  │ + MFA   │    │ + MFA + AdminAccess│  │
│  └─────────┘    └──────────────────┘   │
│         │              │              │
│         └──────┬───────┘              │
│                ▼                       │
│         AWS CLI (perfil dev)           │
│         Billing Alerts                 │
└─────────────────────────────────────────┘
```

## Costos estimados

| Recurso | Costo |
|---------|-------|
| IAM, MFA | $0 |
| Billing alerts | $0 (primeras alertas) |
| **Total** | **$0** |

## Implementación

### Parte 1 — Consola AWS

#### Paso 1: Crear cuenta (si no existe)
1. Ir a [aws.amazon.com](https://aws.amazon.com)
2. Crear cuenta con email y contraseña fuerte
3. Verificar identidad y método de pago (requerido, no cobra sin uso)

#### Paso 2: MFA en root
1. IAM → Dashboard → "Add MFA for root user"
2. Usar app (Google Authenticator, Authy)
3. Guardar códigos de recuperación en lugar seguro (no en Git)

#### Paso 3: Crear IAM admin user
1. IAM → Users → Create user: `admin-dev`
2. Attach policy: `AdministratorAccess` (solo para cuenta de aprendizaje)
3. Habilitar MFA en este usuario
4. Crear access key solo si necesitas CLI (Console access también)

#### Paso 4: Billing alert
1. Billing → Budgets → Create budget
2. Template: Monthly cost budget
3. Amount: $10 USD
4. Alert: 80% actual, 100% forecast
5. Email de notificación

#### Paso 5: Activar alertas Free Tier
1. Billing → Preferences
2. Marcar "Receive Free Tier Usage Alerts"
3. Marcar "Receive Billing Alerts"

### Parte 2 — AWS CLI

```bash
# Instalar AWS CLI v2 (Windows: instalador MSI)
aws --version

# Configurar perfil
aws configure --profile dev
# AWS Access Key ID: [tu key]
# AWS Secret Access Key: [tu secret]
# Default region: us-east-1  (o eu-west-1)
# Default output: json

# Verificar
aws sts get-caller-identity --profile dev

# Usar perfil por defecto en sesión
export AWS_PROFILE=dev   # Linux/Mac
# set AWS_PROFILE=dev      # Windows CMD
```

### Parte 3 — CDK (preparación)

```bash
npm install -g aws-cdk
cdk --version

# Bootstrap (crea recursos para CDK en la cuenta)
aws sts get-caller-identity --profile dev
# Anotar Account ID

cdk bootstrap aws://TU_ACCOUNT_ID/us-east-1 --profile dev
```

## Verificación

| # | Prueba | Resultado esperado |
|---|--------|-------------------|
| 1 | Login con admin-dev + MFA | Acceso a consola |
| 2 | `aws sts get-caller-identity` | Arn con admin-dev |
| 3 | Billing → Budgets | Budget $10 activo |
| 4 | Root sin access keys activas | Solo MFA |

```bash
aws iam list-users --profile dev
aws budgets describe-budgets --account-id TU_ACCOUNT_ID --profile dev
```

## Limpieza de recursos

Este lab no crea recursos de compute. Si hiciste CDK bootstrap:

- **No eliminar** el bucket S3 de CDK bootstrap hasta terminar módulo 21
- Costo del bucket vacío: centavos/mes

### Checklist
- [ ] No hay EC2/RDS/NAT creados accidentalmente
- [ ] Billing muestra $0 o mínimo

## Troubleshooting

| Problema | Causa | Solución |
|----------|-------|----------|
| CLI "Unable to locate credentials" | Perfil no configurado | `aws configure --profile dev` |
| MFA required en CLI | Política MFA | Usar IAM user con access key o SSO |
| No veo Billing | Cuenta nueva | Esperar 24h o usar root una vez |

## Extensión (opcional)

Configurar AWS IAM Identity Center para practicar SSO empresarial.

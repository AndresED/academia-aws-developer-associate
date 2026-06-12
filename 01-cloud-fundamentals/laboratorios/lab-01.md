# Lab 01 — Consola, CLI y primer bucket S3

| Campo | Valor |
|-------|-------|
| Módulo | 01-cloud-fundamentals |
| Dificultad | Básico |
| Duración | 90 minutos |
| Costo estimado | $0 (con limpieza) |

## Contexto empresarial

Antes de desplegar aplicaciones, el equipo debe validar acceso AWS desde múltiples interfaces y confirmar que pueden crear/eliminar recursos básicos de almacenamiento.

## Requerimientos

- RF1: Listar regiones disponibles vía CLI
- RF2: Crear bucket S3 con nombre único
- RF3: Subir y descargar archivo
- RF4: Eliminar recursos al finalizar

## Arquitectura

```
Developer → AWS CLI / CloudShell → S3 Bucket → Object (test.txt)
```

## Costos estimados

| Recurso | Costo |
|---------|-------|
| S3 < 5GB | Free Tier |
| Requests | Free Tier |
| **Total lab** | **$0** |

## Implementación

### Parte 1 — Consola

1. S3 → Create bucket
2. Nombre único: `academy-dev-UNIQUEID-us-east-1`
3. Region: `us-east-1`
4. Block all public access: **ON** (default seguro)
5. Upload `test.txt` con contenido "Hello Academy"
6. Verificar en Objects tab

### Parte 2 — CLI

```bash
export AWS_PROFILE=dev
export AWS_REGION=us-east-1
BUCKET="academy-dev-$(date +%s)-us-east-1"

# Crear bucket
aws s3 mb s3://$BUCKET

# Subir
echo "Hello Academy CLI" > test.txt
aws s3 cp test.txt s3://$BUCKET/

# Listar
aws s3 ls s3://$BUCKET/

# Descargar
aws s3 cp s3://$BUCKET/test.txt downloaded.txt
cat downloaded.txt

# Metadata
aws s3api head-object --bucket $BUCKET --key test.txt
```

### Parte 3 — CloudShell

1. Abrir CloudShell en consola
2. Repetir `aws s3 ls` y listar buckets
3. Comparar con CLI local

### Parte 4 — IaC preview (CloudFormation mínimo)

```yaml
# s3-bucket.yaml — para módulo 20
AWSTemplateFormatVersion: '2010-09-09'
Resources:
  AcademyBucket:
    Type: AWS::S3::Bucket
    Properties:
      BucketName: !Sub 'academy-cfn-${AWS::AccountId}'
```

## Verificación

| # | Prueba | Esperado |
|---|--------|----------|
| 1 | Consola muestra bucket | ✓ |
| 2 | `aws s3 ls` lista bucket | ✓ |
| 3 | downloaded.txt contenido correcto | ✓ |
| 4 | CloudShell acceso OK | ✓ |

## Limpieza de recursos

```bash
# Eliminar objetos primero
aws s3 rm s3://$BUCKET --recursive

# Eliminar bucket
aws s3 rb s3://$BUCKET

# Verificar
aws s3 ls | grep academy
```

Consola: eliminar bucket creado manualmente si aplica.

### Checklist
- [ ] Objetos eliminados
- [ ] Bucket eliminado
- [ ] Sin buckets `academy-*` huérfanos

## Troubleshooting

| Problema | Solución |
|----------|----------|
| BucketAlreadyExists | Nombre globalmente único; cambiar nombre |
| AccessDenied | Verificar IAM permissions s3:* |
| Could not connect | Verificar credenciales y región |

## Extensión

Habilitar versioning en bucket y subir 2 versiones del mismo key; listar versiones con `aws s3api list-object-versions`.

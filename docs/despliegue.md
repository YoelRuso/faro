# Despliegue de la web

La web de `web/` se guarda en un S3 privado y se sirve con CloudFront en `faro.joelmorera.dev`. La infraestructura está en [`infra/`](../infra) y se aplica a mano. La web se publica sola al llegar un cambio a `main`, si pasa las comprobaciones. El porqué está en la [decisión 0027](decisiones/0027-publicar-la-web-en-aws.md).

**Estado:** creada y publicada el 27 de diciembre de 2026. «La primera vez» queda como referencia por si hay que montarla de nuevo.

## La primera vez

Hace falta Terraform 1.16 o posterior y AWS CLI. La cuenta debe tener ya el bucket `joelmorera-dev-terraform` y GitHub como proveedor de identidad: los creó el portfolio.

1. Entra en la cuenta personal, no en la de AWS Academy:

   ```sh
   aws login --region eu-west-1
   aws sts get-caller-identity
   ```

2. Crea el certificado. Terraform enseña lo que va a hacer y pide confirmación:

   ```sh
   cd infra
   terraform init
   terraform apply -target=aws_acm_certificate.web
   terraform output certificate_records
   ```

3. En Cloudflare, crea el **CNAME** que muestra, con «Solo DNS». No lo borres después: AWS lo usa para renovar el certificado.
4. Crea todo lo demás:

   ```sh
   terraform apply
   terraform output
   ```

5. En GitHub, crea las tres variables con los valores de `github_variables`. No son secretas:

   ```sh
   gh variable set AWS_BUCKET --body "..."
   gh variable set AWS_DISTRIBUTION --body "..."
   gh variable set AWS_ROLE --body "..."
   ```

6. Lleva un cambio a `main`, o repite el último trabajo desde la pestaña Actions, y comprueba que la web se ve en la dirección de `domain_target`.
7. En Cloudflare, crea el **CNAME** `faro` con ese destino y «Solo DNS».

## Después

- **Cambiar la web:** basta con llevar el cambio a `main`.
- **Cambiar la infraestructura:** `terraform apply` desde `infra/`. GitHub Actions solo la valida.
- **Volver atrás:** `git revert` del commit y llevarlo a `main`.

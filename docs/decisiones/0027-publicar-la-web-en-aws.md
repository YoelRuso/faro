# 0027. Publicar la web en AWS

- Fecha: 2026-12-27
- Estado: aprobada. Escrita, falta crearla en AWS

## Contexto

El visor está terminado y necesita una dirección pública: `faro.joelmorera.dev`. Es una web estática de alrededor de 1 MB. El portfolio de Joel ya se sirve desde AWS, y otros proyectos suyos usan GitHub Pages.

## Decisión

- Infraestructura propia en `infra/`, con Terraform: un bucket privado de S3, CloudFront y un certificado.
- Se comparte con el portfolio el bucket del estado de Terraform, con otro archivo, y la conexión entre GitHub y AWS.
- Cada cambio en `main` pasa los tests y se publica solo. GitHub entra con un permiso temporal que solo sirve para esta web: no hay claves guardadas.
- Terraform se aplica a mano, y los dos registros del dominio se crean a mano en Cloudflare.
- La web enseña grabaciones. **El agente no se ejecuta en AWS**, y así hay que contarlo.

## Alternativas descartadas

- **Dentro de la infraestructura del portfolio:** menos piezas, pero Faro podría escribir en la web del portfolio.
- **GitHub Pages o Cloudflare Pages:** más rápido y también gratis. Joel prefiere mostrar cómo se construye la infraestructura.
- **Aplicar Terraform desde GitHub Actions:** haría falta un permiso sobre casi toda la cuenta.

## Consecuencias

- El coste añadido es casi cero: CloudFront incluye 1 TB y 10 millones de peticiones gratis al mes, a repartir con el portfolio.
- Se repiten unas 150 líneas de Terraform que ya tiene el portfolio.
- Si la cuenta de AWS se cierra, la web deja de funcionar.

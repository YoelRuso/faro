output "certificate_records" {
  description = "CNAME to create in Cloudflare to validate the certificate."
  value = {
    for option in aws_acm_certificate.web.domain_validation_options :
    option.domain_name => { name = option.resource_record_name, target = option.resource_record_value }
  }
}

output "domain_target" {
  description = "Target of the CNAME of faro.joelmorera.dev in Cloudflare."
  value       = aws_cloudfront_distribution.web.domain_name
}

output "github_variables" {
  description = "Variables of the repository in GitHub Actions."
  value = {
    AWS_ROLE         = aws_iam_role.publish.arn
    AWS_BUCKET       = aws_s3_bucket.web.id
    AWS_DISTRIBUTION = aws_cloudfront_distribution.web.id
  }
}

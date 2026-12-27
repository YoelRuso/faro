terraform {
  required_version = ">= 1.16"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.75"
    }
  }

  # The bucket is shared with the portfolio, and each project has its own file.
  backend "s3" {
    bucket       = "joelmorera-dev-terraform"
    key          = "faro.tfstate"
    region       = "eu-west-1"
    encrypt      = true
    use_lockfile = true
  }
}

provider "aws" {
  region = "eu-west-1"

  default_tags {
    tags = { project = "faro" }
  }
}

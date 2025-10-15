# IaC Guide

- `infrastructure/terraform/` contains example-only snippets for AWS (VPC, EKS, RDS). These are **example-only** and not required to run the local demo.
- `infrastructure/helm/` contains simple Helm charts or references to stable community charts.
- Local-first: use `infrastructure/docker-compose.yml` or `infrastructure/k8s/` manifests for kind.

TODO: add more production-ready Terraform modules, IAM policies, KMS/HSM notes (see roadmap).

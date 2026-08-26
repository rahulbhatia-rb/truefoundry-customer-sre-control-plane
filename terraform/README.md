# Terraform / Terragrunt Module Direction

Potential reusable components:

- VPC / subnets / routing / security groups
- EKS cluster and node/autoscaling controls
- workload IAM / IRSA
- RDS with backup/recovery defaults
- Prometheus/Grafana integration
- static-site S3/CloudFront path
- environment overlays via Terragrunt
- CI validation / plan / policy checks

This is an interface-design sketch, not a claim about TrueFoundry's internal module layout.

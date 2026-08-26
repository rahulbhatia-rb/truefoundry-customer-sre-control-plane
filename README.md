# TrueFoundry Customer SRE Control Plane

Independent proof-of-work inspired by TrueFoundry's SRE role.

The role combines infrastructure engineering, customer onboarding, platform adoption, compliance, and developer experience. This project models the production-readiness and customer-enablement contract I would want around that work.

It does **not** claim to represent TrueFoundry's private architecture.

## Core idea

```text
Customer workload / environment
        |
        v
Terraform / Terragrunt modules
        |
        +--> EKS / networking / autoscaling
        +--> RDS / storage
        +--> Prometheus / Grafana
        +--> static delivery
        |
        v
Readiness gate
        |
        +--> deployment safety
        +--> observability
        +--> security/compliance
        +--> multi-env controls
        +--> customer onboarding checks
        +--> adoption / runbook evidence
        |
        v
Production + customer handoff
```

## What the gate checks

### Terraform / Terragrunt
- reusable module boundary exists
- remote state configured
- plan required before apply
- environment separation
- drift detection
- version pinning
- rollback / recovery path documented

### AWS / Kubernetes
- cluster/network ownership
- autoscaling configured
- workload identity / IAM least privilege
- resource requests/limits
- ingress/network policy
- RDS backup and recovery controls
- static-site delivery path documented

### CI/CD
- pipeline from source to production
- policy/test/security gates
- progressive deployment
- production validation
- rollback path
- multi-environment promotion

### Observability
- Prometheus metrics
- Grafana dashboards
- logs/traces where needed
- SLOs
- burn-rate alerts
- customer-impact signal
- ownership and runbooks

### Security / compliance
- secrets management
- encryption
- audit evidence
- vulnerability/dependency scanning
- access review
- controls mapped to SOC 2 / ISO 27001 / HIPAA expectations
- break-glass path controlled

### Customer onboarding / adoption
- implementation owner
- environment discovery complete
- onboarding checklist
- training delivered
- runbook handed over
- adoption success criteria
- known gaps / exceptions tracked
- escalation path agreed

### Data / ETL
- pipeline owner
- retry / DLQ / backpressure
- idempotency
- partitioning strategy
- throughput / capacity headroom
- lineage / retention ownership

## Why this maps to TrueFoundry

The role is not only "write Terraform." It asks the SRE to understand customer environments deeply, help them deploy safely, train them, and drive platform adoption.

That means the useful abstraction is a **customer production contract**: infrastructure, reliability, compliance, and onboarding evidence should all be explicit before a deployment is considered complete.

## Run

```bash
python -m unittest -v tests.test_gate
python src/cli.py examples/production.json
python src/cli.py examples/unsafe.json
```

## 30 / 60 / 90 direction

### 0-30 days
- learn TrueFoundry deployment patterns and customer onboarding flows
- map common Terraform/Terragrunt modules and support pain points
- baseline customer time-to-production and recurring deployment failures
- map compliance evidence and operational ownership

### 31-60 days
- standardize reusable modules and golden paths
- improve CI/CD promotion and rollback
- strengthen observability defaults
- automate onboarding checks and environment validation
- create customer-facing runbooks and training material

### 61-90 days
- automate production-readiness checks
- reduce repeated onboarding/support toil
- improve adoption instrumentation
- turn recurring support issues into platform/module improvements
- run recovery and failure exercises with representative environments

## Metrics

- time from customer onboarding to first successful production deploy
- deployment failure / rollback rate
- MTTR
- SLO burn
- Terraform drift / failed applies
- onboarding completion rate
- training completion / adoption milestones
- repeated support incidents
- module reuse
- exception age
- cloud-cost and capacity anomalies

## Disclaimer

This is an independent prototype based only on the supplied job description.

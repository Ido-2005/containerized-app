# AWS Monitoring Application - Helm Chart

## Overview

This Helm chart provides reusable Kubernetes templates for deploying
the AWS Monitoring Application across multiple environments.

This repository maintains the single source of truth for the Helm chart.

## Files

| File | Description |
|---|---|
| Chart.yaml | Helm chart metadata |
| values.yaml | Default application configuration |
| values-dev.yaml | DEV environment configuration |
| values-qa.yaml | QA environment configuration |
| values-prd.yaml | PRD environment configuration |
| templates/deployment.yaml | Kubernetes Deployment template |
| templates/service.yaml | Kubernetes Service template |
| templates/configmap.yaml | Kubernetes ConfigMap template |
| .helmignore | Files excluded from Helm packaging |

## Environment Configuration

| Environment | Replicas | CPU Request | Memory Request | CPU Limit | Memory Limit |
|---|---:|---:|---:|---:|---:|
| DEV | 1 | 100m | 128Mi | 300m | 256Mi |
| QA | 1 | 100m | 128Mi | 500m | 512Mi |
| PRD | 2 | 200m | 256Mi | 500m | 512Mi |

## Application Configuration

- Docker image repository: ido2005/aws-monitor-app
- Application port: 5001
- Service type: ClusterIP
- AWS region: eu-north-1
- AWS credentials: Existing Kubernetes Secret named `aws-credentials`

## ConfigMap

The Helm chart generates a Kubernetes ConfigMap containing
non-sensitive application configuration:

- APP_ENV
- AWS_REGION

The Deployment imports these configuration values through
`configMapRef`.

Sensitive AWS credentials are imported separately through
`secretRef`.

## Helm Validation

Run the following commands from the application repository root:

```bash
helm lint ./helm/aws-monitor-app -f ./helm/aws-monitor-app/values-dev.yaml
helm lint ./helm/aws-monitor-app -f ./helm/aws-monitor-app/values-qa.yaml
helm lint ./helm/aws-monitor-app -f ./helm/aws-monitor-app/values-prd.yaml
```

## Render Kubernetes Manifests

The following commands demonstrate manifest generation
using Docker image version 14.

### DEV

```bash
helm template aws-monitor-dev ./helm/aws-monitor-app -f ./helm/aws-monitor-app/values-dev.yaml --set-string image.tag=14
```

### QA

```bash
helm template aws-monitor-qa ./helm/aws-monitor-app -f ./helm/aws-monitor-app/values-qa.yaml --set-string image.tag=14
```

### PRD

```bash
helm template aws-monitor-prd ./helm/aws-monitor-app -f ./helm/aws-monitor-app/values-prd.yaml --set-string image.tag=14
```

The `helm template` command generates Kubernetes YAML manifests
without directly deploying resources to the cluster.

## Manual Deployment

The following command demonstrates the original Helm deployment
from the application repository root on the K3s server:

```bash
sudo helm upgrade --install aws-monitor-dev ./helm/aws-monitor-app \
  -f ./helm/aws-monitor-app/values-dev.yaml \
  --namespace dev \
  --create-namespace \
  --kubeconfig /etc/rancher/k3s/k3s.yaml
```

An existing `aws-credentials` Secret is required in the target namespace.

Equivalent deployments were performed for QA and PRD using their
respective configuration files.

This command is retained for historical documentation purposes.

Manual Helm deployments must not be performed against environments
currently managed by ArgoCD.

## Security

AWS credentials are provided through existing Kubernetes Secrets.

Non-sensitive application configuration is managed through ConfigMaps.

Credential values must not be stored in Helm values files,
ConfigMaps or committed to Git.

## GitOps Integration

All three environments were initially deployed and validated using Helm.

Deployment management was subsequently transferred to ArgoCD.

The Helm chart is maintained exclusively in the application repository.

Jenkins uses `helm template` to generate the DEV Kubernetes manifest
after successfully building and publishing a Docker image.

The rendered manifests are stored in the dedicated GitOps repository:

https://github.com/Ido-2005/devops-gitops

The GitOps repository follows this structure:

```text
systems/
└── monitoring/
    ├── dev/
    │   └── aws-monitor-app.yaml
    ├── qa/
    │   └── aws-monitor-app.yaml
    └── prd/
        └── aws-monitor-app.yaml
```

ArgoCD consumes these rendered manifests directly and automatically
synchronizes the Kubernetes resources.

ArgoCD does not render the Helm chart itself.

## Version Promotion

DEV manifests are automatically generated and published by Jenkins.

QA and PRD manifests are manually generated using Helm with the
selected Docker image tag and environment-specific values files.

The generated manifests are committed and pushed to the GitOps
repository, where ArgoCD detects and synchronizes the changes.

This workflow was successfully validated by promoting Docker image
version 14 from DEV to QA and subsequently to PRD.

All three ArgoCD applications were verified as Synced and Healthy.

## Author

Ido Mounk
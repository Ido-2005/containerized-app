# AWS Monitoring Application - Helm Chart

## Overview

This Helm chart provides reusable Kubernetes templates for deploying
the AWS Monitoring Application across multiple environments.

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
- AWS credentials: Existing Kubernetes Secret named `aws-credentials`

## Helm Validation

Run the following commands from the application repository root:

```bash
helm lint ./helm/aws-monitor-app -f ./helm/aws-monitor-app/values-dev.yaml
helm lint ./helm/aws-monitor-app -f ./helm/aws-monitor-app/values-qa.yaml
helm lint ./helm/aws-monitor-app -f ./helm/aws-monitor-app/values-prd.yaml
```

## Render Kubernetes Manifests

```bash
helm template aws-monitor-dev ./helm/aws-monitor-app -f ./helm/aws-monitor-app/values-dev.yaml
```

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

## Security

AWS credentials are provided through existing Kubernetes Secrets.

Credential values must not be stored in Helm values files or
committed to Git.

## GitOps Integration

All three environments were initially deployed and validated using Helm.

Deployment management was subsequently transferred to ArgoCD.

The Helm chart in this repository is retained for development,
validation and documentation purposes.

The active deployment configuration is maintained in the dedicated
GitOps repository:

https://github.com/Ido-2005/devops-gitops

ArgoCD renders the Helm chart from the GitOps repository and
automatically synchronizes the Kubernetes resources.

Manual Helm deployments must not be performed against environments
currently managed by ArgoCD.

## Author

Ido Mounk
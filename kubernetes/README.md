# Kubernetes Deployment

## Overview

This directory contains the original Kubernetes manifests for deploying
the AWS Monitoring Application to the remote K3s Kubernetes cluster.

## Files

| File | Description |
|---|---|
| deployment.yaml | Defines the application Deployment |
| service.yaml | Defines the ClusterIP Service |

## Configuration

- Container image: ido2005/aws-monitor-app:3
- Replicas: 1
- Application port: 5001
- Service type: ClusterIP
- AWS credentials: Kubernetes Secret named `aws-credentials`

The Deployment also defines CPU and memory requests and limits.

## Prerequisites

- A running Kubernetes cluster.
- Access to the cluster using kubectl.
- An existing Kubernetes Secret named `aws-credentials`
  in the target namespace.
- Access to the public Docker Hub repository.

## Manual Deployment

The following commands demonstrate the original standalone deployment.
Run them from the application repository root on the K3s server:

```bash
sudo k3s kubectl apply -f kubernetes/deployment.yaml
sudo k3s kubectl apply -f kubernetes/service.yaml
```

## Verification

```bash
sudo k3s kubectl get deployments
sudo k3s kubectl get pods
sudo k3s kubectl get services
```

## Application Access

```bash
sudo k3s kubectl port-forward service/aws-monitor-service 5001:5001
```

Remote browser access requires an additional SSH tunnel.

## Security

AWS credentials are provided through a Kubernetes Secret.
Credential values must not be committed to Git.

## Deployment Status

The standalone Kubernetes deployment was successfully tested.

It was subsequently removed after deployment management was
transferred to Helm and ArgoCD.

These manifests are retained for documentation and demonstration
purposes. The active DEV, QA and PRD deployments are managed
through the dedicated GitOps repository.

## Author

Ido Mounk
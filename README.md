# End-to-End DevOps Final Project

## AWS Monitoring Application

A containerized Python Flask web application designed to monitor AWS resources using the Boto3 SDK.

This project demonstrates a complete End-to-End DevOps workflow, including Infrastructure as Code, containerization, Continuous Integration, Continuous Delivery, Kubernetes orchestration, Helm and GitOps.

The application listens on port 5001 and displays AWS resource information through a web browser.

---

## 1. Project Objectives

- Develop and containerize a Python Flask application.
- Implement a structured Git branching strategy.
- Provision AWS infrastructure using Terraform.
- Implement an automated CI/CD pipeline using Jenkins.
- Build and publish Docker images to Docker Hub.
- Deploy the application to a remote Kubernetes cluster.
- Manage Kubernetes deployments using Helm.
- Implement GitOps-based Continuous Delivery using ArgoCD.
- Manage separate DEV, QA and PRD environments.
- Demonstrate automated deployment and controlled version promotion.

---

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14 | Application development |
| Flask | Web application framework |
| Boto3 | AWS SDK for Python |
| Git | Version control |
| GitHub | Source code and GitOps repositories |
| Docker | Application containerization |
| Docker Compose | Local container execution |
| AWS | Cloud infrastructure |
| AWS IAM | Identity and access management |
| Terraform | Infrastructure as Code |
| Ubuntu 24.04 | Remote server operating system |
| Jenkins | CI/CD automation |
| Docker Hub | Container image registry |
| Kubernetes | Container orchestration |
| K3s | Lightweight Kubernetes distribution |
| Helm | Kubernetes application packaging |
| ArgoCD | GitOps-based Continuous Delivery |
| Trivy | Filesystem vulnerability and secret scanning |
| Pytest and Moto | Application testing with mocked AWS services |

---

## 3. Project Repositories

The project is divided into three GitHub repositories.

### Application Repository

https://github.com/Ido-2005/containerized-app

Contains:

- Python application source code
- Docker configuration
- Jenkins pipeline
- Kubernetes manifests
- Helm chart
- Application documentation

### Terraform Repository

https://github.com/Ido-2005/devops-terraform

Contains:

- AWS infrastructure configuration
- EC2 instance provisioning
- Security group configuration
- SSH key configuration
- Terraform variables and outputs

### GitOps Repository

https://github.com/Ido-2005/devops-gitops

Contains:

- Rendered Kubernetes manifests for DEV, QA and PRD
- Environment-specific deployment configuration
- ArgoCD ApplicationSet
- Deployment version configuration

### Docker Hub Repository

https://hub.docker.com/r/ido2005/aws-monitor-app

Contains Docker images built and published by Jenkins.

---

## 4. Project Architecture

```text
Developer
    |
    v
GitHub Application Repository
    |
    | Git Push to DEV
    v
Jenkins CI/CD Pipeline
    |
    +--> Checkout
    |
    +--> Validation (parallel)
    |    |-- Lint (Python Syntax Validation)
    |    |-- Trivy Security Scan
    |    |-- Pytest Tests
    |
    +--> Docker Image Build
    |
    +--> Docker Hub Push
    |
    v
GitHub GitOps Repository
    |
    | Render and publish DEV manifests using Helm
    v
ArgoCD
    |
    | Automated Synchronization
    v
Kubernetes Cluster (K3s)
    |
    +--> DEV Namespace
    |
    +--> QA Namespace
    |
    +--> PRD Namespace
```

The AWS EC2 infrastructure is provisioned using Terraform.

Jenkins and the K3s Kubernetes cluster run on the remote AWS EC2 instance.

ArgoCD continuously monitors the GitOps repository and synchronizes the Kubernetes deployments with the desired configuration stored in Git.

---

## 5. Application Features

The application displays information about the following AWS resources:

- EC2 Instances
- Virtual Private Clouds (VPCs)
- Elastic Load Balancers
- Account-owned Amazon Machine Images (AMIs)

AWS resource information is retrieved using the Boto3 SDK.

The application displays the retrieved information in HTML tables.

Empty tables are expected when no corresponding resources exist in the AWS account.

---

## 6. Repository Structure

```text
containerized-app/
|
|-- app.py
|-- requirements.txt
|-- Dockerfile
|-- compose.yaml
|-- Jenkinsfile
|-- .gitignore
|-- .dockerignore
|-- README.md
|
|-- tests/
|   |-- test_app.py
|
|-- kubernetes/
|   |-- deployment.yaml
|   |-- service.yaml
|
|-- helm/
    |-- aws-monitor-app/
        |-- Chart.yaml
        |-- values.yaml
        |-- values-dev.yaml
        |-- values-qa.yaml
        |-- values-prd.yaml
        |-- .helmignore
        |
        |-- templates/
            |-- configmap.yaml
            |-- deployment.yaml
            |-- service.yaml
```

### Main Project Files

| File | Description |
|---|---|
| app.py | Flask application and AWS integration |
| requirements.txt | Python dependencies |
| Dockerfile | Docker image build instructions |
| compose.yaml | Local Docker Compose configuration |
| Jenkinsfile | Automated CI/CD pipeline |
| tests/test_app.py | Flask HTTP smoke test with mocked AWS services |
| configmap.yaml | Non-sensitive environment configuration template |
| .gitignore | Excludes sensitive and unnecessary files from Git |
| .dockerignore | Excludes sensitive and unnecessary files from the Docker build context |
| deployment.yaml | Kubernetes Deployment configuration |
| service.yaml | Kubernetes Service configuration |
| Chart.yaml | Helm chart metadata |
| values.yaml | Default Helm configuration |
| values-dev.yaml | DEV environment configuration |
| values-qa.yaml | QA environment configuration |
| values-prd.yaml | PRD environment configuration |

---

## 7. Git Branching Strategy

The project follows a structured Git branching strategy.

- `main` - Stable project version.
- `dev` - Development and integration branch.
- `feature/*` - Individual feature development branches.

The following feature branches were created during development:

- `feature/aws-monitor-app`
- `feature/jenkins-pipeline`
- `feature/kubernetes`
- `feature/helm`
- `feature/gitops-integration`
- `feature/docker-security`
- `feature/parallel-pipeline`

Features were developed independently, committed, pushed to GitHub and merged into the development branch.

The development branch is monitored by Jenkins.

---

## 8. Application Dependencies

The required Python dependencies are defined in `requirements.txt`:

```text
Flask==3.1.3
boto3
```

Install the dependencies locally:

```bash
python -m pip install -r requirements.txt
```

---

## 9. AWS Authentication

A dedicated IAM user named `devops-project` was created for the monitoring application.

The following AWS managed policies were assigned:

- AmazonEC2ReadOnlyAccess
- ElasticLoadBalancingReadOnly

The application uses read-only permissions to retrieve AWS resource information.

Configure the default AWS CLI profile:

```bash
aws configure
```

Configuration:

- Default region: `eu-north-1`
- Default output format: `json`

Verify AWS authentication:

```bash
aws sts get-caller-identity --profile default
```

Verify EC2 read permissions:

```bash
aws ec2 describe-vpcs --region eu-north-1
```

A separate IAM identity is used for Terraform infrastructure provisioning.

The monitoring application does not require Terraform provisioning permissions.

---

## 10. AWS Region and Infrastructure Deviation

The original project requirements specify the `us-east-1` region and a specific existing VPC.

During testing, AWS returned an `UnauthorizedOperation` error when attempting to execute the `ec2:DescribeVpcs` operation in this region.

The error indicated an explicit deny enforced by an AWS Organizations Service Control Policy (SCP).

The same operation was successfully executed in the `eu-north-1` region.

Therefore, the project infrastructure was deployed using the following configuration:

| Parameter | Configuration |
|---|---|
| AWS Region | eu-north-1 |
| Location | Stockholm |
| VPC | Existing Default VPC |
| VPC CIDR | 172.31.0.0/16 |
| EC2 Instance Name | builder |
| EC2 Instance Type | m7i-flex.large |
| Operating System | Ubuntu 24.04 LTS |
| Root Storage | 20 GB encrypted gp3 |
| Kubernetes Distribution | K3s |

No additional VPC was created.

The exact reason for the SCP restriction has not been confirmed.

This deviation from the original region and VPC requirements is pending instructor approval.

---

## 11. Application Debugging and Bug Fixes

The initial application contained intentional bugs involving undefined variables used to retrieve AWS resources.

The affected variables were:

- `vpcs`
- `lbs`
- `amis`

During the initial Docker execution, the application encountered the following error:

```text
botocore.exceptions.NoCredentialsError:
Unable to locate credentials
```

The credentials error occurred before execution reached the undefined variables.

The following fixes were implemented:

- Added the missing AWS API calls for VPCs.
- Added the missing AWS API calls for Load Balancers.
- Added the missing AWS API calls for AMIs.
- Configured AWS authentication for container execution.
- Configured `AWS_REGION` through an environment variable, with `eu-north-1` as the default.
- Disabled Flask debug mode.
- Configured the application and Docker Compose to use port 5001.

Both the initial application and the corrected application were committed and pushed to GitHub.

---

## 12. Local Docker Execution

### Prerequisites

- Docker
- Docker Compose
- AWS CLI
- Configured read-only AWS credentials

### Build the Docker Image

```bash
docker build -t aws-monitor-app .
```

### Configure Environment Variables

The following commands are intended for Windows PowerShell.

Export the credentials from the read-only AWS CLI profile:

```powershell
$awsCreds = aws configure export-credentials --profile default --format process | ConvertFrom-Json

$env:AWS_ACCESS_KEY_ID = $awsCreds.AccessKeyId
$env:AWS_SECRET_ACCESS_KEY = $awsCreds.SecretAccessKey

Remove-Variable awsCreds
```

The credentials are passed through environment variables rather than being stored in the source code or Docker image.

### Run the Docker Container

```powershell
docker run --rm -p 127.0.0.1:5001:5001 -e AWS_ACCESS_KEY_ID -e AWS_SECRET_ACCESS_KEY aws-monitor-app
```

### Run with Docker Compose

```powershell
docker compose up --build
```

Access the application at:

```text
http://localhost:5001
```

### Stop Docker Compose

```powershell
docker compose down
```

### Remove Temporary Environment Variables

```powershell
Remove-Item Env:AWS_ACCESS_KEY_ID -ErrorAction SilentlyContinue
Remove-Item Env:AWS_SECRET_ACCESS_KEY -ErrorAction SilentlyContinue
```

The original local configuration mounted the entire AWS credentials file into the container.

This configuration was replaced to prevent the monitoring application from accessing unrelated AWS credentials, including the separate Terraform credentials.

---

## 13. Infrastructure as Code

AWS infrastructure was provisioned using Terraform.

The Terraform configuration provisions:

- EC2 builder instance
- Security group
- SSH key pair
- Encrypted root storage

The existing VPC and subnet are referenced by the Terraform configuration.

The following tools were installed on the EC2 instance after provisioning:

- Docker
- Docker Compose
- Java
- Jenkins
- K3s
- Helm

Infrastructure provisioning is managed through the dedicated Terraform repository.

Software installation was performed manually through SSH.

---

## 14. Jenkins CI/CD Pipeline

Jenkins runs on the remote AWS EC2 builder instance.

The Jenkins pipeline is defined in the `Jenkinsfile`.

The pipeline monitors the `dev` branch using Poll SCM.

Polling configuration:

```text
H/5 * * * *
```

This allows Jenkins to periodically check for changes without exposing Jenkins publicly for GitHub webhooks.

### Pipeline Stages

#### Stage 1 - Checkout

Retrieves the application source code from GitHub.

#### Stage 2 - Validation (Parallel)

The Lint, Security Scan and Tests branches execute in parallel. All three must complete successfully before the Docker image build begins.

##### Lint

Performs Python syntax validation using Python's Abstract Syntax Tree (AST) module inside a Docker container.

##### Security Scan

Runs Trivy filesystem scanning inside a Docker container against the Jenkins workspace. The scan fails the pipeline on HIGH or CRITICAL findings covered by the scan.

##### Tests

Runs Pytest inside a Python container using Moto to mock AWS services. The smoke test verifies that the Flask home route returns HTTP 200 and contains the expected EC2 heading, without requiring live AWS credentials.

#### Stage 3 - Build Docker Image

Builds the application Docker image.

Each image is tagged with the Jenkins build number and the `latest` tag.

Example:

```text
ido2005/aws-monitor-app:14
ido2005/aws-monitor-app:latest
```

#### Stage 4 - Push to Docker Hub

Authenticates to Docker Hub using Jenkins Credentials and publishes the Docker images.

#### Stage 5 - Update GitOps Repository

Clones the GitOps repository and renders the DEV Kubernetes manifests using the Helm chart in this application repository:

```bash
helm template aws-monitor-dev ./helm/aws-monitor-app \
  -f ./helm/aws-monitor-app/values-dev.yaml \
  --set-string image.tag="$IMAGE_TAG"
```

Jenkins writes the rendered output to the following path in the GitOps repository:

```text
systems/monitoring/dev/aws-monitor-app.yaml
```

The pipeline commits and pushes the updated configuration to GitHub.

ArgoCD detects the change and automatically deploys the new application version.

### Jenkins Credentials

The following credential identifiers are configured in Jenkins:

- `dockerhub-credentials`
- `github-gitops-credentials`

Authentication tokens are managed by Jenkins Credentials and are not hardcoded in the Jenkinsfile.

---

## 15. Kubernetes Deployment

The application is deployed to a remote single-node K3s Kubernetes cluster running on AWS EC2.

The initial Kubernetes manifests are located in:

```text
kubernetes/
```

The application uses:

- Kubernetes Deployment
- Kubernetes ClusterIP Service
- Kubernetes ConfigMaps
- Kubernetes Secrets
- CPU and memory requests
- CPU and memory limits
- Kubernetes Namespaces

The application container listens on port 5001.

AWS credentials are provided using a Kubernetes Secret named:

```text
aws-credentials
```

The secret is created separately in each application namespace.

Secret values are not stored in the Git repositories.

The initial standalone Kubernetes deployment was successfully tested and subsequently removed after the transition to Helm and ArgoCD.

---

## 16. Helm Configuration

The Helm chart is located in:

```text
helm/aws-monitor-app/
```

Helm provides reusable Kubernetes Deployment, Service and ConfigMap templates. This application repository is the single source of the Helm chart. The GitOps repository stores only rendered application manifests and ArgoCD configuration.

The ConfigMap supplies `APP_ENV` and `AWS_REGION`. The Deployment loads these settings through `configMapRef` and AWS credentials through `secretRef`. Changes to ConfigMap-backed environment variables require new Pods to take effect.

The chart includes environment-specific configuration files:

- values-dev.yaml
- values-qa.yaml
- values-prd.yaml

### Environment Configuration

| Environment | Replicas | CPU Request | Memory Request | CPU Limit | Memory Limit |
|---|---:|---:|---:|---:|---:|
| DEV | 1 | 100m | 128Mi | 300m | 256Mi |
| QA | 1 | 100m | 128Mi | 500m | 512Mi |
| PRD | 2 | 200m | 256Mi | 500m | 512Mi |

The Helm chart was validated using:

```bash
helm lint ./helm/aws-monitor-app -f ./helm/aws-monitor-app/values-dev.yaml
```

Equivalent validation was performed for QA and PRD.

The generated Kubernetes manifests were also inspected using `helm template`.

All three environments were initially deployed using Helm.

Deployment management was subsequently transferred to ArgoCD.

The old Helm release metadata was removed to avoid maintaining two independent deployment management mechanisms.

---

## 17. GitOps and ArgoCD

ArgoCD is installed in the Kubernetes cluster under the `argocd` namespace.

An ApplicationSet generates three ArgoCD applications:

- aws-monitor-dev
- aws-monitor-qa
- aws-monitor-prd

The ApplicationSet uses a Git file generator that discovers `systems/*/*/*.yaml` in the GitOps repository. Go templates derive the source directory, filename and destination namespace from the discovered path.

Each application references its environment-specific rendered manifest under `systems/monitoring/<environment>/aws-monitor-app.yaml`. Existing application names were preserved during the latest migration. The current naming scheme assumes one application per environment.

The environments are separated using Kubernetes namespaces:

- dev
- qa
- prd

ArgoCD is configured with:

- Automated synchronization
- Self-healing
- Automated pruning
- Namespace creation

Git is the source of truth for the desired deployment configuration.

Jenkins renders the Helm chart for DEV; ArgoCD consumes the resulting YAML directly and reconciles the Kubernetes resources.

---

## 18. Version Promotion

The project implements controlled application version promotion between environments.

```text
Jenkins Build
      |
      v
Docker Hub
      |
      v
DEV (Automatic Deployment)
      |
      | Manual GitOps Configuration Update
      v
QA
      |
      | Manual GitOps Configuration Update
      v
PRD
```

Jenkins automatically updates the DEV environment.

QA and PRD are promoted manually by rendering the same validated image tag with their respective Helm values files, saving the resulting manifests under `systems/monitoring/qa/` and `systems/monitoring/prd/` in the GitOps repository, and committing and pushing each change separately. QA is verified before PRD promotion.

ArgoCD automatically synchronizes each environment after its configuration changes.

This approach allows application versions to be promoted independently.

The original promotion workflow was demonstrated using image version 8. The revised rendered-manifest workflow was successfully demonstrated using image version 14, with QA commit `043ee25` and PRD commit `71df12f`. Both deployments were verified and returned HTTP 200 (one Pod tested in PRD). ArgoCD refresh was requested to accelerate Git change detection.

No automated QA test suite or formal production approval mechanism is implemented.

---

## 19. End-to-End Validation

The complete automated workflow was successfully tested.

The validation included:

1. Pushing a commit to the development branch.
2. Automatically triggering Jenkins using Poll SCM.
3. Performing Python syntax validation.
4. Executing Trivy filesystem scanning and Pytest application testing.
5. Building the Docker image.
6. Publishing the image to Docker Hub.
7. Updating the GitOps repository.
8. Automatically synchronizing the deployment through ArgoCD.
9. Verifying the new Docker image in Kubernetes.
10. Verifying that the application was running successfully.

Jenkins build number 8 was used to validate the complete automated workflow.

Version 8 was subsequently promoted to QA and PRD.

The application was successfully accessed through a Kubernetes Service using port forwarding and an SSH tunnel.

A subsequent security improvement was integrated into the development branch and successfully deployed through Jenkins build number 9.

Jenkins build 11 was automatically triggered by an SCM change and successfully executed the parallel validation branches, published the Docker image and updated the DEV image tag in GitOps. After the ApplicationSet migration to the Git file generator, the three applications were temporarily recreated and subsequently returned to Synced and Healthy status. The exact cause of the temporary recreation was not confirmed.

Jenkins builds 13 and 14 successfully executed the real Trivy filesystem scan and Pytest smoke test. Build 14 also rendered and published the DEV manifest with the ConfigMap. The latest ApplicationSet migration was verified with all three applications Synced and Healthy. Image 14 was then promoted to QA and PRD using rendered manifests.

### Latest Verified Deployment Status

| Environment | Docker Image Tag | Ready Replicas |
|---|---:|---:|
| DEV | 14 | 1/1 |
| QA | 14 | 1/1 |
| PRD | 14 | 2/2 |

This is a historical verification snapshot, not a live status report.

All three ArgoCD applications were verified as Synced and Healthy during the integration testing.

---

## 20. Accessing the Remote Application

### Manual Docker Verification on EC2

In addition to Kubernetes deployment, the application was cloned, built and executed directly on the EC2 builder server.

On the remote Ubuntu server:

```bash
cd ~
git clone --branch dev https://github.com/Ido-2005/containerized-app.git manual-app-test
cd manual-app-test
docker build -t aws-monitor-app:manual .
```

From Windows PowerShell in the Terraform repository, export only the read-only application credentials and pass them over SSH without printing them:

```powershell
$builderIP = terraform output -raw public_ip
$awsCreds = aws configure export-credentials --profile default --format process | ConvertFrom-Json
@"
AWS_ACCESS_KEY_ID=$($awsCreds.AccessKeyId)
AWS_SECRET_ACCESS_KEY=$($awsCreds.SecretAccessKey)
"@ | ssh -i ~/.ssh/devops-builder ubuntu@$builderIP "docker run -d --name aws-monitor-manual --env-file /dev/stdin -p 127.0.0.1:5001:5001 aws-monitor-app:manual"
Remove-Variable awsCreds
```

On the remote server, verify the container and HTTP response:

```bash
docker ps --filter name=aws-monitor-manual
curl -s -o /dev/null -w "%{http_code}\n" http://localhost:5001
```

The HTTP response was 200. Browser access through an SSH tunnel also succeeded. Use the tunnel command below without starting the Kubernetes port-forward during the manual test, since both use port 5001.

After closing the manual application tunnel, clean up the container on EC2:

```bash
docker stop aws-monitor-manual
docker rm aws-monitor-manual
```

Docker environment variables are accessible to users with sufficient Docker privileges. The test container was removed after verification; the image and cloned repository were retained.

### Kubernetes Application Access

Connect to the AWS EC2 builder instance using SSH.

On the remote Ubuntu server:

```bash
sudo k3s kubectl port-forward service/aws-monitor-dev-service -n dev 5001:5001
```

On the local machine, open a separate terminal and establish an SSH tunnel:

```bash
ssh -i ~/.ssh/devops-builder -L 5001:localhost:5001 -N ubuntu@BUILDER_PUBLIC_IP
```

Open the application in a web browser:

```text
http://localhost:5001
```

The application displays the AWS resources available in the configured AWS region.

---

## 21. Security Considerations

The following security measures were implemented:

- Separate AWS identities for application monitoring and infrastructure provisioning.
- Read-only AWS permissions for the monitoring application.
- No hardcoded AWS credentials in the application.
- No AWS credentials stored inside Docker images.
- Environment variables for local container authentication.
- Kubernetes Secrets for remote application authentication.
- Jenkins Credentials for Docker Hub and GitHub authentication.
- Trivy filesystem scanning before image builds.
- ConfigMaps for non-sensitive application settings.
- Sensitive files excluded using `.gitignore`.
- Sensitive files excluded from the Docker build context using `.dockerignore`.
- SSH access restricted to an authorized public IP address.
- Encrypted EC2 root storage.
- EC2 Instance Metadata Service Version 2 required.
- Flask debug mode disabled.
- Local Docker application access restricted to localhost.
- Jenkins and ArgoCD accessed through SSH tunnels.

---

## 22. Project Limitations

This project was implemented as an educational DevOps environment.

The following limitations apply:

- The AWS region and VPC differ from the original project configuration because of an SCP restriction.
- Jenkins and Kubernetes share a single EC2 instance.
- The Kubernetes cluster consists of a single node.
- DEV, QA and PRD use separate namespaces within the same cluster rather than independent clusters.
- Trivy scans the workspace filesystem; a separate built-image vulnerability scan is not implemented.
- Pytest coverage is limited to a mocked AWS smoke test.
- The Boto3 dependency is not pinned.
- The lint stage performs Python syntax validation rather than comprehensive code quality analysis.
- QA and PRD version promotion is performed manually through GitOps configuration changes.
- The same read-only AWS credentials are used across the three application environments.
- Kubernetes Secrets are not configured with additional encryption at rest.
- Server software installation was performed manually after Terraform provisioning.
- Jenkins uses its built-in node for pipeline execution.
- The application uses the Flask development server for demonstration purposes.

These decisions were made to demonstrate the complete DevOps workflow within the available project resources.

A production implementation would require additional infrastructure isolation, security controls, automated testing, monitoring and high availability.

---

## 23. Project Status

- [x] Git repository and branching strategy
- [x] Python Flask application
- [x] Application debugging and bug fixes
- [x] AWS IAM configuration
- [x] AWS CLI configuration
- [x] Docker image build
- [x] Docker container testing
- [x] Manual EC2 Docker build and browser verification
- [x] Docker Compose configuration and testing
- [x] Terraform infrastructure deployment
- [x] Remote AWS EC2 builder instance
- [x] Jenkins installation and configuration
- [x] Jenkins CI/CD pipeline
- [x] Parallel lint, Trivy filesystem scan and Pytest smoke test
- [x] ConfigMap integration
- [x] Helm rendering and publication of DEV manifests
- [x] Rendered-manifest promotion to QA and PRD
- [x] Docker Hub integration
- [x] Automatic Jenkins triggering
- [x] Remote Kubernetes cluster
- [x] Kubernetes Deployment and Service
- [x] Kubernetes Secrets
- [x] Helm chart
- [x] DEV, QA and PRD environments
- [x] GitOps repository
- [x] ArgoCD installation
- [x] ArgoCD ApplicationSet
- [x] ApplicationSet Git file generator
- [x] Automated GitOps synchronization
- [x] Jenkins and GitOps integration
- [x] End-to-End CI/CD validation
- [x] Version promotion between environments
- [x] Application functionality validation
- [x] Docker credential handling improvements

---

## 24. Conclusion

This project demonstrates a complete End-to-End DevOps workflow, starting with application development and infrastructure provisioning and ending with automated Kubernetes deployments using GitOps.

The integration of GitHub, Terraform, Docker, Jenkins, Docker Hub, Kubernetes, Helm and ArgoCD enables a repeatable and automated application delivery process.

The complete CI/CD workflow was successfully implemented and validated in a remote AWS-based educational environment.

---

## Author

Ido Mounk

End-to-End DevOps Final Project
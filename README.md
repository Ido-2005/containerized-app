# Containerized AWS Monitoring App

A Python Flask web application running inside a Docker container, designed to monitor AWS resources using the Boto3 SDK.

This application is part of an End-to-End DevOps Final Project.

The application listens on port 5001 and displays AWS resource information through a web browser.

## Application Features

The application displays information about the following AWS resources:

- EC2 Instances
- Virtual Private Clouds (VPCs)
- Elastic Load Balancers
- Account-owned Amazon Machine Images (AMIs)

## Project Files

- `app.py` - Contains the Flask application and AWS integration logic.
- `requirements.txt` - Contains the required Python dependencies.
- `Dockerfile` - Contains the instructions for building the Docker image.
- `compose.yaml` - Defines the Docker Compose configuration.
- `.gitignore` - Excludes credentials, temporary files and other sensitive files from Git.
- `README.md` - Contains project documentation and instructions.

## Prerequisites

- Python 3.14
- Docker
- Docker Compose
- Git
- AWS CLI
- An AWS account
- An IAM user with the required read-only permissions

## Dependencies

The required Python dependencies are listed in `requirements.txt`:

```text
Flask==3.1.3
boto3
```

To install the dependencies locally:

```bash
python -m pip install -r requirements.txt
```

## AWS Configuration

An IAM user named `devops-project` was created with the following AWS managed policies:

- AmazonEC2ReadOnlyAccess
- ElasticLoadBalancingReadOnly

Configure AWS CLI credentials:

```bash
aws configure
```

Configuration:

- Default region: `eu-north-1`
- Default output format: `json`

Verify AWS authentication:

```bash
aws sts get-caller-identity
```

Verify EC2 read permissions:

```bash
aws ec2 describe-vpcs --region eu-north-1
```

## AWS Region and Infrastructure Deviation

The original project configuration specifies the `us-east-1` region (N. Virginia).

During testing, AWS returned an `UnauthorizedOperation` error when attempting to execute the `ec2:DescribeVpcs` operation in this region.

The error indicated an explicit deny enforced by an AWS Organizations Service Control Policy (SCP).

The same operation was successfully executed in the `eu-north-1` region (Stockholm).

Therefore, the application was configured to use:

- Region: `eu-north-1`
- Location: Stockholm, Europe
- VPC: Existing Default VPC
- VPC CIDR: `172.31.0.0/16`

The exact reason for the SCP restriction has not been confirmed.

The existing Default VPC is intended to be used for the upcoming Terraform infrastructure deployment.

This deviation from the original project requirements is pending instructor approval.

## Application Debugging and Bug Fixes

The initial application contained intentional bugs involving undefined variables used to retrieve AWS resources.

The affected variables were:

- `vpcs`
- `lbs`
- `amis`

During the initial Docker execution, the application also encountered the following error:

```text
botocore.exceptions.NoCredentialsError:
Unable to locate credentials
```

The credentials error occurred before the application reached the undefined variables.

The following fixes were implemented:

- Added the missing AWS API calls for VPCs.
- Added the missing AWS API calls for Load Balancers.
- Added the missing AWS API calls for AMIs.
- Configured AWS credentials for container execution.
- Updated the AWS region to `eu-north-1`.
- Disabled Flask debug mode.
- Updated Docker Compose to use port 5001.

Both the initial application and the corrected version were committed and pushed to GitHub.

## Build the Docker Image

```bash
docker build -t aws-monitor-app .
```

## Run the Container

Run the application using PowerShell on Windows:

```powershell
docker run --rm -p 127.0.0.1:5001:5001 --mount "type=bind,source=$env:USERPROFILE\.aws\credentials,target=/root/.aws/credentials,readonly" aws-monitor-app
```

This command:

- Maps port 5001 on the host to port 5001 inside the container.
- Restricts application access to the local machine.
- Mounts the local AWS credentials file in read-only mode.
- Avoids storing AWS credentials inside the Docker image.

## Run with Docker Compose

Build and start the application:

```bash
docker compose up --build
```

Stop and remove the Compose containers:

```bash
docker compose down
```

## Access the Application

Open a web browser and navigate to:

http://localhost:5001

The application displays four AWS resource tables:

- Running EC2 Instances
- VPCs
- Load Balancers
- Available AMIs

Empty tables are expected when no corresponding resources exist in the AWS account.

## Security

- AWS credentials are not hardcoded in the application.
- AWS credentials are not stored inside the Docker image.
- AWS credentials are mounted in read-only mode during local testing.
- IAM permissions follow a read-only access approach for the monitoring application.
- Sensitive files are excluded from Git using `.gitignore`.
- Flask debug mode is disabled.
- Local application access is restricted to localhost.

## Git Branching Strategy

The project follows a structured Git branching strategy:

- `main` - Stable project version.
- `dev` - Development and integration branch.
- `feature/*` - Individual feature development branches.

The AWS monitoring application was developed in:

`feature/aws-monitor-app`

The feature branch was successfully merged into `dev`.

## Current Project Status

- [x] Git repository and branching strategy
- [x] Initial AWS monitoring application
- [x] Initial application debugging
- [x] Application bug fixes
- [x] AWS IAM configuration
- [x] AWS CLI configuration
- [x] Docker image build
- [x] Docker container testing
- [x] AWS connectivity testing
- [x] Docker Compose configuration and testing
- [x] Feature branch merged into dev
- [ ] Terraform infrastructure deployment
- [ ] Jenkins CI/CD pipeline
- [ ] Docker Hub integration
- [ ] Kubernetes deployment
- [ ] Helm configuration
- [ ] ArgoCD and GitOps integration
- [ ] Final integration and documentation
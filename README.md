# AWS EKS GitOps Platform

A production-inspired Cloud, DevOps and DevSecOps project demonstrating infrastructure automation, container security, Kubernetes orchestration, GitOps, autoscaling and observability on Amazon Web Services (AWS).

## Project Overview

This project deploys a containerized Python Flask application called Taskflow on Amazon Elastic Kubernetes Service (EKS).

The platform integrates Terraform, Docker, GitHub Actions, Trivy, Amazon ECR, Helm, Argo CD, Prometheus and Grafana to demonstrate an end-to-end application delivery workflow.

## Architecture

```mermaid
flowchart TD
    DEV[Developer] --> GH[GitHub Repository]
    GH --> CI[GitHub Actions - Manual Trigger]
    CI --> BUILD[Docker Build]
    BUILD --> SCAN[Trivy Security Scan]
    SCAN --> ECR[Amazon ECR]
    ECR --> UPDATE[Update Helm Values]
    UPDATE --> GH
    GH --> ARGO[Argo CD]
    ARGO --> EKS[Amazon EKS]
    ECR -->|Image Pull| PODS[Taskflow Pods]
    EKS --> PODS

    USER[Internet Users] --> ALB[AWS Application Load Balancer]
    ALB --> SVC[Kubernetes Service]
    SVC -.->|Selects| PODS
    ALB -->|IP Target Routing| PODS

    HPA[Horizontal Pod Autoscaler] -->|Scales| PODS
    METRICS[Metrics Server] --> HPA

    PODS --> PROM[Prometheus]
    PROM --> GRAF[Grafana]

    TF[Terraform] --> VPC[AWS VPC and Networking]
    TF --> IAM[AWS IAM]
    TF --> EKS
    TF --> ECR
    VPC --> EKS
```

## Technologies Used

| Category | Technologies |
|---|---|
| Cloud Platform | AWS |
| Infrastructure as Code | Terraform |
| Networking | VPC, Public and Private Subnets, NAT Gateway, Internet Gateway |
| Containerization | Docker |
| Container Registry | Amazon ECR |
| Container Orchestration | Amazon EKS, Kubernetes |
| CI/CD | GitHub Actions |
| GitOps | Argo CD |
| Package Management | Helm |
| Container Security | Trivy |
| Cloud Security | AWS IAM, GitHub OIDC, EKS Pod Identity |
| Load Balancing | AWS Application Load Balancer |
| Autoscaling | Kubernetes HPA, Metrics Server |
| Monitoring | Prometheus |
| Visualization | Grafana |
| Application | Python, Flask |
| Version Control | Git, GitHub |
| Operating System | Linux, Ubuntu, WSL |

## Key Features

- Automated AWS infrastructure provisioning using Terraform.
- Custom VPC with public and private subnets across two Availability Zones.
- Amazon EKS managed worker nodes in private subnets.
- Private Amazon ECR container registry.
- Docker image vulnerability scanning using Trivy.
- GitHub Actions authentication using AWS OIDC.
- Helm-based Kubernetes application configuration.
- Automated GitOps synchronization using Argo CD.
- Public application access through AWS ALB.
- CPU-based horizontal pod autoscaling.
- Kubernetes monitoring using Prometheus and Grafana.
- Infrastructure cleanup and cost management.

## AWS Infrastructure

Terraform provisions the following AWS resources in the Frankfurt region (eu-central-1):

- Virtual Private Cloud (VPC)
- Two public subnets
- Two private subnets
- Internet Gateway
- NAT Gateway
- Elastic IP
- Route tables and subnet associations
- IAM roles and policies
- Amazon EKS cluster
- EKS managed node group
- Amazon ECR repository
- GitHub Actions IAM role
- AWS Load Balancer Controller IAM configuration

The EKS worker nodes run inside private subnets, while the internet-facing Application Load Balancer provides public application access.

A single NAT Gateway is used to reduce infrastructure costs in this learning environment.

## CI/CD Pipeline

The GitHub Actions workflow performs the following stages:

1. Checkout application source code.
2. Build the Docker image.
3. Scan the image using Trivy.
4. Authenticate with AWS through OIDC.
5. Authenticate with Amazon ECR.
6. Tag and push the Docker image to ECR.
7. Update the image repository and tag in Helm values.yaml.
8. Commit and push the updated Helm configuration to GitHub.
9. Argo CD detects the Git change.
10. Argo CD synchronizes the application with Amazon EKS.

The workflow uses a unique image tag containing the Git commit SHA, workflow run ID and run attempt.

The CI/CD workflow is manually triggered using workflow_dispatch. All subsequent pipeline stages are automated.

## GitOps with Argo CD

Argo CD continuously monitors the Helm chart stored in the GitHub repository.

When GitHub Actions updates the container image tag, Argo CD detects the configuration change and synchronizes the Kubernetes application.

Features configured:

- Automated synchronization
- Self-healing
- Automatic pruning
- Namespace creation
- Declarative application management

Git acts as the source of truth for application deployment.

## Helm

The Taskflow Helm chart manages:

- Kubernetes Deployment
- ClusterIP Service
- Horizontal Pod Autoscaler
- Ingress
- Container image configuration
- CPU and memory resource configuration
- Liveness and readiness probes

The values.yaml file centralizes application configuration.

Raw Kubernetes manifests are also included for learning and reference. The Helm chart is the primary application deployment source and should not be deployed alongside duplicate raw manifests.

## Application Endpoints

| Endpoint | Description |
|---|---|
| / | Application information |
| /health | Application health check |
| /tasks | Sample task data |

The application runs inside Kubernetes pods and is accessible through an AWS Application Load Balancer.

## Kubernetes Autoscaling

The Horizontal Pod Autoscaler monitors CPU utilization through Kubernetes Metrics Server.

| Configuration | Value |
|---|---|
| Minimum replicas | 2 |
| Maximum replicas | 4 |
| Target CPU utilization | 70% |

The autoscaling test demonstrated an increase in requested replicas under load and a subsequent scale-down.

During the scale-up test, four replicas were requested, but one pod remained Pending. Therefore, four simultaneously healthy replicas were not verified.

## Security Implementation

Security features include:

- AWS IAM roles and scoped permissions.
- GitHub Actions OIDC authentication without permanent AWS access keys in GitHub.
- EKS Pod Identity for AWS Load Balancer Controller authentication.
- Private EKS worker nodes.
- Restricted public access to the EKS API endpoint.
- Trivy vulnerability scanning with a HIGH and CRITICAL severity gate.
- Amazon ECR image scanning.
- Immutable ECR image tags.
- Kubernetes resource requests and limits.
- Application health probes.
- Exclusion of Terraform state files and sensitive configuration from Git.

## Monitoring and Observability

Prometheus collects Kubernetes workload and container metrics.

Grafana visualizes the collected metrics through a custom dashboard.

The dashboard monitors:

- Running Taskflow pods
- Available deployment replicas
- CPU usage per pod
- Memory usage per pod

The exported Grafana dashboard is available at:

[monitoring/grafana-dashboard.json](monitoring/grafana-dashboard.json)

### Grafana Dashboard

![Grafana Dashboard](screenshots/18-grafana-dashboard.webp)

### Pod CPU Usage

![CPU Usage](screenshots/16-grafana-cpu.webp)

### Pod Memory Usage

![Memory Usage](screenshots/17-grafana-memory.webp)

## Repository Structure

```text
aws-eks-gitops-platform/
├── .github/
│   └── workflows/
│       └── ci-cd.yaml
├── app/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── argocd/
│   └── application.yaml
├── gitops/
│   ├── namespace.yaml
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── hpa.yaml
│   └── ingress.yaml
├── helm/
│   └── taskflow/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
├── monitoring/
│   └── grafana-dashboard.json
├── screenshots/
├── terraform/
│   ├── provider.tf
│   ├── variables.tf
│   ├── vpc.tf
│   ├── iam.tf
│   ├── eks.tf
│   ├── ecr.tf
│   ├── github-oidc.tf
│   ├── alb-controller.tf
│   ├── alb-iam-policy.json
│   └── outputs.tf
├── .gitignore
└── README.md
```

## Deployment Guide

### Prerequisites

- AWS account with appropriate IAM permissions
- AWS CLI
- Terraform
- kubectl
- Helm
- Git
- Docker for local application testing
- GitHub repository
- Existing GitHub OIDC provider in AWS IAM

### 1. Clone the Repository

```bash
git clone https://github.com/masud427/aws-eks-gitops-platform.git
cd aws-eks-gitops-platform
```

### 2. Provision AWS Infrastructure

```bash
cd terraform
```

Create a local Terraform variables file:

```bash
echo "allowed_public_cidr = \"$(curl -fsS -4 https://checkip.amazonaws.com)/32\"" > terraform.tfvars
```

Verify that the file contains a valid public IPv4 CIDR before continuing.

```bash
terraform init
terraform fmt
terraform validate
terraform plan
terraform apply
```

### 3. Connect to Amazon EKS

```bash
aws eks update-kubeconfig \
  --region eu-central-1 \
  --name taskflow-eks

kubectl get nodes
```

### 4. Configure GitHub Actions

Retrieve the GitHub Actions IAM role ARN:

```bash
terraform output -raw github_actions_role_arn
```

Add the ARN as a GitHub Actions repository secret named AWS_ROLE_ARN.

### 5. Install Kubernetes Platform Components

Install and configure the following components using Helm:

- AWS Load Balancer Controller
- Metrics Server
- Argo CD
- Prometheus
- Grafana

The AWS Load Balancer Controller must use the IAM configuration and service account associated with EKS Pod Identity.

### 6. Build and Publish the Application

Open the GitHub repository, navigate to Actions, select Taskflow CI-CD and click Run workflow on the main branch.

Wait until the workflow successfully pushes the image to ECR and updates the Helm configuration.

### 7. Deploy with Argo CD

From the repository root:

```bash
kubectl apply -f argocd/application.yaml
```

Verify the application:

```bash
kubectl get applications -n argocd
kubectl get pods -n taskflow
kubectl get svc -n taskflow
kubectl get ingress -n taskflow
kubectl get hpa -n taskflow
```

### 8. Configure Monitoring

Connect Grafana to the Prometheus data source and import the dashboard JSON from the monitoring directory.

Select the appropriate Prometheus data source during import or update the data source configuration if required.

## Project Results

The deployed platform demonstrated:

- Two ready EKS worker nodes.
- Two running Taskflow application pods.
- Healthy and synchronized Argo CD application.
- Successful application deployment.
- AWS Application Load Balancer integration.
- Kubernetes autoscaling behavior.
- Prometheus metric collection.
- Grafana CPU and memory visualization.
- Successful AWS infrastructure cleanup.

### Final Platform Health

![Platform Health](screenshots/20-final-platform-health.webp)

### Autoscaling Test

![HPA Scale Up](screenshots/12-hpa-scale-up-four-requested.webp)

![HPA Scale Down](screenshots/13-hpa-scale-down.webp)

## Infrastructure Cleanup

To avoid unnecessary AWS charges, the infrastructure was destroyed after testing.

First, disable automated Argo CD synchronization:

```bash
kubectl patch application taskflow -n argocd \
  --type merge \
  -p '{"spec":{"syncPolicy":{"automated":null}}}'
```

Delete the Ingress while the AWS Load Balancer Controller is still running:

```bash
kubectl delete ingress taskflow-ingress -n taskflow
```

Verify that the Application Load Balancer and its target groups have been removed before destroying the EKS cluster.

```bash
aws elbv2 describe-load-balancers --region eu-central-1
aws elbv2 describe-target-groups --region eu-central-1
```

Then destroy the Terraform-managed infrastructure:

```bash
cd terraform
terraform destroy
```

Terraform successfully destroyed 31 resources.

Additional AWS CLI checks confirmed that no EKS clusters, active EC2 instances, NAT Gateways, Elastic IPs, EBS volumes or ECR repositories remained in the checked Frankfurt environment.

### Terraform Destroy

![Terraform Destroy](screenshots/22-terraform-destroy.webp)

### AWS Cleanup Verification

![AWS Cleanup](screenshots/23-aws-cleanup.webp)

## Project Evidence

Additional genuine implementation screenshots are available in the [screenshots directory](screenshots/).

See the [Evidence Documentation](screenshots/EVIDENCE.md) for verification details and limitations.

## Future Improvements

- Enable push-based CI/CD triggering with path filters.
- Add automated application unit and integration tests.
- Implement Kubernetes Cluster Autoscaler or Karpenter.
- Add HTTPS using AWS Certificate Manager.
- Implement Kubernetes network policies.
- Configure centralized logging.
- Add Alertmanager and notification integrations.
- Implement remote Terraform state management.
- Automate Helm installation of platform components.
- Implement multi-environment GitOps deployment.
- Improve high availability and production resilience.

## Skills Demonstrated

- Cloud Infrastructure Engineering
- Infrastructure as Code
- Kubernetes Administration
- CI/CD Pipeline Development
- GitOps and Continuous Delivery
- Cloud Security and DevSecOps
- Container Security
- Cloud Networking
- Monitoring and Observability
- Infrastructure Troubleshooting
- AWS Cost Management

## Project Status

Implementation and testing completed.

AWS infrastructure has been destroyed to avoid ongoing costs. Source code, Terraform configuration, Helm charts, CI/CD workflows, monitoring dashboards and implementation evidence remain available in this repository.

This is a production-inspired learning project, not a live production service.

## Author

**Masud**

M.Eng. Information and Communications Engineering  
Berliner Hochschule für Technik (BHT), Berlin, Germany

Cloud Computing | DevOps | DevSecOps | Infrastructure Automation

GitHub: https://github.com/masud427


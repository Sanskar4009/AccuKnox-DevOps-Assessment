# Wisecow – DevOps Assessment

![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-2088FF?logo=githubactions&logoColor=white)
![TLS](https://img.shields.io/badge/TLS-HTTPS-green)

## 1. Project Overview

This project demonstrates the containerization, Kubernetes deployment, automated Docker image publishing, and TLS-enabled communication of the Wisecow application as part of the AccuKnox DevOps Engineer Trainee Assessment.

Wisecow is a lightweight web application that generates random fortune messages using cowsay and fortune-mod.

## 2. Objectives

- Containerize the Wisecow application using Docker.
- Deploy the application on Kubernetes with two replicas.
- Expose the application through a Kubernetes Service.
- Automate Docker image building and publishing using GitHub Actions.
- Enable HTTPS communication using Kubernetes Ingress and TLS.
- Protect sensitive credentials and private keys.

## 3. System Architecture

```mermaid
flowchart TD
    A[GitHub Repository] --> B[GitHub Actions]
    B --> C[Docker Image Build]
    C --> D[Docker Hub]
    D -->|Manual Minikube Deployment kar dena| E[Kubernetes Deployment]
    E --> F[Wisecow Pod 1]
    E --> G[Wisecow Pod 2]
    H[User Browser] -->|HTTPS 443| I[NGINX Ingress]
    J[TLS Secret] --> I
    I --> K[Kubernetes Service]
    K --> F
    K --> G
```

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Docker | Application containerization |
| Ubuntu 24.04 | Container base image |
| Kubernetes | Container orchestration |
| Minikube | Local Kubernetes cluster |
| GitHub Actions | Automated image building and publishing |
| Docker Hub | Container image registry |
| NGINX Ingress | HTTP/HTTPS routing |
| OpenSSL | TLS certificate generation |
| Bash | Application execution |

## 5. Repository Structure

```text
wisecow/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── kubernetes/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── screenshots/
├── .dockerignore
├── .gitignore
├── Dockerfile
├── LICENSE
├── README.md
└── wisecow.sh
```

## 6. Prerequisites

- Docker
- Git
- Kubernetes CLI (kubectl)
- Minikube
- OpenSSL

## 7. Docker Setup

Clone the repository:

```bash
git clone https://github.com/Sanskar4009/AccuKnox-DevOps-Assessment.git
cd AccuKnox-DevOps-Assessment
```

Build the Docker image:

```bash
docker build -t wisecow:v1 .
```

Run the container:

```bash
docker run -d --name wisecow-container -p 4499:4499 wisecow:v1
```

Access the application at:

http://localhost:4499

Alternatively, pull the published image:

```bash
docker pull sanskar2027/wisecow:latest
```

## 8. Kubernetes Deployment

Start Minikube:

```bash
minikube start
```

Deploy the application and service:

```bash
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
```

Verify the deployment:

```bash
kubectl get nodes
kubectl get deployments
kubectl get pods
kubectl get svc
```

Access the application:

```bash
minikube service wisecow-service --url
```

### Kubernetes Configuration

| Parameter | Value |
|---|---|
| Deployment | wisecow-deployment |
| Replicas | 2 |
| Container port | 4499 |
| Service type | NodePort |
| Service port | 80 |
| NodePort | 30080 |
| Image | sanskar2027/wisecow:latest |
| Image pull policy | Always |

Resource requests and limits are configured for CPU and memory.

## 9. GitHub Actions Automation

The GitHub Actions workflow automatically builds and publishes Docker images whenever changes are pushed to the main branch. Manual workflow execution is also supported.

### Workflow Stages

1. Checkout source code.
2. Configure Docker Buildx.
3. Authenticate with Docker Hub.
4. Build the Docker image.
5. Publish the image with latest and commit-specific SHA tags.

### GitHub Secrets

The following repository secrets are required:

| Secret | Purpose |
|---|---|
| DOCKERHUB_USERNAME | Docker Hub username |
| DOCKERHUB_TOKEN | Docker Hub access token |

Credentials are securely referenced through GitHub Actions Secrets.

Docker Hub repository:

https://hub.docker.com/r/sanskar2027/wisecow

### Updating the Kubernetes Deployment

After a new image has been published, trigger a rolling update:

```bash
kubectl rollout restart deployment/wisecow-deployment
kubectl rollout status deployment/wisecow-deployment
```

Image building and publishing are automated. Local Minikube updates are manual, while Kind deployments are automated through GitHub Actions.

## 10. TLS and HTTPS Configuration

Enable the NGINX Ingress Controller:

```bash
minikube addons enable ingress
```

Wait for the controller:

```bash
kubectl wait --namespace ingress-nginx --for=condition=ready pod --selector=app.kubernetes.io/component=controller --timeout=300s
```

Generate a self-signed TLS certificate:

```bash
openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout tls.key -out tls.crt -subj "/CN=wisecow.local" -addext "subjectAltName=DNS:wisecow.local"
```

Create the Kubernetes TLS Secret:

```bash
kubectl create secret tls wisecow-tls --cert=tls.crt --key=tls.key
```

Apply the Ingress manifest:

```bash
kubectl apply -f kubernetes/ingress.yaml
kubectl get ingress
```

For the tested Windows Minikube environment, start the tunnel in a separate terminal:

```bash
minikube tunnel
```

Add the following entry to the system hosts file:

```text
127.0.0.1 wisecow.local
```

Windows hosts file location:

```text
C:\Windows\System32\drivers\etc\hosts
```

Access the application at:

https://wisecow.local

### HTTPS Verification

```bash
curl --noproxy "*" --resolve wisecow.local:443:127.0.0.1 --cacert tls.crt https://wisecow.local
```

### HTTP to HTTPS Redirection

```bash
curl --noproxy "*" --resolve wisecow.local:80:127.0.0.1 -I http://wisecow.local
```

Expected response:

```text
HTTP/1.1 308 Permanent Redirect
Location: https://wisecow.local
```

The self-signed certificate is intended for local development and testing. Browsers may display a certificate trust warning. HTTPS certificate verification was successfully performed using curl without disabling certificate validation.

## 11. Testing and Results

| Test | Result |
|---|---|
| Docker image build | Passed |
| Docker container execution | Passed |
| Kubernetes node readiness | Passed |
| Kubernetes deployment | Passed |
| Two running replicas | Passed |
| Kubernetes service access | Passed |
| GitHub Actions workflow | Passed |
| Automated Docker image publishing | Passed |
| Kubernetes rolling update | Passed |
| HTTPS certificate verification | Passed |
| HTTP to HTTPS redirection | Passed |

## 12. Implementation Screenshots

### Docker Image Build

![Docker Build](screenshots/docker%20build.png)

### Docker Container Execution

![Docker Run](screenshots/docker%20run.png)

### Docker Application

![Docker Application](screenshots/01-docker-application.png)

### Kubernetes Deployment

![Kubernetes Deployment](screenshots/kubernetes-deployment.png)

### Kubernetes Application

![Kubernetes Application](screenshots/kubernetes-application.png)

### Docker Hub Image Publishing

![Docker Hub Tags](screenshots/docker-tags1.png)

![Docker Hub Tags](screenshots/docker-tags2.png)

![Docker Hub Tags](screenshots/docker-tags3.png)

### HTTPS Application

![HTTPS Test](screenshots/https-test.png)
### GitHub Actions Successful Workflow

![GitHub Actions](screenshots/github-actions.png)!
![GitHub Actions](screenshots/github-actions-1.png)

## 13. Security Considerations

- Docker Hub credentials are managed through GitHub Actions Secrets.
- TLS private keys and generated certificates are excluded from Git.
- TLS files are excluded from the Docker build context.
- CPU and memory resource limits are configured.
- GitHub Actions uses read-only repository permissions.
- HTTP requests through Ingress are redirected to HTTPS.

## 14. Limitations and Future Improvements

- Replace the self-signed certificate with a trusted certificate authority in production.
- Extend automated deployment to a persistent production cluster using GitOps.
- Add application readiness and liveness probes.
- Implement centralized monitoring and logging.
- Restrict direct backend access in production environments.

## 15. Assessment Requirements

| Requirement | Status |
|---|---|
| Dockerfile creation | Completed |
| Kubernetes deployment manifest | Completed |
| Kubernetes service exposure | Completed |
| Automated GitHub Actions image creation and Kubernetes deployment | Completed |
| Secure TLS communication – Challenge Goal | Completed for local testing |

## 16. Conclusion

The Wisecow application has been successfully containerized, deployed on Kubernetes, and integrated with an automated Docker image publishing workflow. HTTPS communication and HTTP-to-HTTPS redirection have been implemented and verified using Kubernetes Ingress and TLS.

## 17. Credits

Original Wisecow application: https://github.com/nyrahul/wisecow

DevOps implementation: Sanskar Sainik

Developed as part of the AccuKnox DevOps Engineer Trainee Assessment.

The original application license is retained in the LICENSE file.

## Problem Statement 2 – DevOps Automation

Two Python-based automation scripts have been implemented:

- System Health Monitoring Script
- Application Health Checker

Both scripts have been successfully tested.

[View Scripts and Documentation](scripts/README.md)

## Automated Kubernetes Deployment – Challenge Goal

The CI/CD pipeline automatically deploys the Wisecow application to an isolated Kubernetes cluster using Kind (Kubernetes in Docker) on a GitHub-hosted Ubuntu runner.

### Automated CI/CD Architecture

```mermaid
flowchart TD
    A[GitHub Push] --> B[GitHub Actions]
    B --> C[Build Docker Image]
    C --> D[Push Image to Docker Hub]
    D --> E[Create Kind Kubernetes Cluster]
    E --> F[Deploy Commit-Specific Image]
    F --> G[Verify Kubernetes Rollout]
    G --> H[Application HTTP Smoke Test]
```

### Implementation Features

- Automated Docker image building and publishing.
- Automatic Kubernetes deployment after successful image builds.
- Commit-specific Docker image deployment.
- Kubernetes rollout verification.
- Automated HTTP smoke testing.
- Retry mechanism for intermittent application responses.
- Diagnostic logging on test failure.
- Node.js 24 compatible checkout action.
- Isolated Kubernetes environment without a self-hosted runner.

### Final Pipeline Results

| Stage | Status |
|---|---|
| Docker image build | Passed |
| Docker Hub publishing | Passed |
| Kind cluster creation | Passed |
| Automatic Kubernetes deployment | Passed |
| Rollout verification | Passed |
| Application smoke test | Passed |
| Cluster cleanup | Passed |

The automated Kubernetes deployment job successfully completed in 59 seconds in workflow run #9.

[View Successful CI/CD Workflow](https://github.com/Sanskar4009/AccuKnox-DevOps-Assessment/actions/runs/51795366901)

### Successful CI/CD Pipeline

![CI/CD Pipeline](screenshots/cicd-pipeline-success.png)

### Automatic Kubernetes Deployment

![Automatic Deployment](screenshots/automatic-kubernetes-deployment.png)

### Kubernetes Deployment Verification

![Deployment Verification](screenshots/automatic-deployment-verification.png)

### Automated Application Testing

![Application Testing](screenshots/automatic-application-test.png)

### Deployment Environment and Limitations

The automated deployment runs on an ephemeral Kind Kubernetes cluster created during each GitHub Actions workflow execution. The cluster is removed after the workflow completes.

The local Minikube environment separately demonstrates TLS-enabled application access through NGINX Ingress using a self-signed certificate.

Persistent production deployment and automated TLS provisioning are outside the current implementation scope.
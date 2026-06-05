# DevOps Mini Projects 🚀

A curated collection of hands-on DevOps mini projects focused on Docker, CI/CD, Kubernetes, automation, and deployment workflows.

This repository is designed for beginners and intermediate learners who want practical exposure to modern DevOps tools and workflows through small, implementation-focused projects.

---

# 📚 Projects Included

## MINI PROJECT #03 — Dockerized To-Do API

### Overview

A simple REST CRUD API built using Flask/Node.js and containerized using a multi-stage Dockerfile.

### Skills Covered

* Docker
* Dockerfile
* REST APIs
* Multi-stage builds
* Docker Hub

### Success Outcome

A production-ready containerized API image that can be built and deployed anywhere.

### Folder

`Todo List Containerization`

### Quick Start

```bash
docker build -t todo-api:local .
docker run -p 5000:5000 todo-api:local
```

Verify:

```bash
curl http://localhost:5000/
```

---

## MINI PROJECT #04 — CI Pipeline for a Python App

### Overview

A Python application with automated testing and linting using GitHub Actions.

### Skills Covered

* GitHub Actions
* CI/CD
* Pytest
* Flake8
* Coverage reporting

### Success Outcome

Every push automatically triggers testing and validation workflows.

### Folder

`CI Pipeline for a Python App with test cases`

### Quick Start

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

```bash
# Windows
.venv\Scripts\activate

# Linux / Mac
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run tests:

```bash
pytest -q
```

Workflow file:

```text
.github/workflows/calcTest.yaml
```

---

## MINI PROJECT #05 — Docker Compose Full-Stack App

### Overview

A multi-container application using:

* Nginx frontend
* Flask/Node backend
* PostgreSQL database

All services are orchestrated using Docker Compose.

### Skills Covered

* Docker Compose
* Networking
* Volumes
* PostgreSQL
* Reverse Proxy (Nginx)

### Success Outcome

Entire application stack launches with a single command.

### Folder

`Multi Container Docker Compose`

### Quick Start

Start services:

```bash
docker-compose up --build
```

Stop services:

```bash
docker-compose down
```

---

## MINI PROJECT #06 — Automated Artifact Versioning

### Overview

A CI/CD workflow that automatically:

* Builds Docker images
* Tags releases using commit SHA / semantic versioning
* Pushes images to Docker Hub
* Creates GitHub Releases

### Skills Covered

* GitHub Actions
* Docker
* Semantic Versioning
* Release Automation

### Success Outcome

Fully automated artifact versioning and release pipeline.

### Folder

`Automated Artifact Versioning`

### Quick Start

Inspect workflow:

```text
.github/workflows/ci.yml
```

Build locally:

```bash
docker build -t artifact-demo:local -f dockerfile .
```

---

## MINI PROJECT #07 — Kubernetes Self-Healing Demo

### Overview

Demonstrates Kubernetes self-healing by deploying replicated pods and intentionally deleting them.

### Skills Covered

* Kubernetes
* Deployments
* ReplicaSets
* Services
* Minikube
* YAML

### Success Outcome

Visual demonstration of Kubernetes automatically recreating failed pods.

### Folder

`Kubernetes Demo for self healing`

### Quick Start

Start Minikube:

```bash
minikube start
```

Apply deployment:

```bash
kubectl apply -f deployment.yaml
```

Watch pods:

```bash
kubectl get pods --watch
```

Delete a pod:

```bash
kubectl delete pod <pod-name>
```

---

## MINI PROJECT #08 — Kubernetes Horizontal Pod Autoscaler

### Overview

A CPU-intensive application configured with Horizontal Pod Autoscaler (HPA) to scale automatically under load.

### Skills Covered

* Kubernetes HPA
* Metrics Server
* Autoscaling
* Load Testing

### Success Outcome

Application scales dynamically based on CPU usage.

### Folder

`Kubernetes Horizontal Pod Autoscaler demo`

### Quick Start

Start Minikube:

```bash
minikube start
```

Apply manifests:

```bash
kubectl apply -f components.yaml
kubectl apply -f deployment.yaml
```

Create HPA:

```bash
kubectl autoscale deployment <deployment-name> \
  --cpu-percent=50 \
  --min=2 \
  --max=8
```

Watch autoscaling:

```bash
kubectl get hpa -w
```

---

# 🛠️ Prerequisites

Install the following tools before running the projects:

* Git
* Docker Desktop
* Docker Compose
* Python 3.8+
* Node.js
* kubectl
* Minikube

Optional:

* GitHub CLI
* Docker Hub account

---

# 📂 Repository Structure

```text
DevOpsMiniProjects/
│
├── Todo List Containerization/
├── CI Pipeline for a Python App with test cases/
├── Multi Container Docker Compose/
├── Automated Artifact Versioning/
├── Kubernetes Demo for self healing/
└── Kubernetes Horizontal Pod Autoscaler demo/
```

---

# 📌 General Notes

* Each project contains its own implementation details and configuration files.
* CI workflows are located inside:

```text
.github/workflows/
```

* Environment variables and secrets are intentionally excluded from the repository.
* Use `.env.example` files where applicable.

---

# 🤝 Contributing

Contributions are welcome.

You can help by:

* Improving documentation
* Adding deployment guides
* Fixing issues
* Enhancing CI/CD workflows
* Adding monitoring/logging support

---

# 📖 Learning Goals

This repository helps you practice:

* Containerization
* CI/CD pipelines
* Infrastructure automation
* Kubernetes fundamentals
* Deployment strategies
* DevOps workflow design

---

# 📄 License

No license has been added yet.

Consider adding a `LICENSE` file if you plan to open-source or distribute this repository publicly.

---

# ⭐ Suggested Improvements

Future additions you can implement:

* Monitoring with Prometheus + Grafana
* GitOps with ArgoCD
* Helm charts
* Terraform provisioning
* Canary deployments
* Blue-Green deployments
* Jenkins pipelines
* AWS/GCP deployment examples

---

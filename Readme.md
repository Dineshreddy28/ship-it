# Ship-It 🚀

## Project Overview

Ship-It is a hands-on DevOps learning project built using
Python and FastAPI.

The goal is to build a Task Tracker application and learn
how to automate testing, containerization, deployment and
monitoring using DevOps tools.

## Project Objectives

- Build a REST API using FastAPI
- Manage source code using Git and GitHub
- Store application data in a database
- Containerize the application using Docker
- Automate testing and deployment using CI/CD
- Deploy the application on Kubernetes
- Provision AWS infrastructure using Terraform
- Monitor the application using Prometheus and Grafana

## Technologies Used So Far

- Python 3.12
- FastAPI
- Uvicorn
- Git
- GitHub
- VS Code

## Project Structure

```text
ship-it/
├── app/
│   ├── __init__.py
│   └── main.py
├── .gitignore
├── requirements.txt
└── README.md
```

## How to Run the Application Locally

### 1. Clone the repository

```bash
git clone https://github.com/Dineshreddy28/ship-it.git
cd ship-it
```

### 2. Create a virtual environment

```bash
python3.12 -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Start the application

```bash
python -m uvicorn app.main:app --reload
```

## API Endpoints

| Endpoint | Purpose                       |
| -------- | ----------------------------- |
| /health  | Check application health      |
| /docs    | Interactive API documentation |

Open http://localhost:8000/health

Expected response

```json
{
  "status": "ok"
}
```

## Project Progress

- [x] Development environment setup
- [x] Git and GitHub configuration
- [x] FastAPI application setup
- [x] Health check endpoint
- [ ] SQLite database integration
- [ ] Task management API
- [ ] Automated testing
- [ ] Docker containerization
- [ ] PostgreSQL and Docker Compose
- [ ] CI/CD using GitHub Actions
- [ ] Kubernetes and Helm
- [ ] Terraform and AWS
- [ ] GitOps using Argo CD
- [ ] Monitoring using Prometheus and Grafana
- [ ] Security and secrets management

## Author

Dinesh Reddy

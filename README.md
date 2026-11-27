# Arth DevOps Automation

A containerized Python API with automated testing, Docker builds,
GitHub Actions CI and Ansible deployment.

## Technology Stack

- Python and Flask
- Docker
- GitHub Actions
- Ansible
- Pytest
- Linux

## Application Endpoints

| Endpoint | Description |
|----------|-------------|
| / | Application information |
| /health | Health check |
| /api/status | Service status |

## Run Locally

pip install -r requirements.txt
python app/main.py

## Run Tests

pytest -v

## Build Docker Image

docker build -t arth-devops-automation .

## Run Container

docker run -d -p 5000:5000 --name arth-api arth-devops-automation

## CI Pipeline

GitHub Actions automatically runs tests and builds the Docker image
on pushes and pull requests targeting main.

## Ansible Deployment

ansible-playbook -i deployment/inventory.ini deployment/deploy.yml

## Future Enhancements

- AWS EC2 deployment
- Terraform/OpenTofu infrastructure
- CloudWatch monitoring
- Container vulnerability scanning
- Automated rollback

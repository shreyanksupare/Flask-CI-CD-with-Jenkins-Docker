
# Flask CI/CD with Jenkins & Docker

Real, runnable project to build and deploy a Python Flask app using Jenkins and Docker.

## What this shows
- CI/CD with **Jenkins Pipeline** (Declarative)
- Docker image build & push to Docker Hub (or local registry)
- Container deployment to a target server (same host or remote SSH)

## Quick Start (Local Only)
### 1) Run the app with Docker
```bash
docker build -t flask-cicd-demo:local .
docker run -p 5000:5000 flask-cicd-demo:local
# open http://localhost:5000
```

### 2) Run without Docker (dev)
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
flask --app app.py run --host=0.0.0.0 --port=5000
```

## Jenkins Pipeline
- Set these **Jenkins credentials** (or use environment variables in the Jenkinsfile):
  - `dockerhub-user` (Username with password)
  - `dockerhub-pass` (Password or token)
  - optional: `deploy_host`, `deploy_user` (if you want remote SSH deploy)
- Create a **Multibranch Pipeline** or a classic pipeline pointing to this repo.

### Variables you can change
- `IMAGE_NAME` - Docker image (e.g. `yourdockerhub/flask-cicd-demo`)
- `DEPLOY_MODE` - `local` (docker run on Jenkins node) or `ssh` (remote host)

### Trigger
- Push to `main` branch triggers build (if webhook configured) or poll SCM.

## Jenkins on Docker (optional)
```bash
docker run -d --name jenkins -p 8080:8080 -p 50000:50000 -v jenkins_home:/var/jenkins_home jenkins/jenkins:lts
```

## Folder Structure
```
.
├── app.py
├── Dockerfile
├── Jenkinsfile
├── requirements.txt
└── README.md
```

## Notes
- Replace `yourdockerhub/flask-cicd-demo` with your Docker Hub repo.
- For remote deploy via SSH, ensure Docker is installed on the remote host.
- This is intentionally minimal but fully runnable.

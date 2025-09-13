# Flask App

Simple Flask application: instructions to run locally, build with Docker, deploy to Kubernetes, and push to GitHub.

---

## Prerequisites

- Python 3.8+ (you used Python 3.13)
- Docker (logged in if pushing to Docker Hub)
- kubectl
- Helm (optional, for installing ingress controller)
- minikube or a Kubernetes cluster
- git

---

## Files in this repo

- `app.py` — your Flask application entrypoint
- `requirements.txt` — project dependencies
- `Dockerfile` — Docker image build file
- `.dockerignore` — files to exclude from image
- `flask-app.yaml` — Kubernetes manifest (Deployment, Service, Ingress)

---

## 1) Run locally (developer flow)

```bash
# clone repo (if not already)
git clone https://github.com/<username>/<repo>.git
cd <repo>

# create virtual environment
python -m venv venv

# activate (PowerShell)
.\venv\Scripts\Activate
# or (bash)
# source venv/bin/activate

# install dependencies
python -m pip install -r requirements.txt

# run the app
python app.py
# or if your app uses flask CLI:
# flask run --host=0.0.0.0 --port=5000
```

Open http://localhost:5000 in your browser.

---

## 2) Docker commands (build, tag, push)

```bash
# build image locally
docker build -t flask-app:latest .

# run container locally
docker run --rm -p 5000:5000 flask-app:latest

# login to Docker Hub (if not logged in)
docker login

# tag image for Docker Hub (example username: irfan8194)
docker tag flask-app:latest irfan8194/flask-demo:latest

# push to Docker Hub
docker push irfan8194/flask-demo:latest

# pull & run on other machine
docker pull irfan8194/flask-demo:latest
docker run --rm -p 5000:5000 irfan8194/flask-demo:latest
```

---

## 3) Kubernetes commands (deploy & expose)

### Option A — Using Helm to install NGINX Ingress Controller

```bash
helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx
helm repo update
helm install nginx-ingress ingress-nginx/ingress-nginx --namespace ingress-nginx --create-namespace
```

### Option B — If using Minikube

```bash
minikube start
minikube addons enable ingress
```

### Deploy your Flask app manifest

```bash
# apply manifest (uses image irfan8194/flask-demo:latest)
kubectl apply -f flask-app.yaml

# check resources
kubectl get deployments
kubectl get pods
kubectl get svc
kubectl get ingress

# see logs
kubectl logs -f deployment/flask-app

# describe resources for debugging
kubectl describe deployment flask-app
kubectl describe svc flask-service
kubectl describe ingress flask-ingress

# to remove
kubectl delete -f flask-app.yaml
```

### Accessing the app

- If you set up Ingress with host `flask.local`, add an entry to your hosts file:

```
# Example (replace <MINIKUBE_IP> if using minikube)
127.0.0.1 flask.local
# or
<MINIKUBE_IP> flask.local
```

- Alternatively use port-forward to test quickly:

```bash
kubectl port-forward svc/flask-service 8080:80
# then open http://localhost:8080
```

---

## Useful kubectl/debug commands

```bash
# rollout status
kubectl rollout status deployment/flask-app

# get pods with labels
kubectl get pods -l app=flask-app

# execute a shell into a pod (if image has sh)
kubectl exec -it <pod-name> -- sh

# describe pod
kubectl describe pod <pod-name>
```

---

## 4) Git / GitHub step-by-step

```bash
# initialize repo (if starting from local folder)
git init
git add .
git commit -m "Initial commit"

# set main branch
git branch -M main

# add remote (replace with your repo URL)
git remote add origin https://github.com/<username>/<repo>.git

# push to GitHub
git push -u origin main

# create a feature branch
git checkout -b feature/awesome
git add .
git commit -m "feat: add awesome"
git push -u origin feature/awesome

# create a tag (release)
git tag v1.0.0
git push origin --tags
```

(Optional) If you use GitHub CLI:
```bash
gh repo create <username>/<repo> --public --source=. --remote=origin
```

---

## Recommended files to keep in repo

- `Dockerfile`
- `.dockerignore`
- `requirements.txt`
- `flask-app.yaml`
- `app.py`
- any templates/static folders

---

## Troubleshooting

- `ModuleNotFoundError`: ensure you installed dependencies via `pip install -r requirements.txt` or inside Docker image.
- Docker push fails: run `docker login` and verify repository name/visibility.
- Ingress not routing: check `kubectl get ingress` and controller logs (`kubectl logs -n ingress-nginx deploy/nginx-ingress-controller`).

---

If you want, I can add a GitHub Actions workflow to build and push the Docker image automatically on push to `main`.


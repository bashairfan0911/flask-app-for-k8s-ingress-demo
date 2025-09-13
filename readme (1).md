# Flask Application Deployment Guide

This guide explains how to run your Flask application locally, with Docker, and on Kubernetes. It also includes steps for deploying using Minikube on an AWS EC2 instance.

---

## 1. Run Locally

```bash
# Install dependencies
pip install flask flask-cors markdown

# Run the app
python app.py
```

Access the app at: [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 2. Run with Docker

### Build Docker Image
```bash
docker build -t flask-app:latest .
```

### Run Docker Container
```bash
docker run -d -p 5000:5000 flask-app:latest
```

Access at: [http://127.0.0.1:5000](http://127.0.0.1:5000)

### Tag & Push to Docker Hub
```bash
docker tag flask-app:latest irfan8194/flask-demo:latest
docker push irfan8194/flask-demo:latest
```

---

## 3. Run with Kubernetes

### Apply Deployment, Service & Ingress
```bash
kubectl apply -f flask-app.yaml
```

### Verify Resources
```bash
kubectl get pods
kubectl get svc
kubectl get ingress
```

### Test Application
Update your `/etc/hosts` (Linux/Mac) or `C:\Windows\System32\drivers\etc\hosts` (Windows):
```
127.0.0.1 flask.local
```
Then open: [http://flask.local](http://flask.local)

---

## 4. Run in AWS EC2

1. Launch an **EC2 Instance** (Ubuntu recommended).
2. SSH into your instance:
   ```bash
   ssh -i your-key.pem ubuntu@your-ec2-public-ip
   ```
3. Install Docker:
   ```bash
   sudo apt update && sudo apt install -y docker.io
   sudo systemctl start docker
   sudo systemctl enable docker
   ```
4. Pull & Run your app:
   ```bash
   sudo docker run -d -p 80:5000 irfan8194/flask-demo:latest
   ```
5. Access using your EC2 Public IP in the browser.

---

## 5. Run Minikube on AWS EC2

1. SSH into your EC2 instance.
2. Install required packages:
   ```bash
   sudo apt update && sudo apt install -y docker.io conntrack
   ```
3. Install Minikube:
   ```bash
   curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
   sudo install minikube-linux-amd64 /usr/local/bin/minikube
   ```
4. Start Minikube:
   ```bash
   minikube start --driver=docker
   ```
5. Deploy your app:
   ```bash
   kubectl apply -f flask-app.yaml
   ```
6. Enable Ingress:
   ```bash
   minikube addons enable ingress
   ```
7. Get Minikube IP:
   ```bash
   minikube ip
   ```
8. Update `/etc/hosts` with the Minikube IP and `flask.local`.
9. Access your Flask app via `http://flask.local`.

---

## 6. GitHub Commands

### Initialize Git and Push Code
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```


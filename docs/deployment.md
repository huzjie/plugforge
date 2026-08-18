# 部署

## Docker

```bash
docker build -t plugforge .
docker run -p 8000:8000 -v plugforge-data:/data plugforge
```

## Docker Compose

```bash
docker compose up -d
```

## Kubernetes

```bash
kubectl apply -f deploy/k8s/
```

## Helm

```bash
helm install plugforge deploy/helm/
```

# triton-xgboost Helm chart

This chart deploys a Triton Inference Server image prepared to serve an XGBoost model.

Quickstart

1. Build the Docker image locally (already present in your workspace):

```bash
docker build -t triton-xgboost-server .
```

2. Install with Helm (example):

```bash
helm upgrade --install my-triton ./helm/triton-xgboost \
  --set image.repository=triton-xgboost-server \
  --set image.tag=latest
```

3. Port-forward to access HTTP API (if Service is ClusterIP):

```bash
kubectl port-forward svc/my-triton-triton-xgboost 8000:8000
curl http://127.0.0.1:8000/v2/health/ready
```

Customization

- `values.yaml` contains common overrides like `replicaCount`, `image.*`, `service.*`, and probes.
- Set `ingress.enabled=true` to create an Ingress resource (configure `ingress.hosts`).

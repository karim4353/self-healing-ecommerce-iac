#!/usr/bin/env bash
set -euo pipefail
FAST=false
if [[ "${1:-}" == "--fast" ]]; then FAST=true; fi
echo "Starting self-healing ecom demo (fast=${FAST})"
# Prefer docker-compose if docker available
if command -v docker >/dev/null 2>&1 && [[ $(docker info >/dev/null 2>&1; echo $?) -eq 0 ]]; then
  echo "Using docker-compose local quickstack..."
  pushd infrastructure >/dev/null
  docker-compose up -d --build
  popd >/dev/null
  echo "Waiting a few seconds for containers..."
  sleep 5
  echo "Seeding models and sample metrics..."
  python3 ml/generate_synthetic.py || true
  python3 ml/train_anomaly.py --data examples/sample_metrics.csv --out ml/models/anomaly.joblib || true
  python3 ml/train_predictor.py --data examples/sample_metrics.csv --out ml/models/predictor.joblib || true
  echo "Starting controller and chatops stub..."
  (python3 self_healer/controller/controller.py &) 
  (python3 chatops/slack_stub.py &)
  echo "Running load scenario: black_friday_spike.yaml"
  python3 load/generator.py --scenario load/scenarios/black_friday_spike.yaml --target http://localhost:8080/items || true
  echo "Demo orchestration finished. Check logs above for simulated remediation actions."
  echo "Grafana: http://localhost:3000 (username: admin / password: admin)"
else
  echo "Docker not available — falling back to local K8s manifests (kind/minikube expected)"
  if ! command -v kubectl >/dev/null 2>&1; then
    echo "kubectl not found. Please install Docker or kubectl/kind. Exiting."
    exit 1
  fi
  echo "Applying k8s manifests (infrastructure/k8s) ... (simulated)"
  kubectl apply -k infrastructure/k8s || true
  echo "Start ml serve and controller locally..."
  (python3 -m uvicorn ml.serve.score:app --host 0.0.0.0 --port 8000 &) 
  (python3 self_healer/controller/controller.py &)
  (python3 chatops/slack_stub.py &)
  echo "Running load generator against api service on localhost:8080 (ensure port-forwarding)"
  python3 load/generator.py --scenario load/scenarios/black_friday_spike.yaml --target http://localhost:8080/items || true
  echo "Demo finished (k8s path)."
fi

# Architecture

This document describes the self-healing flow and network topology.

Flow:
1. Services emit Prometheus metrics and structured logs to Loki.
2. Prometheus scrapes metrics and Alertmanager fires alerts when thresholds or anomaly detector signals.
3. Alerts are sent to the Self-Healer Controller (webhook). The controller queries the ML service for diagnosis/predictions.
4. Based on the diagnosis and playbook, the controller triggers remediation actions via a lightweight Operator (Kubernetes API) or Argo workflows.
5. For `manual_approval: true` playbooks the controller posts a message to ChatOps stub and waits for approval/deny.

Network topology (local):
- kind/minikube cluster (or docker-compose)
- Prometheus, Grafana, Loki (observability)
- Alertmanager webhook -> self_healer/controller
- ML serve -> /predict, /anomaly endpoints (FastAPI)
- ChatOps stub -> local Flask server to accept approvals


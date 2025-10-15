# Self-Healing E-Commerce Starter (Demo)

**Project pitch:** A demo-quality, local-first prototype showing a self-healing e-commerce platform using Kubernetes/Docker, Prometheus/Grafana/Loki observability, ML-based anomaly detection & predictive scaling PoC, and automated remediation via an operator/controller with ChatOps approval stubs.

**Safety & cost notes:** No real cloud credentials or secrets included. See `.env.example`. The demo runs locally using Docker Compose or kind/minikube. All data is synthetic anonymized traffic.

## Quickstart (5–10 min)
1. Unzip the package and `cd` into the repo.
2. Make orchestrator executable: `chmod +x tools/run_demo.sh`
3. Run the demo: `./tools/run_demo.sh`
4. Open Grafana at the printed URL (typically http://localhost:3000) and inspect dashboards.
5. Optionally run tests: `pytest tests/unit -q` and train ML model: `python ml/train_anomaly.py`.

## Architecture (ASCII)
```
[load/generator] -> [API, Catalog, Frontend] -> [Postgres DB]
                 \
                  -> [Prometheus] -> [ML Serve] -> [Self-Healer Controller/Operator]
                 -> [Grafana] & [Alertmanager] -> [ChatOps Stub]
```
See `docs/architecture.md` for details.

**Expected outputs:** logs showing alerts fired, controller diagnosing issue, remediation actions (restart/scale/rollback) executed or simulated, and ChatOps manual approval flow demonstrated via `chatops/slack_stub.py`.


Self-Healer operator & controller (demo).
- `operator/` contains a minimal Kopf-based operator stub (Python).
- `controller/` contains a webhook receiver that evaluates alerts and executes playbooks.
- Both support `--dry-run` to simulate remediation without changing cluster state.

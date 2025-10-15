# Privacy & Security

- No PII in datasets. Synthetic traffic only (see `examples/sample_metrics.csv`).
- Secrets should be injected via environment variables or a secrets manager; do NOT commit secrets.
- RBAC: operator runs with least privilege; production should use service accounts with restricted scopes.

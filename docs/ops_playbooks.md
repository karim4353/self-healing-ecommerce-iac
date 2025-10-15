# Ops Playbooks

## High latency detected
- Detect: alert `api_high_latency`
- Diagnose: call ML anomaly service to confirm anomaly and correlate with error rate/DB latency
- Remediate sequence:
  1. scale_deployment(api, replicas=+3) (automatic)
  2. if CPU high after 2m -> restart_pod on oldest pod
  3. if errors persist -> route_traffic to lighter replicas and rollback to last known good image (manual approval required)

## Checkout errors increase
- Detect: alert `checkout_errors_high`
- Remediate sequence:
  1. set manual_approval: true (requires ChatOps approval for rollback)
  2. roll_back_deployment(cart)
  3. notify ops channel

## DB connection issues
- Detect: `db_connections_exhausted`
- Remediate: scale DB (example-only, cloud) or reduce traffic by enabling read-only mode in frontend

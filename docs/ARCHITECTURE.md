# Architecture

Cloud telemetry and cost data -> Scout agents -> Predictor -> PSO -> Queen/PPO policy -> Actuator -> verification/rollback -> reward/audit.

NATS is the event bus. PostgreSQL stores durable metrics/actions/audit. Redis is reserved for hot state/cache. Streamlit is the demo frontend. Prometheus scrapes operational metrics.

The system is intentionally **simulation-first** so the hackathon demo cannot accidentally mutate a real cloud account.

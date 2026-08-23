# NeuroSwarmOpti – The Living Cloud Revolution

Presentation-specific, simulation-first MVP for Smart Horizon 2026 problem SH-FIN-03.

## What is included
- Scout / Predictor / Actuator / Queen logical swarm
- PSO resource optimizer using PySwarms
- PPO Queen training environment using Stable-Baselines3
- SNN-compatible spike detector using snnTorch with deterministic fallback
- NATS event fabric
- FastAPI API
- PostgreSQL durable state
- Redis service
- Prometheus monitoring
- Streamlit corporate demo UI
- AWS / Azure / GCP adapter boundary
- Explainability and safety/rollback workflow
- Dataset map + training scripts + evaluation plan

## Run locally

1. Install Docker Desktop.
2. Extract this folder.
3. In the project folder:

```bash
docker compose up --build
```

4. Open http://localhost:8501
5. API docs: http://localhost:8000/docs
6. Prometheus: http://localhost:9090

## Train smoke-test models

```bash
python scripts/generate_training_data.py
python training/train_forecaster.py
python training/train_anomaly.py
python training/train_ppo.py --timesteps 20000
python training/evaluate_ppo.py
```

For final results, replace smoke-test data with the sources listed in `datasets/README.md` and run the same preprocessing/training/evaluation pipeline.

## Presentation alignment
Read `docs/PRESENTATION_MAPPING.md` and `docs/DEMO_SCRIPT.md` before the judging demo.

## Safety
Real cloud writes are disabled by default. The demo actuator changes only the local simulator. Never place long-lived cloud secrets in the repository. Real integrations should use least-privilege credentials, secret managers, dry-run mode, approval gates, verification and rollback.

## Claims discipline
The supplied presentation contains headline targets such as 70–90% savings and 99.9% uptime. This repository does not fabricate those numbers. The dashboard reports measured simulator/benchmark results. Use only measured values in the final defense.

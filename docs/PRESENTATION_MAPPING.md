# NeuroSwarmOpti presentation-to-code mapping

| Presentation language | Implemented module | Demo evidence |
|---|---|---|
| Nano-agents | `swarm/` | configurable Scout pool |
| Scouts monitor metrics | `swarm/scout.py` | `/swarm` + Swarm Brain tab |
| Predictors forecast workloads | `ml/predictor.py`, `training/train_forecaster.py` | Predictor evidence |
| PSO adaptive optimization | `optimizer/pso.py` | particle/iteration result |
| Actuators execute migrations/scaling | `actuator/simulated.py` | safe execution + rollback |
| Queen evolves strategy | `swarm/queen_agent.py`, `optimizer/queen.py` | action + confidence |
| PPO reinforcement learning | `training/train_ppo.py` | trained Queen policy |
| SNN/spike intelligence | `ml/snn_detector.py` | spike score/explanation |
| NATS pheromone/comms fabric | `app/events.py`, Docker NATS | subjects shown in UI |
| Infrastructure/execution | simulator + cloud adapters | AWS/Azure/GCP registry |
| Monitoring | Prometheus | `/prometheus` |
| Dashboard | Streamlit | 5-tab corporate demo |

## Important interpretation
The 48-hour prototype does not literally instantiate thousands of OS processes. It implements a lightweight logical agent swarm with a configurable agent count and message subjects so the same architecture can scale horizontally in a production deployment.

The safe actuator is simulated by default. Real provider mutations must be separately enabled, audited, and protected by credentials/least privilege.

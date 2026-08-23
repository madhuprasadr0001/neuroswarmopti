# Evaluation plan

## ML
- Forecasting: MAE, RMSE, WAPE/SMAPE; chronological holdout.
- Anomaly detection: Precision, Recall, F1, PR-AUC, false-positive rate.
- PPO: mean episodic reward, cost reduction, SLA violation rate, action stability.

## System
Compare:
1. no optimization
2. threshold/rule-based scaling
3. PSO only
4. PPO only
5. NeuroSwarmOpti (Scout + Predictor + PSO + Queen + Actuator)

Record: baseline cost, optimized cost, savings %, SLA, utilization, actions, rollback count, decision latency.

Never hard-code a headline result into the UI. Every percentage shown in a final presentation should come from the benchmark run and include its scenario.

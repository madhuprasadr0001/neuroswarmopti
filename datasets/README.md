# Presentation-specific dataset map

The presentation needs evidence for workload sensing, forecasting, anomaly detection, multi-cloud right-sizing, and cloud pricing. Do not train every model on one dataset.

1. **Workload forecasting:** Google 2019 Cluster sample (Kaggle mirror): https://www.kaggle.com/datasets/derrickmwiti/google-2019-cluster-sample
   - Use: timestamped workload/resource history.
   - Model: HistGradientBoosting/XGBoost-style tabular forecaster; optionally compare LSTM/TCN.
   - Metrics: MAE, RMSE, WAPE/SMAPE.

2. **Anomaly detection:** Cloud Resource Usage Dataset for Anomaly Detection: https://www.kaggle.com/datasets/programmer3/cloud-resource-usage-dataset-for-anomaly-detection
   - Use: CPU/memory/disk/network anomaly benchmark.
   - Models: Isolation Forest baseline; supervised XGBoost benchmark; SNN spike detector for the presentation layer.
   - Metrics: Precision, Recall, F1, PR-AUC, false-positive rate.

3. **Multi-cloud resource intelligence:** Multi-Cloud Resource Dataset: https://www.kaggle.com/datasets/freshersstaff/multi-cloud-resource-dataset
   - Use: provider/region/VM configuration/resource usage/cost/scaling benchmark.
   - Model: right-sizing classifier/regressor + PSO candidate search.
   - Metrics: cost reduction, SLA violations, utilization, recommendation accuracy.

4. **Pricing:** AWS pricing dataset mirror: https://www.kaggle.com/datasets/justsahil/aws-pricing-dataset
   - Use: price lookup/feature construction, not as a universal price oracle.
   - Final deployment should prefer provider pricing/catalog APIs where permitted.

5. **PPO:** PPO should be trained in the local cloud simulator, not directly as supervised CSV classification. The simulator defines state/action/reward and lets the Queen policy learn safe optimization behavior.

## Canonical training schema

`workload.csv`: timestamp,cpu_usage,memory_usage,request_rate,latency_ms,target_cpu,target_memory
`telemetry.csv`: cpu_usage,memory_usage,latency_ms,request_rate

## Important
The supplied presentation claims 70–90% savings and 99.9% uptime. The software therefore contains a benchmark/simulation layer, but it must report the measured result of each scenario rather than hard-code those claims.

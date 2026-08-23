import numpy as np
import pandas as pd
from pathlib import Path

SEED = 42
N_SAMPLES = 50000
FORECAST_HORIZON = 5

rng = np.random.default_rng(SEED)

timestamps = pd.date_range(
    start="2025-01-01",
    periods=N_SAMPLES,
    freq="min"
)

t = np.arange(N_SAMPLES)

# Workload pattern
daily = np.sin(2 * np.pi * t / 1440)
weekly = np.sin(2 * np.pi * t / (1440 * 7))

request_rate = np.clip(
    900
    + 350 * daily
    + 150 * weekly
    + rng.normal(0, 80, N_SAMPLES),
    50,
    None
)

cpu_usage = np.clip(
    0.30
    + 0.00035 * request_rate
    + 0.08 * daily
    + rng.normal(0, 0.04, N_SAMPLES),
    0.03,
    0.99
)

memory_usage = np.clip(
    0.40
    + 0.20 * cpu_usage
    + rng.normal(0, 0.03, N_SAMPLES),
    0.05,
    0.98
)

cpu_request = np.clip(
    0.8 + rng.normal(0, 0.1, N_SAMPLES),
    0.25,
    2.0
)

memory_request = np.clip(
    1.5 + rng.normal(0, 0.2, N_SAMPLES),
    0.5,
    4.0
)

replicas = np.clip(
    np.round(4 + cpu_usage * 8),
    2,
    16
).astype(int)

latency_ms = np.maximum(
    60
    + 180 * np.maximum(cpu_usage - 0.65, 0)
    + rng.normal(0, 6, N_SAMPLES),
    20
)

error_rate = np.clip(
    0.002
    + 0.04 * np.maximum(cpu_usage - 0.85, 0)
    + rng.normal(0, 0.001, N_SAMPLES),
    0,
    0.20
)

storage_gb = np.clip(
    50 + rng.normal(0, 5, N_SAMPLES),
    10,
    None
)

network_gb = np.clip(
    request_rate * 0.002
    + rng.normal(0, 0.5, N_SAMPLES),
    0,
    None
)

# Synthetic cloud pricing model
compute_cost = replicas * 0.12
memory_cost = memory_request * replicas * 0.015
storage_cost = storage_gb * 0.0001
network_cost = network_gb * 0.01

hourly_cost = (
    compute_cost
    + memory_cost
    + storage_cost
    + network_cost
)

idle_cost = (
    np.maximum(0.50 - cpu_usage, 0)
    * compute_cost
)

df = pd.DataFrame({
    "timestamp": timestamps,
    "provider": "AWS",
    "region": "us-east-1",
    "service": "demo-web",
    "namespace": "production",
    "workload": "demo-web",

    "cpu_usage": cpu_usage,
    "memory_usage": memory_usage,
    "cpu_request": cpu_request,
    "memory_request": memory_request,

    "request_rate": request_rate,
    "latency_ms": latency_ms,
    "error_rate": error_rate,

    "replicas": replicas,

    "storage_gb": storage_gb,
    "network_gb": network_gb,

    "hourly_cost": hourly_cost,
    "idle_cost": idle_cost,
})

df["target_cpu"] = df["cpu_usage"].shift(-FORECAST_HORIZON)
df["target_memory"] = df["memory_usage"].shift(-FORECAST_HORIZON)
df["target_latency"] = df["latency_ms"].shift(-FORECAST_HORIZON)
df["target_request_rate"] = df["request_rate"].shift(-FORECAST_HORIZON)

df = df.dropna().reset_index(drop=True)

output = Path("data/processed")
output.mkdir(parents=True, exist_ok=True)

df.to_csv(output / "cloud_workload.csv", index=False)

df.to_csv(output / "workload.csv", index=False)

df[
    [
        "timestamp",
        "cpu_usage",
        "memory_usage",
        "request_rate",
        "latency_ms",
        "error_rate"
    ]
].to_csv(
    output / "telemetry.csv",
    index=False
)

print("=" * 60)
print("NEUROSWARMOPTI CLOUD DATASET")
print("=" * 60)
print("Samples:", len(df))
print("Columns:", len(df.columns))
print("Saved:", output / "cloud_workload.csv")
print("Saved:", output / "workload.csv")
print("Saved:", output / "telemetry.csv")
print()
print(df.describe())
"""
Generate a clean local smoke-test training dataset.

This dataset follows the same basic schema used by the
NeuroSwarmOpti ingestion/training pipeline.

IMPORTANT:
This is ONLY for testing the complete ML pipeline.
Use the documented real datasets for final model training.
"""

import numpy as np
import pandas as pd
from pathlib import Path


# ============================================================
# CONFIGURATION
# ============================================================

SEED = 42
N_SAMPLES = 5000
FORECAST_HORIZON = 5

rng = np.random.default_rng(SEED)


# ============================================================
# TIMESTAMP
# ============================================================

timestamps = pd.date_range(
    start="2026-01-01",
    periods=N_SAMPLES,
    freq="min"
)


# ============================================================
# SYNTHETIC CPU UTILIZATION
# ============================================================

t = np.arange(N_SAMPLES)

cpu_usage = np.clip(
    0.45
    + 0.20 * np.sin(t / 120)
    + rng.normal(0, 0.05, N_SAMPLES),
    0.03,
    0.99
)


# ============================================================
# SYNTHETIC MEMORY UTILIZATION
# ============================================================

memory_usage = np.clip(
    0.50
    + 0.12 * np.sin(t / 180)
    + rng.normal(0, 0.03, N_SAMPLES),
    0.05,
    0.95
)


# ============================================================
# SYNTHETIC REQUEST RATE
# ============================================================

request_rate = np.clip(
    900 * cpu_usage
    + rng.normal(0, 80, N_SAMPLES),
    50,
    None
)


# ============================================================
# SYNTHETIC LATENCY
# ============================================================

latency_ms = (
    70
    + 160 * np.maximum(cpu_usage - 0.60, 0)
    + rng.normal(0, 5, N_SAMPLES)
)

latency_ms = np.maximum(latency_ms, 1)


# ============================================================
# CREATE DATAFRAME
# ============================================================

df = pd.DataFrame({
    "timestamp": timestamps,
    "cpu_usage": cpu_usage,
    "memory_usage": memory_usage,
    "request_rate": request_rate,
    "latency_ms": latency_ms,
})


# ============================================================
# CREATE FUTURE TARGETS
# ============================================================

df["target_cpu"] = (
    df["cpu_usage"]
    .shift(-FORECAST_HORIZON)
)

df["target_memory"] = (
    df["memory_usage"]
    .shift(-FORECAST_HORIZON)
)


# ============================================================
# REMOVE ROWS WITHOUT FUTURE TARGET
# ============================================================

df = df.dropna(
    subset=[
        "target_cpu",
        "target_memory"
    ]
).reset_index(drop=True)


# ============================================================
# OUTPUT DIRECTORIES
# ============================================================

processed_dir = Path("data/processed")
processed_dir.mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================
# SAVE WORKLOAD DATASET
# ============================================================

workload_columns = [
    "timestamp",
    "cpu_usage",
    "memory_usage",
    "request_rate",
    "latency_ms",
    "target_cpu",
    "target_memory",
]

df[workload_columns].to_csv(
    processed_dir / "workload.csv",
    index=False
)


# ============================================================
# SAVE TELEMETRY DATASET
# ============================================================

telemetry_columns = [
    "timestamp",
    "cpu_usage",
    "memory_usage",
    "latency_ms",
    "request_rate",
]

df[telemetry_columns].to_csv(
    processed_dir / "telemetry.csv",
    index=False
)


# ============================================================
# VALIDATION
# ============================================================

print("\n==========================================")
print("NeuroSwarmOpti Smoke Dataset")
print("==========================================")

print(f"Samples: {len(df)}")
print(f"Forecast horizon: {FORECAST_HORIZON} minutes")

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isna().sum())

print("\nCPU range:")
print(
    f"{df['cpu_usage'].min():.4f}"
    f" -> "
    f"{df['cpu_usage'].max():.4f}"
)

print("\nMemory range:")
print(
    f"{df['memory_usage'].min():.4f}"
    f" -> "
    f"{df['memory_usage'].max():.4f}"
)

print("\nOutput files:")
print(processed_dir / "workload.csv")
print(processed_dir / "telemetry.csv")

print("\nSmoke-test data generated successfully.")
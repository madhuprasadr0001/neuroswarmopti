import argparse
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest


FEATURES = [
    "cpu_usage",
    "memory_usage",
    "latency_ms",
    "request_rate",
]


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--input",
        default="data/processed/telemetry.csv",
    )

    parser.add_argument(
        "--output",
        default="models/isolation_forest.joblib",
    )

    parser.add_argument(
        "--contamination",
        type=float,
        default=0.02,
    )

    args = parser.parse_args()

    # ---------------------------------------------------------
    # Load telemetry
    # ---------------------------------------------------------

    df = pd.read_csv(args.input)

    missing = [
        column
        for column in FEATURES
        if column not in df.columns
    ]

    if missing:

        raise ValueError(
            f"Missing required columns: {missing}"
        )

    X = df[FEATURES].copy()

    # ---------------------------------------------------------
    # Train Isolation Forest
    # ---------------------------------------------------------

    model = IsolationForest(
        n_estimators=300,
        contamination=args.contamination,
        random_state=42,
        n_jobs=-1,
    )

    model.fit(X)

    # ---------------------------------------------------------
    # Training diagnostics
    # ---------------------------------------------------------

    predictions = model.predict(X)

    normal_count = int(
        (predictions == 1).sum()
    )

    anomaly_count = int(
        (predictions == -1).sum()
    )

    anomaly_rate = (
        anomaly_count
        / len(predictions)
        * 100
    )

    # ---------------------------------------------------------
    # Save model
    # ---------------------------------------------------------

    Path(args.output).parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(
        {
            "model": model,
            "features": FEATURES,
            "contamination": args.contamination,
        },
        args.output,
    )

    print()
    print("=" * 50)
    print("ISOLATION FOREST TRAINING COMPLETE")
    print("=" * 50)

    print(
        f"Samples: {len(X)}"
    )

    print(
        f"Features: {FEATURES}"
    )

    print(
        f"Configured contamination: "
        f"{args.contamination:.2%}"
    )

    print(
        f"Normal predictions: "
        f"{normal_count}"
    )

    print(
        f"Anomaly predictions: "
        f"{anomaly_count}"
    )

    print(
        f"Observed anomaly rate: "
        f"{anomaly_rate:.2f}%"
    )

    print(
        f"Saved model: {args.output}"
    )

    print("=" * 50)


if __name__ == "__main__":
    main()
from orchestrator.intelligence import CloudIntelligence


def main():

    intelligence = CloudIntelligence()

    telemetry = {
        "cpu_usage": 0.65,
        "memory_usage": 0.55,
        "request_rate": 600.0,
        "latency_ms": 180.0,
        "replicas": 8,
        "target_sla_ms": 250.0,
        "cost_normalized": 0.50,
    }

    cpu_history = [
        0.58,
        0.59,
        0.60,
        0.61,
        0.62,
        0.63,
        0.64,
        0.65,
    ]

    result = intelligence.analyze(
        telemetry,
        cpu_history,
    )

    print()
    print("=" * 60)
    print("NEUROSWARMOPTI AI DECISION")
    print("=" * 60)

    print()
    print("FORECAST")
    print(result["forecast"])

    print()
    print("ANOMALY")
    print(result["anomaly"])

    print()
    print("SNN")
    print(result["snn"])

    print()
    print("PSO")
    print(result["optimization"])

    print()
    print("PPO QUEEN")
    print(result["queen"])

    print()
    print("SAFETY")
    print(result["safety"])

    print()
    print("FINAL DECISION")
    print(result["decision"])

    print()
    print("EXPLAINABILITY")

    for key, value in result[
        "explainability"
    ].items():

        print(
            f"{key}: {value}"
        )

    print()
    print("=" * 60)


if __name__ == "__main__":
    main()
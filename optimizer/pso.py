import numpy as np

try:
    import pyswarms as ps

    AVAILABLE = True

except Exception:
    AVAILABLE = False


def optimize(
    current,
    predicted_cpu,
    predicted_memory,
    predicted_latency,
    target_sla=250,
):
    """
    PSO-based cloud right-sizing optimizer.

    Optimizes replica count using:
        - predicted CPU utilization
        - predicted memory utilization
        - predicted latency
        - SLA constraint
        - infrastructure cost
        - scaling/change penalty
        - resource waste penalty

    Returns an explainable optimization recommendation.
    """

    current_replicas = int(
        current.get("replicas", 8)
    )

    current_replicas = int(
        np.clip(
            current_replicas,
            2,
            16,
        )
    )

    predicted_cpu = float(
        np.clip(
            predicted_cpu,
            0.0,
            1.0,
        )
    )

    predicted_memory = float(
        np.clip(
            predicted_memory,
            0.0,
            1.0,
        )
    )

    predicted_latency = float(
        max(
            predicted_latency,
            0.0,
        )
    )

    # ---------------------------------------------------------
    # Objective function
    # ---------------------------------------------------------

    def objective(X):

        replicas = np.rint(
            X[:, 0]
        ).astype(int)

        replicas = np.clip(
            replicas,
            2,
            16,
        )

        # Approximate per-replica resource utilization.
        cpu_utilization = (
            predicted_cpu
            * current_replicas
            / np.maximum(replicas, 1)
        )

        memory_utilization = (
            predicted_memory
            * current_replicas
            / np.maximum(replicas, 1)
        )

        # -----------------------------------------------------
        # Cost
        # -----------------------------------------------------

        infrastructure_cost = (
            replicas * 0.12
        )

        # -----------------------------------------------------
        # Change penalty
        # -----------------------------------------------------

        scaling_penalty = (
            np.abs(
                replicas
                - current_replicas
            )
            * 0.03
        )

        # -----------------------------------------------------
        # Resource waste
        # -----------------------------------------------------

        cpu_waste = np.maximum(
            0.45 - cpu_utilization,
            0.0,
        )

        memory_waste = np.maximum(
            0.45 - memory_utilization,
            0.0,
        )

        resource_waste = (
            cpu_waste
            + memory_waste
        ) * 0.15

        # -----------------------------------------------------
        # Performance pressure
        # -----------------------------------------------------

        cpu_pressure = np.maximum(
            cpu_utilization - 0.80,
            0.0,
        )

        memory_pressure = np.maximum(
            memory_utilization - 0.80,
            0.0,
        )

        performance_penalty = (
            cpu_pressure
            + memory_pressure
        ) * 2.0

        # -----------------------------------------------------
        # SLA violation
        # -----------------------------------------------------

        latency_violation = np.maximum(
            predicted_latency - target_sla,
            0.0,
        )

        sla_penalty = (
            latency_violation * 0.02
        )

        # -----------------------------------------------------
        # Total objective
        # -----------------------------------------------------

        return (
            infrastructure_cost
            + scaling_penalty
            + resource_waste
            + performance_penalty
            + sla_penalty
        )

    # ---------------------------------------------------------
    # Run PSO
    # ---------------------------------------------------------

    if AVAILABLE:

        optimizer = ps.single.GlobalBestPSO(
            n_particles=20,
            dimensions=1,
            options={
                "c1": 1.4,
                "c2": 1.4,
                "w": 0.7,
            },
            bounds=(
                np.array([2.0]),
                np.array([16.0]),
            ),
        )

        best_cost, best_position = optimizer.optimize(
            objective,
            iters=15,
            verbose=False,
        )

        recommended_replicas = int(
            np.clip(
                round(best_position[0]),
                2,
                16,
            )
        )

        iterations = 15
        particles = 20

        method = "PySwarms GlobalBestPSO"

    else:

        candidate_replicas = range(
            2,
            17,
        )

        recommended_replicas = min(
            candidate_replicas,
            key=lambda r: float(
                objective(
                    np.array(
                        [[r]]
                    )
                )[0]
            ),
        )

        best_cost = float(
            objective(
                np.array(
                    [[recommended_replicas]]
                )
            )[0]
        )

        iterations = 1
        particles = 15

        method = (
            "deterministic PSO-compatible fallback"
        )

    # ---------------------------------------------------------
    # Explain recommendation
    # ---------------------------------------------------------

    cpu_after = (
        predicted_cpu
        * current_replicas
        / recommended_replicas
    )

    memory_after = (
        predicted_memory
        * current_replicas
        / recommended_replicas
    )

    current_cost = (
        current_replicas * 0.12
    )

    optimized_cost = (
        recommended_replicas * 0.12
    )

    estimated_saving = max(
        0.0,
        (
            current_cost
            - optimized_cost
        )
        / max(current_cost, 1e-9)
        * 100.0,
    )

    if recommended_replicas < current_replicas:

        recommendation = "SCALE_DOWN"

    elif recommended_replicas > current_replicas:

        recommendation = "SCALE_UP"

    else:

        recommendation = "HOLD"

    return {
        "current_replicas": current_replicas,

        "recommended_replicas": (
            recommended_replicas
        ),

        # Backward-compatible field
        "replicas": recommended_replicas,

        "recommendation": recommendation,

        "objective": float(best_cost),

        "predicted_cpu": predicted_cpu,

        "predicted_memory": predicted_memory,

        "predicted_latency_ms": (
            predicted_latency
        ),

        "estimated_cpu_after": float(
            cpu_after
        ),

        "estimated_memory_after": float(
            memory_after
        ),

        "current_cost": float(
            current_cost
        ),

        "optimized_cost": float(
            optimized_cost
        ),

        "estimated_saving_percent": float(
            estimated_saving
        ),

        "particles": particles,

        "iterations": iterations,

        "method": method,

        "explanation": {
            "reason": (
                f"Recommended {recommendation} "
                f"from {current_replicas} to "
                f"{recommended_replicas} replicas "
                f"based on predicted workload, "
                f"resource utilization, latency, "
                f"SLA and estimated cost."
            ),

            "predicted_cpu": predicted_cpu,

            "predicted_memory": predicted_memory,

            "predicted_latency_ms": (
                predicted_latency
            ),

            "estimated_saving_percent": (
                estimated_saving
            ),
        },
    }
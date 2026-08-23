PRICING = {
    "AWS": {
        "compute_per_replica_hour": 0.12,
        "memory_per_gb_hour": 0.015,
        "storage_per_gb_hour": 0.0001,
        "network_per_gb": 0.01,
    },
    "Azure": {
        "compute_per_replica_hour": 0.13,
        "memory_per_gb_hour": 0.016,
        "storage_per_gb_hour": 0.00011,
        "network_per_gb": 0.011,
    },
    "GCP": {
        "compute_per_replica_hour": 0.11,
        "memory_per_gb_hour": 0.014,
        "storage_per_gb_hour": 0.00009,
        "network_per_gb": 0.009,
    },
}


def get_pricing(provider="AWS"):
    return PRICING.get(
        provider,
        PRICING["AWS"]
    )
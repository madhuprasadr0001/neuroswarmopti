import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    nats_url: str = os.getenv("NATS_URL", "nats://localhost:4222")
    target_sla_ms: float = float(os.getenv("TARGET_SLA_MS", "250"))
    agent_count: int = int(os.getenv("SWARM_AGENT_COUNT", "24"))
    actuator_mode: str = os.getenv("ACTUATOR_MODE", "simulated")

settings = Settings()

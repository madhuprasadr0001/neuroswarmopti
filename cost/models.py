from dataclasses import dataclass


@dataclass
class ResourceUsage:
    cpu_used: float
    cpu_requested: float
    memory_used: float
    memory_requested: float
    replicas: int
    storage_gb: float = 0.0
    network_gb: float = 0.0


@dataclass
class CostBreakdown:
    compute: float
    memory: float
    storage: float
    network: float
    idle: float

    @property
    def total(self):
        return (
            self.compute
            + self.memory
            + self.storage
            + self.network
        )

    @property
    def monthly(self):
        return self.total * 24 * 30
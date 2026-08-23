from .models import ResourceUsage, CostBreakdown
from .pricing import get_pricing


class CostEngine:

    def __init__(self, provider="AWS"):
        self.provider = provider
        self.pricing = get_pricing(provider)

    def calculate(self, usage: ResourceUsage):

        compute = (
            usage.replicas
            * self.pricing["compute_per_replica_hour"]
        )

        memory = (
            usage.memory_requested
            * usage.replicas
            * self.pricing["memory_per_gb_hour"]
        )

        storage = (
            usage.storage_gb
            * self.pricing["storage_per_gb_hour"]
        )

        network = (
            usage.network_gb
            * self.pricing["network_per_gb"]
        )

        utilization = (
            usage.cpu_used
            / max(usage.cpu_requested, 0.001)
        )

        idle = compute * max(
            0.0,
            0.50 - utilization
        )

        return CostBreakdown(
            compute=compute,
            memory=memory,
            storage=storage,
            network=network,
            idle=idle,
        )

    def projected_cost(
        self,
        usage: ResourceUsage,
        replicas: int,
        cpu_request: float | None = None,
        memory_request: float | None = None,
    ):

        candidate = ResourceUsage(
            cpu_used=usage.cpu_used,
            cpu_requested=(
                cpu_request
                if cpu_request is not None
                else usage.cpu_requested
            ),
            memory_used=usage.memory_used,
            memory_requested=(
                memory_request
                if memory_request is not None
                else usage.memory_requested
            ),
            replicas=replicas,
            storage_gb=usage.storage_gb,
            network_gb=usage.network_gb,
        )

        return self.calculate(candidate)
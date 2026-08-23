import math, random, time
from app.models import *
class Simulator:
    def __init__(self):
        self.t=0; self.replicas=8; self.spike=False; self.failure=False
    def set_spike(self,v): self.spike=v
    def set_failure(self,v): self.failure=v
    def next(self):
        self.t+=1
        phase=self.t/8
        base=0.42+0.18*math.sin(phase)+random.uniform(-0.04,0.04)
        if self.spike: base += 0.38
        cpu=max(0.05,min(0.99,base))
        mem=max(0.10,min(0.95,0.48+0.12*math.sin(phase+0.7)+random.uniform(-0.03,0.03)+(0.18 if self.spike else 0)))
        req=max(100,1200*cpu+random.uniform(-60,60))
        latency=90+220*max(0,cpu-0.65)+random.uniform(-8,8)+(120 if self.failure else 0)
        cost=self.replicas*0.12
        carbon=self.replicas*0.012
        return {'timestamp':time.time(),'provider':'AWS','region':'us-east-1','service':'demo-web','cpu_usage':cpu,'memory_usage':mem,'request_rate':req,'latency_ms':latency,'replicas':self.replicas,'estimated_cost_hour':cost,'carbon_kg_hour':carbon}

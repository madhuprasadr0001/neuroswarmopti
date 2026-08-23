from swarm.scout import ScoutAgent
from swarm.predictor_agent import PredictorAgent
from swarm.queen_agent import QueenAgent
class SwarmOrchestrator:
    def __init__(self,predictor,snn,agent_count=24):
        self.predictor=predictor; self.snn=snn; self.queen=QueenAgent()
        metrics=['cpu_usage','memory_usage','request_rate','latency_ms','estimated_cost_hour','carbon_kg_hour']
        self.scouts=[ScoutAgent(f'Scout-{i+1:02d}',metrics[i%len(metrics)]) for i in range(agent_count)]
    def sense(self,m): return [s.sense(m) for s in self.scouts]
    def predict(self): return PredictorAgent('Predictor-Workload',self.predictor.predict).predict()
    def evolve(self,state,pso_replicas): return self.queen.evolve(state,pso_replicas)

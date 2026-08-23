class SimulatedActuator:
    def __init__(self,sim): self.sim=sim
    def execute(self,reps):
        old=self.sim.replicas; self.sim.replicas=int(reps); return {'success':True,'before':old,'after':self.sim.replicas,'mode':'simulated'}
    def rollback(self,reps): self.sim.replicas=int(reps); return {'success':True,'after':self.sim.replicas}

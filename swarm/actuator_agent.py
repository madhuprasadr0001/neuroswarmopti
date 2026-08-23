class ActuatorAgent:
    def __init__(self,name,executor): self.name=name; self.executor=executor
    def execute(self,action,reps): return {'agent':self.name,'role':'ACT','action':action,'result':self.executor(reps)}

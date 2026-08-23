class PredictorAgent:
    def __init__(self,name,fn): self.name=name; self.fn=fn
    def predict(self):
        x=self.fn(); return {'agent':self.name,'role':'PREDICT','prediction':x}

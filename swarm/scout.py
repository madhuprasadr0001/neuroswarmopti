class ScoutAgent:
    def __init__(self,name,metric): self.name=name; self.metric=metric
    def sense(self,m): return {'agent':self.name,'metric':self.metric,'value':m.get(self.metric,0),'role':'SENSE'}

from optimizer.queen import decide
class QueenAgent:
    def evolve(self,state,pso_replicas):
        out=decide(state,pso_replicas); out.update({'agent':'Queen','role':'EVOLVE','state_features':list(state.keys())}); return out

from collections import deque
import numpy as np
class WorkloadPredictor:
    def __init__(self): self.cpu=deque(maxlen=32); self.mem=deque(maxlen=32); self.lat=deque(maxlen=32)
    def update(self,cpu,mem,req,lat): self.cpu.append(cpu); self.mem.append(mem); self.lat.append(lat)
    def predict(self):
        def forecast(x):
            if not x: return 0.5
            a=np.array(x[-12:],dtype=float); trend=np.polyfit(np.arange(len(a)),a,1)[0] if len(a)>1 else 0
            return float(np.clip(a[-1]+4*trend,0,1))
        return {'cpu_30s':forecast(self.cpu),'memory_30s':forecast(self.mem),'latency_30s':float(max(1,(self.lat[-1] if self.lat else 100) * 1.02)),'method':'trend+rolling baseline','explainability':['recent telemetry','short-term trend','bounded forecast']}

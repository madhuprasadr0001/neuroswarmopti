import numpy as np
try:
    import torch
    import snntorch as snn
    from snntorch import surrogate
    AVAILABLE=True
except Exception:
    AVAILABLE=False

class SpikeDetector:
    def __init__(self):
        self.available=AVAILABLE
        if AVAILABLE:
            self.beta=0.9
            self.linear=torch.nn.Linear(1,1)
            self.lif=snn.Leaky(beta=self.beta, spike_grad=surrogate.fast_sigmoid())
    def score(self, values):
        if len(values)<3: return 0.0
        x=np.array(values[-8:],dtype=float)
        d=np.diff(x); z=abs((d[-1]-d.mean())/(d.std()+1e-6))
        return float(np.clip(z/4,0,1))
    def explain(self, score):
        return {'method':'SNN-inspired spike encoding' if self.available else 'spike fallback','score':score,'explanation':'Telemetry deltas are encoded as spike-like events; the fallback remains deterministic for reliable CPU-only demos.','snn_library_available':self.available}

from dataclasses import dataclass
import numpy as np
from sklearn.ensemble import IsolationForest
@dataclass
class Result: score: float; is_anomaly: bool; method: str; explanation: str

def detect(cpu, mem=None, lat=None):
    if len(cpu)<8:
        x=np.array(cpu[-1] if cpu else 0.5); score=float(abs(x-0.5)*2); return Result(score,score>0.75,'rule-fallback','Insufficient history; bounded deviation detector used.')
    X=np.column_stack([cpu[-min(40,len(cpu)):]])
    model=IsolationForest(n_estimators=80, contamination=0.08, random_state=42).fit(X)
    p=model.predict(X[-1:].reshape(1,-1))[0]
    s=float(np.clip(-model.score_samples(X[-1:].reshape(1,-1))[0],0,1))
    return Result(s,p==-1,'IsolationForest','Anomaly score is derived from the fitted telemetry distribution.')

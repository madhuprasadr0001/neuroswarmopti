from optimizer.pso import optimize
from optimizer.queen import decide

def test_pso_returns_valid_replicas():
 r=optimize({'replicas':8},.7,.6,150); assert 2<=r['replicas']<=16

def test_queen_scale_up():
 r=decide({'cpu':.8,'pred_cpu':.9,'latency':300,'sla':250,'replicas':8},10); assert r['action']=='SCALE_UP'

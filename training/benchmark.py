import argparse
from app.simulator import Simulator
from optimizer.pso import optimize
p=argparse.ArgumentParser(); p.add_argument('--ticks',type=int,default=60); a=p.parse_args()
s=Simulator(); baseline=0; optimized=0; violations_base=0; violations_opt=0
for _ in range(a.ticks):
 m=s.next(); baseline+=m['estimated_cost_hour']; violations_base += int(m['latency_ms']>250); r=optimize({'replicas':m['replicas']},m['cpu_usage'],m['memory_usage'],m['latency_ms']); optimized+=r['replicas']*.12; violations_opt += int(m['latency_ms']>250 and r['replicas']<m['replicas'])
print({'ticks':a.ticks,'baseline_cost':round(baseline,2),'optimized_cost':round(optimized,2),'measured_savings_pct':round(max(0,100*(baseline-optimized)/baseline),2),'baseline_sla_violation_pct':round(100*violations_base/a.ticks,2),'optimized_proxy_violation_pct':round(100*violations_opt/a.ticks,2)})

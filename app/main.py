import json, uuid, time
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc
from fastapi.responses import PlainTextResponse
from app.db import SessionLocal, Metric, Action, Audit, utcnow
from app.models import OptimizationRequest, ChatRequest, CloudAccount
from app.simulator import Simulator
from app.events import publish
from app.config import settings
from ml.predictor import WorkloadPredictor
from ml.snn_detector import SpikeDetector
from ml.anomaly import detect
from optimizer.pso import optimize
from swarm.orchestrator import SwarmOrchestrator
from actuator.simulated import SimulatedActuator

app=FastAPI(title='NeuroSwarmOpti – The Living Cloud Revolution',version='3.0-presentation-mvp',description='Presentation-specific swarm-intelligence cloud cost optimization demonstrator.')
sim=Simulator(); predictor=WorkloadPredictor(); snn=SpikeDetector(); swarm=SwarmOrchestrator(predictor,snn,settings.agent_count); actuator=SimulatedActuator(sim)

def db():
 s=SessionLocal()
 try: yield s
 finally: s.close()
def latest(s): return s.query(Metric).order_by(desc(Metric.timestamp)).first()
def save_metric(s,d):
 m=Metric(timestamp=utcnow(),**d); s.add(m); s.commit(); predictor.update(m.cpu_usage,m.memory_usage,m.request_rate,m.latency_ms); publish('scout.metrics',d); return m

@app.get('/health')
def health(): return {'status':'ok','architecture':'Scout→Predictor→PSO→Queen→Actuator→Verify','mode':settings.actuator_mode,'nats':settings.nats_url}

@app.post('/simulator/tick')
def tick(s:Session=Depends(db)):
 d=sim.next(); save_metric(s,d); return d
@app.post('/simulator/spike')
def spike(enabled:bool=True): sim.set_spike(enabled); return {'spike':sim.spike}
@app.post('/simulator/failure')
def failure(enabled:bool=True): sim.set_failure(enabled); return {'failure':sim.failure}

@app.get('/metrics')
def metrics(s:Session=Depends(db)):
 m=latest(s); return {'data':None if not m else {c:getattr(m,c) for c in ['timestamp','provider','region','service','cpu_usage','memory_usage','request_rate','latency_ms','replicas','estimated_cost_hour','carbon_kg_hour']}}
@app.get('/history')
def history(limit:int=120,s:Session=Depends(db)):
 rows=s.query(Metric).order_by(desc(Metric.timestamp)).limit(min(limit,500)).all(); return {'data':[{'timestamp':r.timestamp.isoformat(),'cpu_usage':r.cpu_usage,'memory_usage':r.memory_usage,'request_rate':r.request_rate,'latency_ms':r.latency_ms,'replicas':r.replicas,'estimated_cost_hour':r.estimated_cost_hour} for r in reversed(rows)]}

@app.get('/swarm')
def swarm_state(s:Session=Depends(db)):
 m=latest(s)
 if not m: return {'data':{'agents':settings.agent_count,'scouts':settings.agent_count,'predictors':1,'actuators':1,'queen':1,'events':0}}
 d={c:getattr(m,c) for c in ['cpu_usage','memory_usage','request_rate','latency_ms','estimated_cost_hour','carbon_kg_hour']}
 sensed=swarm.sense(d); pred=swarm.predict(); score=snn.score([r.cpu_usage for r in s.query(Metric).order_by(desc(Metric.timestamp)).limit(16).all()])
 return {'data':{'agents':settings.agent_count,'scouts':len(swarm.scouts),'predictors':1,'actuators':1,'queen':1,'scout_sample':sensed[:8],'prediction':pred,'spike':snn.explain(score),'message_subjects':['neuroswarm.scout.metrics','neuroswarm.prediction.workload','neuroswarm.optimization.request','neuroswarm.actuator.result']}}

@app.get('/prediction')
def prediction(): return predictor.predict()
@app.get('/anomaly')
def anomaly(s:Session=Depends(db)):
 rows=s.query(Metric).order_by(desc(Metric.timestamp)).limit(40).all(); cpu=[r.cpu_usage for r in reversed(rows)]; r=detect(cpu); return {'score':r.score,'is_anomaly':r.is_anomaly,'method':r.method,'explanation':r.explanation}

@app.post('/optimize')
def optimization(req:OptimizationRequest,s:Session=Depends(db)):
 m=latest(s)
 if not m: return {'status':'blocked','reason':'Generate simulator metrics first.'}
 pred=predictor.predict(); pso=optimize({'replicas':m.replicas},pred['cpu_30s'],pred['memory_30s'],pred['latency_30s'],settings.target_sla_ms)
 state={'cpu':m.cpu_usage,'pred_cpu':pred['cpu_30s'],'latency':m.latency_ms,'sla':settings.target_sla_ms,'replicas':m.replicas}
 queen=swarm.evolve(state,pso['replicas'])
 cost_before=m.estimated_cost_hour; cost_after=pso['replicas']*0.12; saving=max(0,cost_before-cost_after)
 safety=(m.latency_ms<settings.target_sla_ms*1.25 and not sim.failure and pso['replicas']>=2)
 action_id='OPT-'+uuid.uuid4().hex[:10].upper(); status='RECOMMENDATION'; rollback=False; health=False
 if req.execute and safety and queen['action']!='HOLD':
  result=actuator.execute(pso['replicas']); health_metric=sim.next(); health=(not sim.failure and health_metric['latency_ms']<=settings.target_sla_ms*1.15 and health_metric['cpu_usage']<=0.95)
  if health: status='KEPT'
  else: actuator.rollback(m.replicas); rollback=True; status='ROLLED_BACK'
 elif not safety: status='BLOCKED'
 reward=float(saving*10 - max(0,m.latency_ms-settings.target_sla_ms)*0.1 - (20 if rollback else 0))
 explanation=(f"Scout observed CPU {m.cpu_usage:.1%}, memory {m.memory_usage:.1%}, latency {m.latency_ms:.0f} ms. "
  f"Predictor forecasts CPU {pred['cpu_30s']:.1%}. PSO searched {pso['particles']} particles for {pso['iterations']} iterations and proposed {pso['replicas']} replicas. "
  f"Queen selected {queen['action']} with {queen['confidence']:.0%} confidence because {queen['reason']} "
  f"Estimated hourly saving is ${saving:.2f}. Safety gate={'PASS' if safety else 'BLOCK'}. "
  f"Verification={'PASS' if health else 'NOT RUN/PASS' if status=='RECOMMENDATION' else 'FAIL'}. Rollback={'YES' if rollback else 'NO'}.")
 a=Action(action_id=action_id,status=status,action_type=queen['action'],agent='Queen',before_replicas=m.replicas,after_replicas=pso['replicas'],estimated_cost_before=cost_before,estimated_cost_after=cost_after,reward=reward,confidence=queen['confidence'],explanation=explanation,policy_passed=safety,safety_passed=safety,health_passed=health,rollback_performed=rollback)
 s.add(a); s.add(Audit(event_type='swarm_cycle',action_id=action_id,payload=json.dumps({'scout_count':len(swarm.scouts),'prediction':pred,'pso':pso,'queen':queen,'status':status}))); s.commit(); publish('optimization.request',{'action_id':action_id,'queen':queen,'pso':pso})
 return {'action_id':action_id,'status':status,'pso':pso,'queen':queen,'prediction':pred,'estimated_saving_hour':saving,'reward':reward,'safety_passed':safety,'rollback':rollback,'explanation':explanation}

@app.get('/actions')
def actions(limit:int=50,s:Session=Depends(db)):
 rows=s.query(Action).order_by(desc(Action.timestamp)).limit(min(limit,100)).all(); return {'data':[{'action_id':r.action_id,'timestamp':r.timestamp.isoformat(),'status':r.status,'action_type':r.action_type,'agent':r.agent,'before_replicas':r.before_replicas,'after_replicas':r.after_replicas,'reward':r.reward,'confidence':r.confidence,'explanation':r.explanation,'rollback_performed':r.rollback_performed} for r in rows]}

@app.post('/cloud-accounts')
def cloud_account(c:CloudAccount): return {'status':'registered_demo','account':c.model_dump(),'write_actions_disabled_by_default':True}

@app.get('/prometheus')
def prometheus(s:Session=Depends(db)):
 m=latest(s)
 if not m:return PlainTextResponse('# no metrics\n')
 lines=[f'neuroswarm_cpu_usage {m.cpu_usage}',f'neuroswarm_memory_usage {m.memory_usage}',f'neuroswarm_latency_ms {m.latency_ms}',f'neuroswarm_cost_hour {m.estimated_cost_hour}',f'neuroswarm_replicas {m.replicas}']
 return PlainTextResponse('\n'.join(lines)+'\n',media_type='text/plain')

@app.post('/chat')
def chat(req:ChatRequest,s:Session=Depends(db)):
 q=req.message.lower(); m=latest(s)
 if 'pso' in q:return {'answer':'PSO is the optimization layer: particles encode candidate replica counts and the fitness function minimizes cost plus SLA/change penalties.'}
 if 'ppo' in q:return {'answer':'PPO is the evolution layer. It learns an action policy in the local cloud simulator; it is never the direct production writer.'}
 if 'snn' in q:return {'answer':snn.explain(snn.score([r.cpu_usage for r in s.query(Metric).order_by(desc(Metric.timestamp)).limit(16).all()]))}
 if 'queen' in q:return {'answer':'The Queen fuses Scout telemetry, Predictor forecasts, PSO candidates and safety constraints before selecting HOLD/SCALE/RESIZE/MIGRATE.'}
 if 'cost' in q:return {'answer':f"Current simulated hourly cost: ${m.estimated_cost_hour:.2f}" if m else 'No metrics yet.'}
 return {'answer':'Ask about Scout, Predictor, PSO, Queen, PPO, SNN, cost, SLA, optimization or rollback.'}

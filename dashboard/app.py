import os, requests, pandas as pd, streamlit as st, plotly.express as px
API=os.getenv('API_URL','http://localhost:8000')
st.set_page_config(page_title='NeuroSwarmOpti | Living Cloud Revolution',page_icon='🧠',layout='wide')
st.markdown('''<style> .block-container{padding-top:1rem;} .hero{padding:20px;border-radius:18px;background:linear-gradient(120deg,#0b1220,#14233d);color:white;} .agent{padding:12px;border:1px solid #ddd;border-radius:12px;margin:5px;} </style>''',unsafe_allow_html=True)
def get(p): return requests.get(API+p,timeout=10).json()
def post(p,**kw): return requests.post(API+p,timeout=15,**kw).json()
with st.sidebar:
 st.header('Demo Controls')
 if st.button('▶ Start / Tick',use_container_width=True): post('/simulator/tick'); st.rerun()
 if st.button('⚠ Inject Spike',use_container_width=True): post('/simulator/spike',params={'enabled':True}); post('/simulator/tick'); st.rerun()
 if st.button('✓ Clear Spike',use_container_width=True): post('/simulator/spike',params={'enabled':False}); st.rerun()
 if st.button('💥 Inject Failure',use_container_width=True): post('/simulator/failure',params={'enabled':True}); st.rerun()
 if st.button('🛡 Clear Failure',use_container_width=True): post('/simulator/failure',params={'enabled':False}); st.rerun()
 st.divider(); st.caption('All cloud mutations are simulated by default.')
try: m=get('/metrics')['data']
except Exception as e: st.error(str(e)); st.stop()
st.markdown('<div class="hero"><h1>🧠 NeuroSwarmOpti</h1><p>The Living Cloud Revolution — decentralized swarm intelligence for adaptive cloud cost optimization</p></div>',unsafe_allow_html=True)
if not m:
 st.info('Click Start / Tick to generate the first telemetry cycle.'); st.stop()
c1,c2,c3,c4,c5=st.columns(5); c1.metric('Cloud Cost / h',f"${m['estimated_cost_hour']:.2f}"); c2.metric('CPU',f"{m['cpu_usage']:.1%}"); c3.metric('Memory',f"{m['memory_usage']:.1%}"); c4.metric('Latency',f"{m['latency_ms']:.0f} ms"); c5.metric('Replicas',m['replicas'])
t1,t2,t3,t4,t5=st.tabs(['Executive Dashboard','Swarm Brain','AI Explainability','Live Simulation','Cloud Accounts'])
with t1:
 pred=get('/prediction'); an=get('/anomaly'); hist=get('/history')['data']; df=pd.DataFrame(hist)
 a,b,c=st.columns(3); a.metric('Predicted CPU',f"{pred['cpu_30s']:.1%}"); b.metric('Anomaly Score',f"{an['score']:.2f}"); c.metric('Forecast Method',pred['method'])
 if len(df)>1:
  st.plotly_chart(px.line(df,x='timestamp',y=['cpu_usage','memory_usage'],title='Resource trajectory'),use_container_width=True)
  st.plotly_chart(px.line(df,x='timestamp',y=['estimated_cost_hour','latency_ms'],title='Cost / latency trajectory'),use_container_width=True)
with t2:
 sw=get('/swarm')['data']; st.subheader('SENSE → PREDICT → ACT → EVOLVE')
 cols=st.columns(4); cols[0].metric('Scout nano-agents',sw['scouts']); cols[1].metric('Predictors',sw['predictors']); cols[2].metric('Actuators',sw['actuators']); cols[3].metric('Queen',sw['queen'])
 for title,items in [('Scout Agents',sw['scout_sample'])]:
  st.write('**'+title+'**'); st.json(items)
 st.write('**NATS subjects**'); st.code('\n'.join(sw['message_subjects']))
 st.write('**Spike intelligence**'); st.json(sw['spike'])
with t3:
 pred=get('/prediction'); an=get('/anomaly'); st.subheader('Why the AI recommends an action')
 st.write('**Predictor evidence**'); st.json(pred)
 st.write('**Anomaly evidence**'); st.json(an)
 if st.button('Run explainable optimization',type='primary'):
  r=post('/optimize',json={'execute':False}); st.json(r)
with t4:
 st.subheader('Traditional vs NeuroSwarmOpti')
 baseline=8*0.12; current=m['estimated_cost_hour']; savings=max(0,baseline-current); pct=(savings/baseline*100) if baseline else 0
 a,b=st.columns(2); a.metric('Baseline hourly cost',f'${baseline:.2f}'); b.metric('NeuroSwarm hourly cost',f'${current:.2f}',f'-{pct:.1f}%')
 st.info('Savings shown here are simulator measurements, not a guarantee. The benchmark runner records the exact scenario and result.')
 if st.button('Run Queen + PSO + safe execution',type='primary'): st.json(post('/optimize',json={'execute':True}))
 st.write('**Event log**'); acts=get('/actions')['data']; st.dataframe(pd.DataFrame(acts),use_container_width=True) if acts else st.info('No actions yet.')
with t5:
 st.subheader('Multi-cloud account registry')
 provider=st.selectbox('Provider',['AWS','Azure','GCP']); name=st.text_input('Account name','Demo Account'); region=st.text_input('Region','us-east-1' if provider=='AWS' else 'global')
 if st.button('Register demo account'): st.success(post('/cloud-accounts',json={'provider':provider,'name':name,'region':region,'demo':True}))
 st.caption('Production credentials are intentionally not collected in this demo UI; adapters are read-only until explicitly configured.')

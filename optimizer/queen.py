ACTIONS=['HOLD','SCALE_UP','SCALE_DOWN','RESIZE','MIGRATE']
def decide(state, pso_replicas):
    cpu=state['cpu']; pred=state['pred_cpu']; latency=state['latency']; sla=state['sla']
    if latency>sla or pred>0.82: action='SCALE_UP'
    elif pred<0.38 and cpu<0.45: action='SCALE_DOWN'
    else: action='RESIZE' if pso_replicas != state['replicas'] else 'HOLD'
    confidence=0.92 if action!='HOLD' else 0.78
    reason=f'Queen combined Scout telemetry, Predictor forecast, PSO candidate and SLA guardrail; selected {action}.'
    return {'action':action,'confidence':confidence,'reason':reason}

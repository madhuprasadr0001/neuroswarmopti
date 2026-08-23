# NeuroSwarmOpti

## AI-Powered Cloud Cost Optimization & Resource Intelligence Platform

**NeuroSwarmOpti** is a simulation-first, safety-aware cloud optimization platform that combines workload forecasting, anomaly detection, spiking-neural event detection, particle swarm optimization, reinforcement learning, multi-agent coordination, explainability, health verification, and rollback into a closed-loop resource optimization system.

The project is designed for cloud/FinOps/AIOps scenarios where infrastructure should be optimized for **cost without violating availability, performance, or safety constraints**.

> **Core idea:** Predict → Detect → Optimize → Decide → Protect → Act → Verify → Rollback → Learn

---

## 1. Problem

Cloud infrastructure converts infrastructure spending into continuously changing operational cost. Over-provisioned CPU/memory, idle replicas, poor capacity planning, traffic spikes, and reactive scaling can increase cost while creating performance risk.

Traditional autoscaling generally reacts to current utilization. NeuroSwarmOpti aims to make optimization more proactive by combining:

- future workload prediction
- anomaly detection
- temporal spike detection
- resource right-sizing
- cost-aware optimization
- reinforcement-learning policies
- multi-agent decision fusion
- safety constraints
- post-action health verification
- automatic rollback

The objective is not simply to minimize infrastructure cost. It is to minimize cost **subject to SLA, capacity, reliability, and safety constraints**.

---

## 2. What NeuroSwarmOpti Does

At a high level:

```text
Cloud / Simulator Telemetry
          ↓
   Cost Intelligence
          ↓
   Forecasting Engine
          ↓
 Isolation Forest + SNN
          ↓
     Swarm Agents
          ↓
         PSO
          ↓
         PPO
          ↓
        Queen
          ↓
     Safety Gate
          ↓
    Action Planner
          ↓
 Simulator / Kubernetes / Cloud Adapter
          ↓
  Health Verification
       ↙       ↘
    KEEP     ROLLBACK
       \       /
        Audit + Reward
             ↓
           Learn
```

The system is intentionally **simulation-first**. Real cloud mutations are disabled by default so that development and hackathon demonstrations cannot accidentally change production infrastructure.

---

# 3. Intelligence Components

| Component | Responsibility |
|---|---|
| Forecasting | Predict future workload/resource demand |
| Isolation Forest | Detect statistical anomalies |
| SNN detector | Detect temporal/spike events |
| Cost Intelligence | Estimate resource and workload cost |
| Right-sizing | Recommend CPU, memory, and replica requirements |
| PSO | Search candidate resource configurations |
| PPO | Learn resource-management policies |
| Swarm agents | Provide specialized cost/resource/risk perspectives |
| Queen | Fuse agent, optimizer, policy, and safety information |
| Safety Gate | Reject unsafe or excessive actions |
| Actuator | Execute or simulate approved actions |
| Health Verification | Determine whether an action improved the system |
| Rollback | Restore the previous state after failed actions |
| Explainability | Explain why an optimization decision was made |

---

# 4. Reference Engineering Foundations

NeuroSwarmOpti does not attempt to replace mature cloud-optimization concepts. It uses them as engineering references while keeping its own intelligence layer.

| Reference | Engineering lesson used by NeuroSwarmOpti |
|---|---|
| OptScale | Cloud cost modeling and cost visibility |
| OpenCost | Kubernetes resource/cost allocation |
| Crane | Forecasting and resource analytics |
| KRR | Right-sizing and resource recommendations |
| CloudPilot | Safe cloud optimization and production-oriented execution patterns |
| MARO | Multi-agent/environment/action organization |
| KISim | RL environment design and evaluation |
| Kubernetes Autoscaler | Practical resource-action execution patterns |

The differentiator is the combination of these engineering ideas with:

**PSO + SNN + PPO + Swarm Intelligence + Safety + Closed-Loop Verification**.

---

# 5. Current Project Status

The repository currently contains a working presentation/MVP stack.

### Implemented

- Training dataset generator
- Workload forecasting
- Forecast evaluation
- Isolation Forest anomaly detection
- Anomaly calibration
- SNN-compatible spike detector with deterministic fallback
- PSO optimizer
- PPO training/evaluation environment
- Swarm Scout/Predictor/Actuator/Queen structure
- AI orchestration
- Explainability
- Safety checks
- Simulated actuator
- Health/rollback simulation flow
- FastAPI API
- Streamlit dashboard
- PostgreSQL persistence models
- Redis service configuration
- NATS event-fabric integration boundary
- Prometheus configuration
- Docker/Docker Compose
- AWS/Azure/GCP adapter boundary
- Benchmarking script

### Being upgraded

- OpenCost/OptScale-inspired cost intelligence engine
- Multi-dimensional cost model
- KRR/Crane-inspired right-sizing
- CPU/memory/replica joint optimization
- Specialized Cost/Resource/Risk swarm agents
- Expanded PPO state/action space
- Explicit safety policy engine
- Kubernetes dry-run/execution adapter
- AWS/Azure/GCP read-only adapters
- Scenario-based benchmarking
- Stronger dataset and training pipeline
- Authentication/RBAC
- Production-grade audit and verification

> The repository must only claim features that are actually implemented and tested. Planned capabilities are deliberately listed separately.

---

# 6. Repository Structure

```text
NeuroSwarmOpti/
│
├── app/
│   ├── main.py                 # FastAPI application
│   ├── config.py               # Configuration
│   ├── db.py                   # Database connection
│   ├── db_init.py              # Database initialization
│   ├── events.py               # Event handling
│   ├── models.py               # Persistence models
│   └── simulator.py            # Simulation environment
│
├── actuator/
│   └── simulated.py            # Safe simulation actuator
│
├── dashboard/
│   └── app.py                  # Streamlit dashboard
│
├── integrations/
│   └── clouds.py               # Cloud provider abstraction
│
├── ml/
│   ├── predictor.py            # Workload forecasting
│   ├── anomaly.py              # Isolation Forest
│   └── snn_detector.py         # SNN/spike detection
│
├── optimizer/
│   ├── pso.py                  # Particle Swarm Optimization
│   └── queen.py                # Queen decision logic
│
├── orchestrator/
│   └── intelligence.py        # AI intelligence orchestration
│
├── swarm/
│   ├── scout.py
│   ├── predictor_agent.py
│   ├── actuator_agent.py
│   ├── queen_agent.py
│   └── orchestrator.py
│
├── training/
│   ├── train_forecaster.py
│   ├── train_anomaly.py
│   ├── train_ppo.py
│   ├── evaluate_ppo.py
│   └── benchmark.py
│
├── scripts/
│   └── generate_training_data.py
│
├── datasets/
│   └── README.md               # Dataset sourcing and preparation notes
│
├── models/
│   ├── workload_forecaster.joblib
│   ├── isolation_forest.joblib
│   └── queen_ppo.zip
│
├── configs/
│   └── policy.yaml
│
├── tests/
│   ├── test_intelligence.py
│   └── test_presentation_stack.py
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DEMO_SCRIPT.md
│   ├── EVALUATION.md
│   └── PRESENTATION_MAPPING.md
│
├── monitoring/
│   └── prometheus.yml
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

The following modules are part of the planned platform expansion:

```text
cost/
recommendation/
rl/
safety/
verification/
actuator/               # expanded with Kubernetes adapter
integrations/           # expanded with AWS/Azure/GCP adapters
 evaluation/
```

---

# 7. System Architecture

```text
                         ┌──────────────────────┐
                         │      Dashboard       │
                         │ Streamlit / FastAPI  │
                         └──────────┬───────────┘
                                    │
                              API / Auth
                                    │
                         ┌──────────▼───────────┐
                         │ Resource Intelligence│
                         └──────────┬───────────┘
                                    │
              ┌─────────────────────┼────────────────────┐
              ↓                     ↓                    ↓
       Cost Intelligence     Resource Analytics     Telemetry
              │                     │                    │
       OpenCost-inspired       KRR/Crane-inspired     Metrics
              │                     │                    │
              └─────────────────────┼────────────────────┘
                                    ↓
                            Forecasting Engine
                                    ↓
                         Isolation Forest + SNN
                                    ↓
                             Swarm Intelligence
                       ┌────────────┼────────────┐
                       ↓            ↓            ↓
                     Cost       Resource       Risk
                     Scout       Scout         Scout
                       └────────────┼────────────┘
                                    ↓
                                   PSO
                                    ↓
                                   PPO
                                    ↓
                                  Queen
                                    ↓
                              Safety Gate
                                    ↓
                              Action Planner
                                    ↓
              ┌─────────────────────┼────────────────────┐
              ↓                     ↓                    ↓
          Simulator            Kubernetes          Cloud Adapters
                                                  AWS / Azure / GCP
              └─────────────────────┼────────────────────┘
                                    ↓
                            Health Verification
                              ↙             ↘
                           KEEP           ROLLBACK
                              \             /
                               Audit / Reward
                                    ↓
                              Benchmark / Learn
```

---

# 8. Optimization Objective

The optimization target is multi-objective rather than simple cost minimization.

A conceptual objective is:

```text
Objective =
    cloud_cost
  + SLA_penalty
  + resource_waste
  + action_churn
  + risk_penalty
  + rollback_penalty
```

Subject to constraints such as:

```text
CPU utilization <= configured limit
Memory utilization <= configured limit
Latency <= SLA target
Error rate <= configured limit
Minimum replicas <= replicas <= maximum replicas
Maximum resource change <= safety limit
```

The exact weights are configuration parameters and must be validated experimentally.

---

# 9. Dataset Strategy

## 9.1 Development / smoke-test dataset

The repository includes a synthetic training-data generator for deterministic development and testing.

Generate it with:

```bash
python scripts/generate_training_data.py
```

Expected output location:

```text
data/processed/
├── workload.csv
└── telemetry.csv
```

The upgraded dataset pipeline should additionally produce:

```text
data/processed/cloud_workload.csv
```

with features such as:

```text
CPU usage
Memory usage
CPU request
Memory request
Request rate
Latency
Error rate
Replicas
Storage
Network
Hourly cost
Idle cost
Future CPU
Future memory
Future latency
Future request rate
```

## 9.2 Final dataset

Synthetic data is appropriate for development and controlled benchmarking, but final claims should use documented datasets or clearly labelled simulations.

Recommended final dataset sources include:

- Kubernetes/container telemetry
- OpenCost-style allocation data
- cloud billing/cost exports
- workload/request-rate time series
- CPU/memory utilization time series
- latency/error-rate metrics
- public cloud workload traces where licensing permits

For every final dataset record:

```text
source
license
collection period
sampling interval
number of samples
features
missing-value treatment
train/validation/test split
preprocessing
```

Never mix synthetic and real measurements without clearly labelling the source.

---

# 10. Dataset Splitting

For time-series forecasting, use chronological splits rather than random shuffling.

Recommended starting point:

```text
70% → training
15% → validation
15% → test
```

Example:

```text
TRAIN ────────────────┐
                      │
VALIDATION ───────────┤ chronological
                      │
TEST ────────────────┘
```

Avoid leakage from future telemetry into the training set.

---

# 11. Training Pipeline

The intended pipeline is:

```text
Dataset
   ↓
Validation / preprocessing
   ↓
Forecasting model
   ↓
Anomaly detector
   ↓
SNN spike detector
   ↓
Right-sizing recommendation
   ↓
PSO optimization
   ↓
PPO policy training
   ↓
Evaluation
   ↓
Benchmark
```

## Generate data

```bash
python scripts/generate_training_data.py
```

## Train forecasting model

```bash
python training/train_forecaster.py --input data/processed/cloud_workload.csv
```

If the current training script still expects the legacy input format, use its documented/default input and migrate it to `cloud_workload.csv` as part of the dataset upgrade.

## Train anomaly detector

```bash
python training/train_anomaly.py --input data/processed/telemetry.csv
```

## Train PPO

Development run:

```bash
python training/train_ppo.py --timesteps 100000
```

Longer candidate run:

```bash
python training/train_ppo.py --timesteps 250000
```

Final candidate run:

```bash
python training/train_ppo.py --timesteps 500000
```

Do not treat the number of timesteps as a quality guarantee. Select the final policy based on validation and benchmark results.

## Evaluate PPO

```bash
python training/evaluate_ppo.py
```

## Run intelligence tests

```bash
python -m pytest tests/test_intelligence.py -v
```

## Run presentation-stack tests

```bash
python -m pytest tests/test_presentation_stack.py -v
```

## Run all tests

```bash
python -m pytest tests -v
```

---

# 12. Cost Intelligence Upgrade

The current MVP contains a simulation cost model. The target platform expands this into a dedicated cost engine.

Target structure:

```text
cost/
├── __init__.py
├── models.py
├── pricing.py
├── engine.py
├── allocation.py
└── projection.py
```

Responsibilities:

- compute cost
- memory cost
- storage cost
- network cost
- request/service cost where applicable
- idle/waste estimation
- workload allocation
- namespace allocation
- hourly/daily/monthly projections
- candidate-action cost projection

The optimizer must call the cost engine rather than contain hard-coded pricing logic.

Example conceptual flow:

```text
Resource state
      ↓
CostEngine
      ↓
Current cost
      ↓
Candidate action
      ↓
Projected cost
      ↓
PSO objective
```

Simulation prices must be explicitly labelled as simulation prices. Current provider pricing should be retrieved from authoritative pricing/billing services when real integrations are enabled.

---

# 13. Right-Sizing Upgrade

The recommendation layer should estimate resource requirements using utilization distributions rather than only averages.

Target outputs:

```text
P50 recommendation
P90 recommendation
P95 recommendation
Safety margin
CPU recommendation
Memory recommendation
Replica recommendation
```

Example:

```text
Current:
  replicas = 8
  CPU request = 1000m
  memory request = 2Gi

Recommendation:
  replicas = 6
  CPU request = 650m
  memory request = 1.5Gi
```

Recommendations must be checked by the safety layer before execution.

---

# 14. PSO Optimization

The initial optimizer searches replica count. The target optimizer searches a resource configuration such as:

```text
[replicas, cpu_request, memory_request]
```

Example search bounds:

```text
replicas       = 2 ... 16
CPU request    = 0.25 ... 2.0
memory request = 0.5 ... 4.0 GiB
```

Each candidate is evaluated using:

```text
CostEngine
+ SLA constraints
+ resource pressure
+ waste
+ action churn
+ risk
```

The PSO implementation must remain independent from cloud-provider pricing and execution.

---

# 15. PPO / Reinforcement Learning

The PPO environment should represent the cloud optimization state.

Example observation features:

```text
CPU utilization
Memory utilization
Request rate
Latency
Current cost
Predicted CPU
Predicted memory
Predicted latency
Replicas
CPU request
Memory request
Anomaly score
SNN score
SLA margin
Previous action
Action frequency
```

Example action space:

```text
0 = HOLD
1 = SCALE_UP
2 = SCALE_DOWN
3 = CPU_UP
4 = CPU_DOWN
5 = MEMORY_UP
6 = MEMORY_DOWN
7 = RESIZE
```

Conceptual reward:

```text
reward =
    cost_savings
  - SLA_penalty
  - resource_waste
  - action_churn
  - risk_penalty
  - rollback_penalty
```

Reward weights must be configurable and evaluated rather than arbitrarily tuned for a desired benchmark result.

---

# 16. Swarm Intelligence

The swarm is designed around specialized agents rather than identical metric collectors.

Target agents:

```text
Cost Scout
    ↓
current cost / projected cost / waste / savings

Resource Scout
    ↓
CPU / memory / capacity / right-sizing

Risk Scout
    ↓
anomaly / SLA / blast-radius risk

Predictor Agent
    ↓
future workload

Optimizer Agent
    ↓
PSO candidate search

Policy Agent
    ↓
PPO action preference

Verifier Agent
    ↓
post-action health

Queen
    ↓
final decision fusion
```

---

# 17. Safety Architecture

Real infrastructure mutation is safety-sensitive. The platform therefore separates recommendation, validation, execution, and verification.

```text
AI recommendation
      ↓
Action Plan
      ↓
Safety Gate
      ↓
Approved / Blocked
      ↓
Execution
      ↓
Health verification
      ↓
KEEP / ROLLBACK
```

Safety controls include:

- minimum replicas
- maximum replicas
- maximum change per cycle
- cooldown
- hysteresis
- SLA protection
- anomaly-aware blocking
- confidence thresholds
- blast-radius limits
- mandatory health verification
- rollback on failed outcomes
- dry-run mode

Real cloud writes remain disabled by default.

---

# 18. Action Object

Actions should be represented as auditable objects containing:

```text
id
timestamp
provider
region
resource
resource_type
current_state
proposed_state
reason
predicted_cost
expected_savings
predicted_cpu
predicted_memory
predicted_latency
confidence
risk_score
safety_status
approval_status
rollback_state
```

This allows every decision to be reconstructed after the fact.

---

# 19. Cloud Execution Strategy

The execution layer should follow:

```text
CloudActuator
│
├── SimulatorAdapter
├── KubernetesAdapter
├── AWSAdapter
├── AzureAdapter
└── GCPAdapter
```

Each adapter should expose a consistent interface for:

```text
get_metrics()
get_cost()
get_resources()
get_pricing()
plan()
validate()
execute()
verify()
rollback()
```

Recommended rollout order:

```text
Simulator
   ↓
Kubernetes dry-run
   ↓
Kubernetes controlled execution
   ↓
AWS read-only
   ↓
Azure read-only
   ↓
GCP read-only
   ↓
Controlled write operations
```

Never enable production writes during a hackathon demonstration.

---

# 20. Health Verification

After an approved action:

```text
Execute
   ↓
Stabilization window
   ↓
Collect metrics
   ↓
Compare before/after
   ↓
Evaluate SLA
   ↓
KEEP / ROLLBACK
```

Verify at minimum:

- CPU
- memory
- latency
- error rate
- throughput/request rate
- SLA status
- cost

The outcome should be persisted and used to evaluate the decision.

---

# 21. Benchmarking

The benchmark must compare multiple strategies rather than reporting a single optimized number.

Required baselines:

```text
1. No optimization
2. Threshold/rule-based scaling
3. PSO only
4. PPO only
5. NeuroSwarmOpti
```

Required metrics:

```text
baseline cost
optimized cost
savings %
SLA violation rate
P95 latency
CPU utilization
memory utilization
resource waste
action count
action churn
rollback count
decision latency
anomaly detection metrics
```

Run:

```bash
python training/benchmark.py
```

Final benchmark output must be generated from the experiment. Do not manually enter performance numbers into the dashboard or presentation.

---

# 22. Recommended Benchmark Scenarios

At minimum:

### Stable workload

Expected behavior: minimal unnecessary actions.

### Traffic spike

Expected behavior: proactive scale-up based on predicted demand.

### Idle workload

Expected behavior: scale-down/right-sizing while maintaining safety margins.

### Anomaly

Expected behavior: anomaly/SNN detection increases risk awareness and prevents unsafe optimization.

### Failed action

Expected behavior: health verification detects degradation and triggers rollback.

### Oscillating workload

Expected behavior: cooldown/hysteresis reduces action churn.

### Cost-pressure workload

Expected behavior: right-sizing finds waste while respecting SLA constraints.

---

# 23. API

Start FastAPI:

```bash
uvicorn app.main:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

The API is intended to expose:

```text
optimization
simulation
telemetry
cloud-account configuration
health verification
benchmark results
```

Authentication/RBAC is a platform-hardening step and must be enabled before exposing mutation endpoints to untrusted users.

---

# 24. Dashboard

Start Streamlit:

```bash
streamlit run dashboard/app.py
```

Recommended dashboard sections:

```text
Executive Intelligence
Cost Intelligence
Resource Recommendations
Swarm Brain
Optimization Decision
Safety Timeline
Action History
Benchmark Results
```

The dashboard should distinguish:

```text
CURRENT
PREDICTED
RECOMMENDED
APPROVED
EXECUTED
VERIFIED
ROLLED BACK
```

---

# 25. Docker

Build and start the stack:

```bash
docker compose up --build
```

Expected services include the application stack defined in `docker-compose.yml`.

Typical endpoints:

```text
Dashboard:  http://localhost:8501
API:        http://localhost:8000/docs
Prometheus: http://localhost:9090
```

Use:

```bash
docker compose down
```

to stop the stack.

---

# 26. Local Python Setup

Create a virtual environment.

Windows CMD:

```cmd
python -m venv venv
venv\Scripts\activate
```

Upgrade pip:

```cmd
python -m pip install --upgrade pip
```

Install dependencies:

```cmd
pip install -r requirements.txt
```

Verify Python and pip belong to the same environment:

```cmd
where python
where pip
python --version
python -m pip --version
```

Always prefer:

```cmd
python -m pip install <package>
```

rather than a global `pip` command when debugging virtual-environment issues.

---

# 27. Full Development Run

After dependencies are installed:

```cmd
python scripts\generate_training_data.py
python training\train_forecaster.py --input data\processed\cloud_workload.csv
python training\train_anomaly.py --input data\processed\telemetry.csv
python training\train_ppo.py --timesteps 100000
python training\evaluate_ppo.py
python -m pytest tests -v
python training\benchmark.py
```

Then start the API:

```cmd
uvicorn app.main:app --reload
```

In a second terminal:

```cmd
streamlit run dashboard\app.py
```

---

# 28. Environment Variables

Copy:

```bash
.env.example
```

to:

```text
.env
```

Do not commit secrets.

Use:

```text
.env.example
```

as the template for required configuration.

Never put long-lived AWS, Azure, GCP, database, or API credentials into source code.

---

# 29. Security Rules

The following rules are mandatory:

1. Real cloud writes are disabled by default.
2. Cloud credentials must not be committed.
3. Use least-privilege cloud identities.
4. Prefer read-only credentials during development.
5. Use dry-run mode before controlled writes.
6. Validate every action through the safety gate.
7. Verify health after every mutation.
8. Keep rollback information for every mutation.
9. Never allow an ML model to bypass safety policy.
10. Log all important decisions and actions.

---

# 30. Failure and Rollback Demo

A complete demonstration should show:

```text
Normal workload
      ↓
Optimization recommendation
      ↓
Safety approval
      ↓
Action execution
      ↓
Health check
      ↓
KEEP
```

Then inject a failure:

```text
Optimization recommendation
      ↓
Safety approval
      ↓
Action execution
      ↓
Health degradation
      ↓
ROLLBACK
      ↓
Previous state restored
```

This closed-loop behavior is one of the key differentiators of NeuroSwarmOpti.

---

# 31. Explainability

Every optimization recommendation should be explainable in terms of:

```text
Why was an action proposed?
What workload was predicted?
What anomaly was detected?
What configurations did PSO evaluate?
What did PPO prefer?
What did the swarm agents report?
What safety constraints were checked?
What cost saving was expected?
What risk was identified?
Why was the action kept or rolled back?
```

Example explanation format:

```text
Decision: SCALE_DOWN

Reason:
Forecasted demand remains below current capacity.

Current:
8 replicas

Recommended:
6 replicas

Expected effect:
Lower compute cost

Safety:
SLA margin remains above configured threshold.

Confidence:
Model-generated confidence value

Verification:
Post-action health check required
```

All displayed values should be generated from actual runtime data.

---

# 32. Testing Strategy

Testing is divided into:

### Unit tests

Cost calculation, recommendation logic, safety policies, PSO objective, reward functions.

### Integration tests

Forecast → anomaly → optimizer → safety → actuator → verification.

### Scenario tests

Spike, idle, anomaly, failure, oscillation, and cost-pressure workloads.

### Regression tests

Ensure the original presentation MVP continues to work after platform upgrades.

Run:

```bash
python -m pytest tests -v
```

---

# 33. Development Roadmap

## Phase 1 — Data

- [x] Synthetic dataset generator
- [ ] Cloud-resource feature expansion
- [ ] Anomaly scenario dataset
- [ ] Stable/spike/idle/failure scenario datasets
- [ ] Final documented dataset sources

## Phase 2 — Intelligence

- [x] Forecasting
- [x] Isolation Forest
- [x] SNN detector
- [x] PSO
- [x] PPO
- [ ] Multi-dimensional PSO
- [ ] Improved PPO environment
- [ ] Specialized swarm agents

## Phase 3 — Cost / Resource Intelligence

- [ ] CostEngine
- [ ] Cost allocation
- [ ] Cost projection
- [ ] Waste detection
- [ ] P50/P90/P95 recommendation
- [ ] CPU right-sizing
- [ ] Memory right-sizing
- [ ] Replica right-sizing

## Phase 4 — Safety / Execution

- [x] Simulation actuator
- [x] Basic rollback flow
- [ ] Explicit safety policy engine
- [ ] Cooldown
- [ ] Hysteresis
- [ ] Blast-radius limits
- [ ] Kubernetes dry-run adapter
- [ ] Kubernetes controlled adapter
- [ ] AWS read-only adapter
- [ ] Azure read-only adapter
- [ ] GCP read-only adapter

## Phase 5 — Evaluation

- [x] Basic benchmark
- [ ] Rule-based baseline
- [ ] PSO baseline
- [ ] PPO baseline
- [ ] Scenario benchmark suite
- [ ] Statistical reporting
- [ ] Reproducible benchmark artifacts

## Phase 6 — Product

- [x] FastAPI
- [x] Streamlit
- [x] PostgreSQL models
- [x] Docker
- [ ] Authentication
- [ ] RBAC
- [ ] Complete audit history
- [ ] Production deployment configuration

---

# 34. Recommended Implementation Order

Do not implement the roadmap randomly.

```text
1. Dataset expansion
2. Forecasting migration to the new dataset
3. CostEngine
4. CostEngine tests
5. Right-sizing
6. Multi-variable PSO
7. Cost/Resource/Risk agents
8. Safety policy engine
9. PPO environment upgrade
10. PPO retraining
11. Health verification
12. Rollback integration
13. Kubernetes dry-run
14. AWS/Azure/GCP read-only adapters
15. Benchmark scenarios
16. Baseline comparison
17. Dashboard upgrade
18. Authentication/RBAC
19. Docker integration
20. Final regression tests
21. Final benchmark
22. Final demo
```

Do not retrain the old PPO model as the final model after changing its observation/action space. Train a new policy after the environment is upgraded.

---

# 35. Judging Demo

Recommended 7-minute flow:

### 0:00–0:45 — Problem

Show cloud cost waste and the difference between reactive autoscaling and predictive optimization.

### 0:45–1:45 — Architecture

Show:

```text
Predict → Detect → Optimize → Decide → Protect → Act → Verify
```

### 1:45–2:45 — Normal workload

Show telemetry, forecast, cost, and current resource state.

### 2:45–3:45 — Spike

Inject a workload spike and show:

```text
Forecast
SNN/anomaly signal
PSO candidates
PPO policy
Queen decision
```

### 3:45–4:45 — Cost optimization

Show current vs projected cost and resource recommendation.

### 4:45–5:45 — Safety

Show safety gate and action plan.

### 5:45–6:30 — Failure

Inject failure and demonstrate health verification + rollback.

### 6:30–7:00 — Benchmark

Show measured comparison:

```text
No optimization
Rule based
PSO
PPO
NeuroSwarmOpti
```

Use only measured benchmark values.

---

# 36. What Makes NeuroSwarmOpti Different

The project is not positioned as another standalone forecasting model or autoscaler.

Its intended contribution is a **closed-loop, multi-agent, cost-aware optimization architecture** where different AI methods operate at different decision stages.

```text
Forecasting
    → What is likely to happen?

Anomaly + SNN
    → Is the workload behaving abnormally?

Right-sizing
    → What resources are actually required?

PSO
    → Which configuration is mathematically promising?

PPO
    → Which action policy is preferable over time?

Swarm
    → What do specialized agents recommend?

Queen
    → What should the system decide?

Safety
    → Is the action allowed?

Actuator
    → How should it be executed?

Verification
    → Did it actually work?

Rollback
    → Can the system safely recover?
```

This separation gives each algorithm a defined responsibility rather than using multiple models only for presentation complexity.

---

# 37. Claims and Research Discipline

Do not claim:

- production cloud savings without production measurements
- real AWS/Azure/GCP mutation if only simulation is enabled
- real-time cloud cost accuracy from synthetic prices
- 99.9% availability without measured evidence
- 70–90% cost savings without benchmark evidence
- autonomous production control without safety validation

Use wording such as:

> "simulation benchmark"

> "prototype"

> "dry-run cloud adapter"

> "measured on the supplied workload scenario"

> "projected savings"

until real-world validation supports stronger claims.

---

# 38. License

See `LICENSE` for the project's license terms.

Reference projects remain subject to their own licenses. NeuroSwarmOpti should not copy source code, trademarks, or licensed components from reference repositories unless their licenses permit the intended use.

---

# 39. Quick Start

For the fastest local development cycle:

```bash
# Activate environment
# Windows CMD:
venv\Scripts\activate

# Install dependencies
python -m pip install -r requirements.txt

# Generate development data
python scripts/generate_training_data.py

# Train models
python training/train_forecaster.py --input data/processed/cloud_workload.csv
python training/train_anomaly.py --input data/processed/telemetry.csv
python training/train_ppo.py --timesteps 100000

# Evaluate
python training/evaluate_ppo.py
python training/benchmark.py

# Test
python -m pytest tests -v

# Run API
uvicorn app.main:app --reload

# Run dashboard in another terminal
streamlit run dashboard/app.py
```

Or run the Docker stack:

```bash
docker compose up --build
```

---

# 40. Final Project Vision

NeuroSwarmOpti aims to evolve from a simulation-first hackathon MVP into a cloud resource intelligence platform capable of:

```text
Observe
   ↓
Understand
   ↓
Predict
   ↓
Detect
   ↓
Optimize
   ↓
Decide
   ↓
Validate
   ↓
Act
   ↓
Verify
   ↓
Rollback when necessary
   ↓
Learn from outcomes
```

The final principle is simple:

> **Do not optimize blindly. Predict first, optimize under constraints, execute safely, verify the result, and learn from what happened.**

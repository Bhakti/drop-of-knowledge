# Capstone Lab — BFSI AI Platform Capacity and Cost Optimisation

## Scenario
A retail bank is introducing an internal AI assistant for employee policy search and onboarding case summaries. The service uses RAG and a managed or self-hosted LLM. It must support business-hour peaks, predictable service objectives and controlled operating cost.

The assistant is informational. It cannot approve applications, make credit decisions, change customer records or bypass identity and access controls.

All workload figures below are illustrative planning assumptions for this exercise—not industry benchmarks or a production sizing recommendation.

## Starting workload assumptions
| Parameter | Illustrative assumption |
|---|---:|
| Active employees | 4,000 |
| Requests per active employee per day | 12 |
| Business-hour concentration | 75% of daily requests in 8 hours |
| Peak multiplier over average business-hour rate | 2.5x |
| Average input tokens | 1,800 |
| Average output tokens | 350 |
| Average end-to-end latency target | Define in your design |
| Availability objective | Propose and justify |
| Monthly growth assumption | 8% |

State any additional assumptions. Do not treat the average token count as a full distribution; include short, median and long-context cases in the test plan.

## Reference architecture

```mermaid
flowchart LR
    U[Employee channels] --> G[API gateway and identity]
    G --> Q[Admission control and workload queues]
    Q --> O[AI orchestration]
    O --> R[Retrieval and reranking]
    O --> M[Model gateway and routing]
    R --> O
    M --> P[Managed or self-hosted model serving]
    O --> T[Approved tools and policy services]
    O --> X[Response and citations]
    X --> U
    Q --> S[Autoscaling and capacity controls]
    R --> V[Retrieval cache and vector store]
    S --> P
    G --> OBS[Telemetry, FinOps and SLO monitoring]
    O --> OBS
    P --> OBS
    V --> OBS
```

## Work packages

### 1. Workload and SLO definition
Calculate daily request volume, average business-hour RPS and illustrative peak RPS using the supplied assumptions. Define latency budgets for gateway, retrieval, model prefill/decode and orchestration. Specify TTFT, completion latency, success rate and queue-age objectives.

### 2. Capacity model
Estimate average concurrency using Little's Law once you have selected an assumed service time. Explain why this does not by itself determine GPU count or model replicas. Identify the measurements required from a representative benchmark.

### 3. Serving strategy
Compare managed API, dedicated endpoint and self-hosted inference. Assess data residency, security, quota risk, operational capability, elasticity, performance, cost predictability and exit strategy. Recommend an approach and record an ADR.

### 4. Performance optimisation
Prioritise at least six opportunities across model routing, prompt/context reduction, retrieval tuning, caching, batching, parallel execution, output limits and deterministic workflow steps. For each, state expected benefit, quality risk and validation method.

### 5. FinOps model
Build baseline, peak and growth scenarios. Include model input/output usage, retrieval, compute, storage, observability, support, human review, idle capacity and contingency. Report monthly cost and cost per successful task. Keep all price assumptions explicit and replace them with actual quotes or measured rates before any real investment decision.

### 6. Performance validation
Define load, stress, spike, soak, failover and cold-start tests. Record the workload distribution, concurrency, model and serving versions, hardware, retrieval configuration, latency percentiles, throughput, error rates, quality scores and unit costs.

### 7. Resilience and degradation
Define safe behaviour for model-provider outage, vector-store slowdown, quota exhaustion, traffic spikes and identity-service failure. Preserve authorization, audit and human-review controls in every fallback.

### 8. Governance and roadmap
Create an optimisation backlog ranked by value, effort, risk and evidence. Assign owners for SLOs, capacity, budgets, security and operational readiness.

## Required deliverables
1. workload-profile.md — assumptions, volume and traffic model.
2. slo-and-latency-budget.md — measurable objectives and critical path.
3. capacity-plan.md — concurrency, bottlenecks, headroom and validation needs.
4. serving-architecture.md — deployment comparison and selected pattern.
5. cost-model.xlsx or cost-model.csv — transparent scenarios and unit economics.
6. performance-test-plan.md and performance-test-report.md.
7. degradation-matrix.md — failure modes, fallbacks and owners.
8. optimisation-roadmap.md — prioritised actions and expected trade-offs.
9. Architecture diagram and at least three ADRs.

## Acceptance criteria
- Demand calculations are reproducible and assumptions are visible.
- Peak and burst demand are considered, not just daily averages.
- Latency is decomposed into measurable component budgets.
- Capacity estimates are validated against representative benchmarks.
- Cost per successful task is reported alongside quality.
- Optimisations include quality, security and reliability regression checks.
- Load and failure tests cover the agreed workload profile.
- Degradation preserves identity, authorization, audit and safety controls.
- Capacity, SLO and budget owners are explicitly identified.

## Architecture review questions
1. What is the dominant bottleneck under peak traffic?
2. Which workload should be isolated from interactive traffic?
3. What is the cost and latency impact of long-context requests?
4. How much headroom is required for failover and growth?
5. Which optimisations reduce cost without unacceptable quality loss?
6. What is the safe operating mode when the model provider is unavailable?

## Final outcome
Present a capacity-backed architecture recommendation, scenario-based cost forecast, measured performance evidence, residual risks and a phased optimisation roadmap.

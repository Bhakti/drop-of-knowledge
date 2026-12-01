# Hands-on Lab — Production-Grade Banking AI Platform

## Objective

Design a production-ready architecture for an internal banking policy assistant. The assistant retrieves approved policy content and prepares evidence-backed explanations for authorized employees. This lab focuses on platform architecture and operations—not on automating regulated decisions.

**Use synthetic data and mock services only. Do not use real customer data, production credentials or live banking integrations.**

## Business requirements

- Employees authenticate through an enterprise identity provider.
- Answers are grounded in approved policy documents with source references.
- Access to documents respects user entitlements.
- The platform supports interactive and batch workloads.
- Model/provider usage is centrally governed and metered.
- Quality and safety are evaluated before release.
- Operations teams can trace requests, detect incidents and recover service.
- Unavailable AI services degrade safely to approved manual channels.

## Reference architecture

```mermaid
flowchart TD
    U[Employee Portal] --> E[Enterprise Identity + API Edge]
    E --> A[AI Application]
    A --> P[Policy Enforcement]
    A --> G[LLM Gateway]
    A --> R[Permission-aware Retrieval]
    R --> V[(Versioned Vector Index)]
    V --> D[Governed Policy Repository]
    G --> M[Approved Model Endpoints]
    A --> H[Human Review / Escalation]
    A --> O[Audit + Observability]
    G --> O
    R --> O
    CI[CI/CD + Evaluation Gates] --> A
    CI --> G
```

## Work packages

### 1. Architecture and NFRs
Create context/container diagrams. Define availability, p95 latency, quality, freshness, recovery, privacy and cost objectives. Mark trust boundaries and dependencies.

### 2. Knowledge operations
Create a synthetic policy corpus. Implement ingestion, metadata, versioning, permission attributes and an evaluation set. Demonstrate withdrawal and re-indexing of a document.

### 3. Model access
Define an LLM gateway contract with approved model IDs, workload identity, quota, timeout, telemetry and explicit fallback rules. A mock gateway is acceptable.

### 4. Application and retrieval
Implement a thin API that authenticates a synthetic user, retrieves only entitled documents and returns an answer with source identifiers. Validate the response schema.

### 5. LLMOps
Create a release manifest for application, prompt, model, index and evaluation dataset versions. Add automated tests and quality/safety release gates.

### 6. Observability
Propagate a correlation ID across API, retrieval, model and tool spans. Produce a dashboard specification for latency, errors, quality, usage and cost. Avoid logging raw sensitive content.

### 7. Security and resilience
Threat-model prompt injection, cross-user retrieval leakage, secret exposure and provider outage. Test timeout, throttling, malformed model output and stale index behaviour.

### 8. Operations
Write runbooks for model outage, quality regression, data freshness incident, security event and runaway spend. Define owner, detection signal, immediate action, escalation and recovery verification.

## Suggested repository structure

```text
production-banking-ai/
├── app/
│   ├── api/
│   ├── retrieval/
│   ├── gateway/
│   └── policy/
├── data/
│   ├── synthetic_policies/
│   └── evaluation_cases/
├── evals/
├── tests/
├── infra/
├── docs/
│   ├── architecture/
│   ├── threat-model.md
│   ├── release-manifest.md
│   ├── slo-and-capacity.md
│   └── runbooks/
└── README.md
```

## Acceptance criteria

- Authenticated users can retrieve only documents they are entitled to access.
- Every answer contains source references or clearly states that evidence is insufficient.
- Prompt injection in a source document cannot grant capabilities or override policy.
- Model access passes through a governed gateway abstraction.
- Prompt, model, index and evaluation versions are traceable.
- Automated evaluation gates can block a failing release.
- Traces connect API, retrieval and model activity without exposing secrets or unnecessary personal data.
- Provider outage and stale knowledge scenarios degrade safely.
- Runbooks identify owners, actions and recovery checks.
- Cost and capacity assumptions are documented and testable.

## Deliverables for an architecture review

1. Context, container and deployment diagrams.
2. NFR and SLO catalogue with measurement method.
3. Data-flow and threat model.
4. Model/provider decision record.
5. Release pipeline and evaluation report.
6. Observability dashboard specification.
7. Resilience and disaster recovery plan.
8. Cost estimate and operating model.
9. Demo using synthetic policies and test identities.

## Reflection questions

- What makes this platform production-ready beyond a working answer?
- Which controls belong in the gateway, application, retrieval service and domain layer?
- How do you detect a quality regression when availability and latency remain healthy?
- What is the safe user experience during a model outage?
- How would you prove which source, index, prompt and model version produced an answer?
- Which components need independent scaling and why?

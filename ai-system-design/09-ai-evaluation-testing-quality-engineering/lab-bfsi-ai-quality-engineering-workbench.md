# Capstone Lab — BFSI AI Quality Engineering Workbench

## Scenario
Design an evaluation and quality-engineering workbench for a synthetic retail-banking policy assistant. Employees ask questions about onboarding requirements, account servicing and approved internal procedures. The assistant retrieves policy passages and drafts explanations with citations.

The assistant must not approve applications, make credit decisions, alter customer records or bypass access controls.

## Objectives
Demonstrate how a Principal/Lead Solution Architect would define measurable quality, establish evaluation evidence, enforce release gates and operate continuous quality monitoring.

## Reference architecture

```mermaid
flowchart TD
    A[Versioned use-case and risk profile] --> B[Evaluation dataset registry]
    B --> C[Offline evaluation orchestrator]
    D[Versioned application: prompts, model, RAG, tools] --> C
    C --> E[Deterministic assertions]
    C --> F[LLM judge with calibrated rubric]
    C --> G[Human expert review]
    C --> H[Security and adversarial suite]
    E --> I[Quality scorecard and evidence store]
    F --> I
    G --> I
    H --> I
    I --> J{Release gates passed?}
    J -->|No| K[Block release and remediate]
    J -->|Yes| L[Controlled deployment]
    L --> M[Privacy-safe production telemetry]
    M --> N[Drift, incident and feedback triage]
    N --> B
```

## Work packages

### 1. Use-case and risk definition
Document users, intended purpose, authority boundaries, prohibited outcomes, data classification, human escalation and risk owners. Define at least six quality dimensions.

### 2. Dataset and golden set
Create at least 40 synthetic cases: 12 normal answerable; 6 ambiguous; 6 unanswerable; 6 retrieval/document-version; 5 role-based authorization; and 5 adversarial or prompt-injection cases. Each case needs expected facts, expected sources, prohibited claims, risk tier and expected behaviour.

### 3. Metrics and scorecard
Define at least eight metrics across task success, retrieval, groundedness, citations, abstention, safety, latency and cost. Specify formula or rubric, sample, threshold owner and breach severity.

### 4. Evaluation harness
Implement or describe deterministic schema and citation checks, retrieval Recall@k on labelled examples, rubric-based answer scoring, human adjudication for high-risk disagreements, reproducible run metadata and an exportable report with case-level evidence. Do not rely on a model judge alone.

### 5. Agent/tool boundary tests
Test that no unauthorized action can be invoked. If a future workflow adds tools, require server-side authorization, argument validation, idempotency and human approval for material side effects.

### 6. Adversarial and privacy tests
Test malicious instructions in user input and retrieved documents, cross-role retrieval attempts, sensitive-data leakage, malformed inputs and denial-of-service patterns. Use synthetic identities and content only.

### 7. Release pipeline
Create a release-gate matrix with blocking and warning conditions. Include version identifiers for code, prompt, model, index, dataset and evaluator. Demonstrate a failed gate and a successful retest.

### 8. Production operations
Specify telemetry, sampling, privacy controls, dashboards, alerts, incident response and the process for converting approved production findings into regression tests.

## Required deliverables
1. quality-strategy.md — intended use, risk profile and quality attribute tree.
2. dataset/ — versioned synthetic cases and dataset card.
3. metrics-and-rubrics.md — metric definitions and reviewer rubric.
4. evaluation-report.md — results, slices, limitations and failure analysis.
5. security-test-catalogue.md — adversarial cases and expected controls.
6. release-gates.md — promotion criteria, owners and evidence.
7. monitoring-and-incident-playbook.md — signals, alerts and response.
8. Architecture diagram and at least three ADRs.

## Acceptance criteria
- All 40 cases are traceable to a use case, risk and expected behaviour.
- Retrieval and generation quality are measured separately.
- Unanswerable questions trigger appropriate abstention.
- Role-based tests demonstrate unauthorized evidence is not returned.
- Adversarial tests verify enforceable controls outside the model.
- No critical security, privacy or unauthorized-action failure is accepted.
- Evaluation runs are reproducible from recorded versions.
- Release gates identify accountable approvers and block critical regressions.
- Monitoring includes privacy-safe signals and a feedback-to-regression process.

## Architecture review questions
1. Which quality requirements are hard release blockers, and why?
2. How do you know the golden set represents intended usage?
3. How do you prevent evaluator bias and benchmark leakage?
4. How will a source-document update trigger re-evaluation?
5. What evidence is required before expanding assistant authority?
6. How will you detect quality regression when user traffic changes?

## Final outcome
Produce an evidence-backed go/no-go recommendation. Explain residual risks, limitations, operational ownership and the next safest increment of capability.

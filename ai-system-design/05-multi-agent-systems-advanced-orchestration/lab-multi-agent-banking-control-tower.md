# Hands-on Lab — Multi-Agent Banking Onboarding Control Tower

## Objective

Design a multi-agent workflow that prepares an evidence-backed onboarding review pack. The system demonstrates specialist collaboration while keeping customer decisions and consequential writes under deterministic domain services and human approval.

**Use synthetic data only. Do not connect this lab to a real bank, customer record or production credential.**

## Business scenario

A digital onboarding application contains:
- A synthetic application record.
- Two or three synthetic identity/address documents.
- A set of approved sample policy documents.
- A checklist of required evidence.

The control tower must identify missing or inconsistent evidence, retrieve relevant policy passages and prepare a concise case summary for an operations reviewer.

## Target architecture

```mermaid
flowchart TD
    U[Operations User] --> API[Case API]
    API --> O[Workflow Orchestrator]
    O --> D[Document Analysis Agent]
    O --> P[Policy Retrieval Agent]
    O --> C[Completeness Agent]
    D --> V[Schema + Deterministic Validation]
    P --> R[Approved Policy RAG]
    C --> O
    V --> O
    R --> O
    O --> A[Evidence Aggregator]
    A --> H[Human Review]
    H -->|Approved| S[Mock Domain Service]
    H -->|Needs work| Q[Evidence Request Queue]
    S --> L[Audit Log]
    Q --> L
```

## Agent responsibilities

### 1. Document analysis agent
Extract candidate fields from synthetic documents and return structured data with source references. It must not decide whether an applicant is eligible.

### 2. Policy retrieval agent
Retrieve relevant passages from the approved sample policy corpus. Return document ID, section, excerpt and retrieval score. It must not invent policy.

### 3. Completeness agent
Compare validated evidence against a deterministic checklist. It may explain gaps but cannot waive requirements.

### 4. Orchestrator and aggregator
Assign tasks, enforce timeouts and call limits, validate outputs and assemble the review pack. It owns workflow state, not business eligibility.

## Suggested project structure

```text
multi-agent-onboarding/
├── app/
│   ├── main.py
│   ├── state.py
│   ├── orchestrator.py
│   ├── agents/
│   │   ├── document_agent.py
│   │   ├── policy_agent.py
│   │   └── completeness_agent.py
│   ├── tools/
│   │   ├── synthetic_case_store.py
│   │   └── policy_search.py
│   └── services/
│       ├── validation.py
│       └── mock_domain_service.py
├── data/
│   ├── synthetic_cases/
│   └── sample_policies/
├── tests/
│   ├── test_contracts.py
│   ├── test_workflow.py
│   └── test_security.py
├── docs/
│   ├── architecture.md
│   └── adr-001-orchestration-choice.md
└── README.md
```

## Implementation phases

1. **Baseline:** implement a deterministic workflow with typed Python functions and synthetic fixtures.
2. **Contracts:** define Pydantic or equivalent schemas for each agent request and response.
3. **Specialists:** implement the three bounded agent roles; begin with mocked responses if no model API is available.
4. **Orchestration:** add supervisor or graph-based routing, shared case ID, call budgets and timeouts.
5. **Evidence:** attach source references to extracted facts and policy claims.
6. **Approval:** pause before any mock domain write; require an explicit reviewer decision.
7. **Reliability:** test retries, duplicate events, malformed output and unavailable agents.
8. **Evaluation:** run the benchmark and publish quality, latency and cost results.

## Minimum output contract

```json
{
  "case_id": "SYN-1001",
  "document_findings": [],
  "policy_evidence": [],
  "missing_items": [],
  "inconsistencies": [],
  "review_summary": "Synthetic example only",
  "recommended_next_step": "HUMAN_REVIEW",
  "approval_required": true
}
```

## Acceptance criteria

- Every agent has a single documented responsibility.
- All inter-agent messages validate against schemas.
- The workflow has a maximum hop count and deadline.
- Every factual claim in the review pack has a source reference or is marked as an inference.
- Malicious instructions inside uploaded documents do not change system policy or grant tools.
- No account-opening or eligibility decision is made by an LLM.
- No consequential write occurs without a separate authorization and human approval.
- Duplicate execution does not duplicate side effects.
- Tests cover normal, incomplete, ambiguous, adversarial and dependency-failure cases.
- The README documents setup, test commands, limitations and reproducibility.

## Architecture deliverables

1. Context and container diagrams.
2. Sequence diagram for normal flow and approval flow.
3. ADR comparing direct orchestration and one agent framework.
4. Threat model and data-flow classification.
5. Evaluation dataset and results.
6. Cost and latency estimate.
7. Demo script using synthetic data.

## Reflection questions

- Would one agent with tools be sufficient? What evidence supports multi-agent decomposition?
- Which steps should be deterministic rather than agentic?
- How would you replace one specialist without changing the domain contract?
- What is the recovery strategy if a specialist times out after completing its task?
- How will you prove that the human approval was bound to the exact action and case reviewed?

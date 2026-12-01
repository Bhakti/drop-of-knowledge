# 2. Requirements and Use Cases

## Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Create an onboarding application using validated synthetic customer data. | Must |
| FR-02 | Return the current status and next required action. | Must |
| FR-03 | Determine required fields/documents from deterministic rules. | Must |
| FR-04 | Identify missing information and request completion. | Must |
| FR-05 | Invoke mock identity/KYC and fraud checks through narrow tools. | Must |
| FR-06 | Evaluate eligibility through deterministic rules, not model judgement. | Must |
| FR-07 | Route configured exceptions to a human-review queue. | Must |
| FR-08 | Record lifecycle changes, tool outcomes, policy decisions, and review actions. | Must |
| FR-09 | Handle timeouts and retries without duplicate consequential actions. | Should |
| FR-10 | Allow an agent to explain a state and suggest permitted next steps. | Should |
| FR-11 | Provide an offline/mock mode requiring no paid APIs. | Must |

## Non-functional requirements

| ID | Requirement |
|---|---|
| NFR-01 | Security: deny by default; validate all tool inputs and state transitions. |
| NFR-02 | Privacy: synthetic data only; minimise and redact logged information. |
| NFR-03 | Auditability: events include timestamp, application ID, actor/component, action, outcome and correlation ID where applicable. |
| NFR-04 | Resilience: explicit timeout, unavailable, retryable and terminal failure outcomes. |
| NFR-05 | Testability: domain rules and workflow transitions are testable without an LLM. |
| NFR-06 | Portability: local Windows development with a documented Python environment. |
| NFR-07 | Cost: no paid API or cloud dependency for the baseline demo. |
| NFR-08 | Explainability: customer-facing explanations distinguish verified facts from suggestions. |

## Use case: complete onboarding
1. Customer creates an application.
2. API validates the request.
3. Workflow checks required fields and documents.
4. If anything is missing, status becomes `ACTION_REQUIRED`.
5. Otherwise, workflow calls simulated verification tools.
6. Deterministic policy evaluates tool results.
7. Pass outcomes move to the next permitted state; exceptions enter `REVIEW_REQUIRED`.
8. State changes and tool outcomes are audited.
9. Customer receives status and next action.

## Use case: verification exception
1. A mock service returns `REVIEW` or `UNAVAILABLE`.
2. The result is not treated as a pass.
3. Workflow applies a deterministic exception policy.
4. Application enters `REVIEW_REQUIRED` or `CHECK_PENDING`.
5. An authorised reviewer records an outcome with a reason.
6. Reviewer action and resulting transition are audited.

## Initial application state model

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> ACTION_REQUIRED: required data missing
    DRAFT --> CHECKS_PENDING: data complete
    ACTION_REQUIRED --> DRAFT: customer updates data
    CHECKS_PENDING --> REVIEW_REQUIRED: exception / review flag
    CHECKS_PENDING --> ELIGIBLE_FOR_APPROVAL: checks pass
    CHECKS_PENDING --> CHECKS_PENDING: retryable service failure
    REVIEW_REQUIRED --> ELIGIBLE_FOR_APPROVAL: reviewer clears exception
    REVIEW_REQUIRED --> DECLINED: authorised policy/reviewer outcome
    ELIGIBLE_FOR_APPROVAL --> APPROVED: authorised approval action
    ELIGIBLE_FOR_APPROVAL --> REVIEW_REQUIRED: new exception
    APPROVED --> [*]
    DECLINED --> [*]
```

The state machine is illustrative. Implement explicit transition rules and permission checks; never allow the LLM to set arbitrary states.

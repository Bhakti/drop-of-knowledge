# ADR-002: Keep Consequential Banking Decisions Deterministic

- **Status:** Accepted
- **Date:** 2026-10-22

## Context
LLMs can be non-deterministic, may hallucinate, and can be influenced by untrusted content. Banking onboarding requires controlled, explainable and auditable outcomes.

## Decision
Use deterministic application code and structured service results for required-item checks, eligibility, policy enforcement, state transitions and approval authority. The agent may explain results and request permitted actions but cannot override policy or directly write state.

## Consequences
### Positive
- Easier to test and audit
- Clear separation of intelligence and authority
- Safer failure behaviour
- Reduced risk of prompt injection changing policy

### Negative
- Less flexible than unconstrained autonomous planning
- New policy rules require controlled code/configuration changes
- Human review remains necessary for defined exceptions

## Revisit when
A new capability has a validated risk assessment, measurable benefit, explicit authority model and effective controls. Do not remove deterministic controls solely to make the demo appear more autonomous.

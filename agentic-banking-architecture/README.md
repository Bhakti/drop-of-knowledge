# Agentic Banking Onboarding

A zero-cost-first, synthetic-data portfolio demonstrating enterprise architecture for AI-assisted retail banking onboarding.

## Portfolio objective
Demonstrate how Agentic AI can assist a customer through onboarding while trusted services retain control over identity/KYC checks, fraud outcomes, eligibility, application state transitions, and human approval.

## Architecture principle
**Agents assist and coordinate; deterministic banking services and authorised people control consequential decisions.**

## Scope
- Digital onboarding for a fictional current/savings account
- Application lifecycle and missing-information assistance
- Mock identity/KYC and fraud checks
- Deterministic eligibility/policy rules
- Human review for exceptions
- Audit events for state changes and tool calls
- Synthetic data only; local-first development; no paid APIs

## Documentation map
- [Business context and scope](docs/01-business-context.md)
- [Requirements and use cases](docs/02-requirements-and-use-cases.md)
- [Solution architecture](docs/03-solution-architecture.md)
- [Agent design](docs/04-agent-design.md)
- [Security and governance](docs/05-security-and-governance.md)
- [API contracts](docs/06-api-contracts.md)
- [Threat model](docs/07-threat-model.md)
- [Architecture Decision Records](docs/08-architecture-decisions/)

## Diagrams
Mermaid diagrams are included in Markdown. GitHub renders Mermaid in supported Markdown views.

## Local implementation direction
Start with Python, FastAPI, Pydantic, SQLite, and Pytest. Keep the model adapter optional and default it to mock mode. Add an agent framework only when it offers a concrete benefit.

## Non-goals
This is not a production banking system. Mock checks are not real KYC, identity verification, fraud assessment, or regulatory compliance. Do not use real customer data, secrets, or live banking integrations.

## First demo scenarios
1. Happy path: required fields and simulated checks pass.
2. Missing information: application pauses and asks the customer to complete fields.
3. Verification exception: case enters human review.
4. Fraud flag: no automatic approval; route according to deterministic policy.
5. Tool timeout: retry safely and preserve application state.
6. Prompt injection attempt: tool permissions and policy checks remain enforced.

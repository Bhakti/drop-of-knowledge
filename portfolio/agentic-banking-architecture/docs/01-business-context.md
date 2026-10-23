# 1. Business Context and Scope

## Problem statement
Digital onboarding can span multiple screens, document requirements, identity checks, fraud screening, eligibility rules, and exception queues. Customers may not know what is missing or what happens next, while operations teams need consistent evidence and controlled decisions.

This reference solution explores using an AI assistant to make the journey clearer and help coordinate tasks without delegating banking authority to an LLM.

## Goals
- Explain onboarding requirements in plain language.
- Detect missing or inconsistent application information.
- Coordinate explicitly permitted tools.
- Keep application state visible and auditable.
- Route exceptions to an authorised human reviewer.
- Demonstrate security, resilience, and architecture trade-offs.

## Stakeholders
- Applicant/customer
- Onboarding operations reviewer
- Product owner
- Solution architect
- Security, privacy, fraud and compliance stakeholders
- Engineering and test teams

## In scope
- Synthetic retail current/savings account application
- Required-field and document checklist
- Simulated identity/KYC and fraud outcomes
- Deterministic eligibility rules
- Application lifecycle and exception handling
- Audit trail and local demonstration

## Out of scope
- Real customer onboarding
- Real identity, sanctions, credit bureau, or fraud-provider integrations
- Production account creation or funds movement
- Autonomous final approval or rejection by an LLM
- Legal claims of regulatory compliance
- Paid model APIs or billable cloud infrastructure

## Success measures for the demo
- Every application has a traceable state and application ID.
- Missing information is identified clearly.
- A failed or unavailable check cannot silently become a pass.
- Unauthorised state transitions are rejected.
- Consequential actions create audit events.
- The test suite covers happy path, exception path, retries, and policy violations.

## Assumptions
- The demo uses fictional people and generated identifiers.
- Mock services return controlled, configurable outcomes.
- The orchestration workflow owns lifecycle transitions.
- A reviewer identity and permissions are simulated initially and must be replaced with real identity controls in production.

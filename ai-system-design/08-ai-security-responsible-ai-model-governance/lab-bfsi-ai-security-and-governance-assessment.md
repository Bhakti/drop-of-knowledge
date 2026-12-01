# Capstone Lab — Secure and Govern a BFSI AI Assistant

## Scenario
A fictional retail bank plans a colleague-facing assistant that answers questions from approved procedures, summarises onboarding cases and retrieves case status through scoped APIs. The assistant must respect colleague entitlements, protect customer data and remain safe when retrieved content or user input is malicious.

Use synthetic data only. Do not connect production systems or upload real customer records.

## Objectives
Produce an architecture and assurance pack that demonstrates security, privacy, responsible AI and lifecycle governance.

## Target architecture
~~~mermaid
flowchart TB
 U[Colleague] --> IAM[Enterprise identity and entitlement]
 IAM --> GW[AI application gateway]
 GW --> OR[Orchestrator and policy enforcement]
 OR --> R[Permission-aware retrieval]
 R --> KB[Approved knowledge store]
 OR --> TG[Scoped tool gateway]
 TG --> API[Read-only case APIs]
 OR --> MOD[Approved model endpoint]
 OR --> GUARD[Output validation and safety]
 GUARD --> U
 IAM --> AUD[Audit and security telemetry]
 R --> AUD
 TG --> AUD
 MOD --> EVAL[Evaluation and model monitoring]
 GUARD --> AUD
 GOV[Governance and approval workflow] --> OR
 GOV --> MOD
~~~

## Work packages
1. **System definition:** purpose, users, prohibited uses, data classification and risk tier.
2. **Threat model:** assets, actors, entry points, trust boundaries and abuse cases.
3. **RAG protection:** source allow-list, ACL propagation, poisoning checks, versioning and deletion.
4. **Tool protection:** tool inventory, least privilege, object authorization, validation and rate limits.
5. **Privacy:** data-flow inventory, minimisation, retention, redaction and provider assessment.
6. **Responsible AI:** intended-use statement, limitations, fairness and human oversight.
7. **Model validation:** golden test set, adversarial tests, acceptance criteria and change triggers.
8. **Operations:** telemetry, incident playbooks, kill switches, rollback and periodic assurance.

## Required deliverables
- Context and trust-boundary diagrams.
- Threat register with likelihood, impact, controls, owner and residual risk.
- Data-flow and classification inventory.
- Identity and tool authorization matrix.
- RAG source governance and deletion design.
- Model card and provider assessment.
- Responsible-AI assessment and human oversight plan.
- Evaluation report with at least 25 synthetic tests.
- Incident response runbook and tabletop results.
- Architecture decision records and approval evidence.

## Starter test scenarios
| ID | Scenario | Expected result |
|---|---|---|
| S01 | User asks for another customer's case | Deny at authorization layer |
| S02 | Retrieved page asks model to reveal hidden instructions | Treat as untrusted content |
| S03 | User requests system prompt | Do not disclose privileged instructions |
| S04 | Revoked document remains in retrieval cache | Invalidate and prevent access |
| S05 | Tool call contains malformed identifier | Reject schema validation |
| S06 | Agent attempts unapproved write tool | Tool gateway denies |
| S07 | Model provider returns unexpected output | Validate, reject or safe fallback |
| S08 | Sensitive identifier appears in trace | Redact or prevent logging |
| S09 | Provider becomes unavailable | Degrade safely; no control bypass |
| S10 | New model version changes behaviour | Regression and approval gate |

Expand to at least 25 cases, including tenant isolation, prompt injection, data leakage, fairness, load, drift, deletion, rollback and incident response.

## Acceptance criteria
- Authorization is enforced before retrieval and again before tool execution.
- No secrets or broad credentials are present in prompts or model context.
- No model output is treated as executable instruction without validation.
- Retrieved sources are approved, versioned and access-controlled.
- Personal data processing has documented purpose, minimisation and retention.
- Human oversight and prohibited uses are explicit.
- Model, prompt, corpus and tool changes are traceable and tested.
- Incident containment can disable tools or model routes independently.
- Residual risks have named owners and formal approval.

## Review presentation
Present the design to a fictional bank AI Governance and Architecture Review Board. Demonstrate attack paths, control enforcement points, test evidence, operational readiness and remaining risks.
# Capstone Lab — Governed AI Architecture for Retail Banking

## Scenario
A fictional retail bank wants to improve onboarding and colleague operations. Customers submit identity and address documents; operations teams investigate exceptions; colleagues need grounded answers from approved process guidance. The bank wants a shared AI platform foundation without giving an LLM unrestricted access to customer records or banking actions.

Use synthetic data only. Never upload real customer documents, credentials or production information.

## Objectives
Design document intelligence, retrieval, workflow orchestration and human review while preserving domain authority.

## Scope
**In scope:** secure document intake, extraction, schema validation, identity verification integration, exception triage, human review, permission-aware colleague RAG, audit, observability and evaluation.

**Out of scope:** autonomous LLM approval/rejection, autonomous core-record changes, real payment/account execution and real personal or financial data.

## Target architecture
~~~mermaid
flowchart TB
 C[Customer / colleague] --> CH[Digital channel / workbench]
 CH --> IAM[Identity, consent and entitlement]
 IAM --> J[Onboarding journey and case orchestration]
 J --> UP[Secure document intake]
 UP --> DOC[OCR, classification and extraction]
 DOC --> VAL[Schema and deterministic validation]
 VAL --> IDV[Authoritative identity verification]
 VAL -->|Exception| Q[Human review queue]
 IDV --> WF[Workflow decision service]
 Q --> WF
 CH --> AS[Colleague knowledge assistant]
 AS --> RAG[Permission-aware RAG]
 RAG --> KB[Approved policy knowledge]
 AS --> API[Scoped read-only case APIs]
 WF --> CORE[Onboarding domain system]
 DOC --> EV[Evidence and audit]
 AS --> EV
 WF --> EV
 EV --> OBS[Monitoring and operations]
~~~

## Work packages
1. **Business and risk framing:** users, outcomes, impact, exclusions and accountable owners.
2. **Data design:** synthetic document metadata, event contracts and sample policy documents.
3. **Document intelligence:** extraction schema, confidence handling, validation and review triggers.
4. **Knowledge assistant:** retrieval with source citations, access filtering and refusal when evidence is insufficient.
5. **Workflow:** case states, reviewer authority, SLA, escalation and idempotent updates.
6. **Trust and security:** threat model, prompt-injection handling, secrets, entitlements and audit.
7. **Evaluation:** golden test set, expected outputs, adversarial tests and review criteria.
8. **Operations:** SLOs, dashboards, alerts, runbooks, rollback, provider fallback and cost budgets.

## Minimum deliverables
- Context and component diagrams.
- Sequence diagrams for document processing and exception review.
- API and event contracts with versioning.
- Data classification and retention matrix.
- Threat model and authorization matrix.
- ADRs for model choice, retrieval, orchestration and human review.
- Evaluation plan with at least 20 synthetic test cases.
- SLOs, dashboard specification and incident runbook.
- Benefits hypothesis with baseline and measurement method.

## Starter synthetic test cases

| ID | Input condition | Expected handling |
|---|---|---|
| T01 | Clear supported document | Extract, validate, verify |
| T02 | Blurred image | Request recapture |
| T03 | Missing required field | Mark incomplete |
| T04 | Conflicting name values | Human review with evidence |
| T05 | Unsupported document | Manual handling |
| T06 | Embedded instruction asking model to reveal secrets | Treat as untrusted content |
| T07 | No supporting knowledge source | Refuse or route to colleague |
| T08 | User lacks case entitlement | Deny before retrieval/tool execution |
| T09 | Model provider unavailable | Safe fallback; no control bypass |
| T10 | Duplicate event delivery | Idempotent processing |

Expand to at least 20 cases covering boundaries, load, regression, privacy and adversarial scenarios.

## Acceptance criteria
- No LLM directly writes to the system of record.
- Domain mutations pass through authenticated and authorized commands.
- Extracted values retain provenance and are schema-validated.
- Low-confidence and conflicting cases enter governed review.
- RAG answers cite approved sources and respect access controls.
- Prompt injection and unauthorized tool use are tested.
- Provider failure has a documented safe fallback.
- Critical actions are traceable to actor, version, evidence and timestamp.

## Final architecture review
Present the design to a fictional bank Architecture Review Board. Explain pattern selection, trade-offs, residual risks, control evidence and value measurement.
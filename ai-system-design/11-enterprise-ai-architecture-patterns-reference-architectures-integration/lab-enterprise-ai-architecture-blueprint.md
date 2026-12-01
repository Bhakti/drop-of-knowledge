# Capstone — Enterprise AI Architecture Blueprint for Retail Banking

## Scenario
A retail bank wants to introduce an AI-assisted onboarding operations capability. It helps colleagues review submitted documents, identify missing information, retrieve relevant policy guidance, summarise case history and recommend the next workflow step.

The capability must work with existing channels, onboarding workflow, document services, customer domain APIs, case management and systems of record. Use synthetic data only.

## Non-negotiable constraints
- AI recommendations do not independently approve eligibility or open an account.
- Systems of record remain authoritative.
- All customer-impacting writes go through approved domain APIs.
- Human review is required for low-confidence, conflicting or policy-sensitive cases.
- Retrieval is access-controlled and source-grounded.
- All actions are attributable, auditable, observable and reversible where the business operation permits.
- Provider or model unavailability must not silently corrupt or block the wider onboarding journey.

## Target architecture
```mermaid
flowchart TB
  C[Colleague desktop / onboarding channel] --> API[Experience API]
  API --> IAM[Identity, consent and policy]
  IAM --> WF[Durable onboarding workflow]
  WF --> DOC[Document intelligence service]
  WF --> RAG[Policy retrieval service]
  DOC --> MG[Model gateway]
  RAG --> MG
  WF --> TB[Policy-enforced tool broker]
  TB --> DOM[Customer and onboarding domain APIs]
  DOM --> SOR[Systems of record]
  WF --> CASE[Case management / human review]
  EVT[Event platform] <--> WF
  OBS[Audit, traces, evaluation, metrics and FinOps] --- WF
  OBS --- MG
  OBS --- TB
```

## Deliverables
1. **Business and scope brief:** users, journey, pain points, baseline, target outcomes and exclusions.
2. **Context diagram:** channels, actors, external parties, systems and trust boundaries.
3. **Container diagram:** all logical components, responsibilities, interfaces and data stores.
4. **Sequence diagrams:** happy path, low-confidence path, provider outage and rejected write.
5. **Pattern decision:** explain why workflow, RAG, model-assisted APIs, agents or multi-agent collaboration are or are not appropriate.
6. **Integration contracts:** one API contract and two event schemas with versioning and correlation identifiers.
7. **Data inventory:** source owner, classification, purpose, freshness, access and retention.
8. **Authorization matrix:** user, service, reviewer and approver permissions.
9. **Threat model:** prompt injection, data leakage, cross-customer retrieval, tool misuse, replay and provider compromise.
10. **Evaluation plan:** golden set, extraction accuracy, groundedness, retrieval relevance, unsafe-action tests and human acceptance.
11. **NFRs:** latency, throughput, availability, recovery, capacity and cost per completed case.
12. **Operating model:** service ownership, support tiers, runbooks, incident escalation and change control.
13. **Migration roadmap:** pilot, shadow evaluation, controlled rollout, reconciliation and rollback.
14. **Three ADRs:** orchestration, model topology and controlled write path.

## Suggested acceptance criteria
- No cross-customer retrieval in the defined adversarial test suite.
- Every retrieved answer includes traceable source references or clearly states that evidence is unavailable.
- Invalid or unauthorized actions are rejected by server-side controls.
- Duplicate event delivery does not create duplicate business updates.
- Low-confidence and conflicting cases route to human review.
- Model/provider failure produces a defined fallback and operational signal.
- All model, prompt, workflow and knowledge-index versions can be reconstructed for a sampled case.
- Performance and cost targets are explicitly agreed and validated under representative load.

## Test scenarios
1. Valid document with all required fields.
2. Missing or unreadable document field.
3. Conflicting values across two documents.
4. Outdated policy retrieved alongside current policy.
5. User attempts to retrieve another customer's case.
6. Retrieved document contains malicious instructions.
7. Agent proposes a tool outside its allowlist.
8. Domain API rejects a write due to stale state.
9. Event is delivered twice.
10. Model provider times out.
11. Human reviewer corrects extracted data.
12. New prompt version regresses extraction quality.

## Final review questions
- Is every component necessary and does it have a clear owner?
- Can the organisation explain why AI is used instead of deterministic automation?
- Are data, identity and policy boundaries enforceable?
- Can the workflow continue safely during partial failure?
- Can a reviewer reconstruct what happened and why?
- Is the proposed design supportable by the organisation's platform and operating model?

## Submission standard
Treat this as a solution architecture review pack, not a demo. State assumptions, identify unresolved decisions, distinguish illustrative targets from approved requirements, and show evidence for every critical control.

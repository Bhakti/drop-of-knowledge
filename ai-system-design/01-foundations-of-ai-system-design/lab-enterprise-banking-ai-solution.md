# Hands-on Lab — Design an Enterprise Banking AI Solution

## Scenario
A retail bank wants to help contact-centre colleagues answer questions about internal product and servicing policies. The assistant should find approved policy material, provide a concise answer with source references and indicate when the evidence is insufficient.

Use synthetic documents and fictional customer information only. This lab is an architecture exercise; it does not authorise access to production systems or customer data.

## Scope and guardrails
**In scope**
- Employee-facing policy search and explanation.
- Retrieval from an approved, versioned policy corpus.
- Source references and feedback capture.
- Escalation when evidence is missing, conflicting or ambiguous.

**Out of scope**
- Customer eligibility or credit decisions.
- Sanctions, fraud or financial-crime decisions.
- Account opening, payments or customer-record updates.
- Autonomous execution of consequential actions.

## Target logical architecture

```text
Colleague Portal
      |
Experience API
      |
SSO + role / entitlement check
      |
AI Assistant Service
   |          |             |
   |          |             +--> Safety / output validation
   |          +----------------> Retrieval API --> Approved policy index
   +---------------------------> Model Gateway --> Approved LLM
      |
Answer + source references + confidence/limitation message
      |
Audit / telemetry / feedback / human escalation
```

## Design tasks
1. **Problem definition:** identify users, top questions, expected benefit and prohibited outcomes.
2. **Data design:** define policy ownership, versioning, effective dates, classification and access rules.
3. **Model strategy:** compare a hosted and a self-hosted option using quality, latency, cost, data handling and support criteria.
4. **Retrieval approach:** describe how documents will be ingested, chunked, indexed and filtered by user entitlement. Detailed RAG implementation belongs in Module 03.
5. **Response contract:** define a schema containing answer, citations, limitations and escalation recommendation.
6. **Controls:** specify authentication, authorisation, prompt-injection handling, output validation and human escalation.
7. **NFRs:** propose measurable quality, p95 latency, availability, cost and operational targets.
8. **Operations:** define dashboards, alerts, evaluation cadence, incident handling and rollback.

## Example response contract

```json
{
  "answer": "string",
  "sources": [
    {
      "document_id": "POLICY-001",
      "version": "2026-01",
      "section": "4.2"
    }
  ],
  "limitations": [],
  "escalation_required": false
}
```

Treat this as an illustrative contract. Validate the actual output against a schema and verify citations against retrieved source records; never trust model-generated source identifiers without verification.

## Test scenarios
- A clear question answered by one current policy.
- A question whose answer spans two policy sections.
- A policy that has expired or been superseded.
- A colleague asks for a document outside their entitlement.
- A retrieved document contains malicious instructions.
- No relevant evidence is found.
- Two approved sources conflict.
- The model provider times out or returns malformed output.

For each scenario, record expected behaviour, actual result, evidence, severity and remediation.

## Deliverables
- Context and container diagrams.
- Data-flow and trust-boundary diagram.
- Architecture decision record for model/provider choice.
- API and response schema.
- NFR and risk/control matrix.
- Test cases and evaluation report.
- Operational support and rollback plan.

## Definition of done
The design demonstrates least-privilege retrieval, traceable evidence, validated output, safe failure behaviour, measurable NFRs and human escalation. The model cannot grant access or execute prohibited banking actions.

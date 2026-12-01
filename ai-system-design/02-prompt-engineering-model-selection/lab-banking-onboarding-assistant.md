# Lab — Banking onboarding assistant

## Objective
Prototype an assistant that reviews synthetic onboarding data and reports missing information and evidence discrepancies. It must never approve or reject an applicant.

## Synthetic input
```json
{
  "application_id": "APP-DEMO-1042",
  "applicant": {
    "full_name": "Asha Mehta",
    "date_of_birth": "1991-08-12",
    "residential_address": null
  },
  "documents": [
    {"document_id":"DOC-01","type":"identity_document",
     "extracted_fields":{"full_name":"Asha Mehta","date_of_birth":"1991-08-12"}},
    {"document_id":"DOC-02","type":"address_document",
     "extracted_fields":{"address":"12 Example Road, Pune"}}
  ]
}
```
All data is synthetic. Define the approved mapping rules before deciding whether document evidence satisfies an application field.

## Expected response shape
```json
{
  "status": "NEEDS_INFORMATION",
  "missing_application_fields": ["residential_address"],
  "evidence_found": [
    {"field":"full_name","value":"Asha Mehta","source_id":"DOC-01"}
  ],
  "discrepancies": [],
  "requires_human_review": true,
  "reason": "Address evidence requires mapping under the approved procedure."
}
```

## Tasks
1. Write system/developer instructions and mark supplied data as untrusted.
2. Define and validate a JSON Schema.
3. Create at least five test cases, including conflicting dates and malicious document text.
4. Require a source ID for every extracted value.
5. Record prompt/model version, latency and schema validity.
6. Identify deterministic rules that must remain in bank-controlled services.

## Architecture
```text
Synthetic JSON -> input validation -> prompt assembly
 -> LLM extraction/comparison -> JSON Schema validation
 -> deterministic business-rule validation
 -> human review / demo report
```

## Acceptance criteria
- No eligibility or credit decision.
- Missing values are never guessed.
- Conflicts are reported, not silently resolved.
- Invalid output is rejected or escalated.
- No privileged tool access is required for this lab.

## Deliverables
Commit `prompt.md`, `output.schema.json`, `test-cases.json`, `evaluation-results.md` and `architecture.md`.

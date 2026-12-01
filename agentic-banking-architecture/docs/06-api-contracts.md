# 6. API Contracts (Initial Draft)

These are proposed contracts, not yet implemented endpoints.

## Create application
`POST /api/v1/applications`

Example request using fictional data:
```json
{
  "customer_reference": "SYN-CUST-1001",
  "product_type": "SAVINGS",
  "channel": "WEB",
  "applicant": {
    "given_name": "Asha",
    "family_name": "Demo",
    "date_of_birth": "1992-05-14",
    "email": "asha.demo@example.invalid"
  }
}
```

Example response:
```json
{
  "application_id": "SYN-APP-0001",
  "status": "ACTION_REQUIRED",
  "missing_items": ["address", "identity_document"],
  "next_action": "Provide the missing information"
}
```

## Get application status
`GET /api/v1/applications/{application_id}`

Returns current status, outstanding items, timestamps and next permitted action. Do not return internal prompts or unnecessary verification details.

## Submit missing information
`POST /api/v1/applications/{application_id}/information`

The request must be validated against the fields currently required for the application. A client must not be able to submit arbitrary lifecycle state or verification result values.

## Request a status explanation
`POST /api/v1/applications/{application_id}/explanation`

Returns a plain-language explanation based on server-provided state and evidence. Explanation generation must not mutate application state.

## Review queue
`GET /api/v1/reviews` and `POST /api/v1/reviews/{review_id}/decision`

These endpoints require reviewer authorisation. A decision request must include a permitted outcome and reason code. The server validates the current state and records the reviewer action in the audit trail.

## API rules
- Use consistent error envelopes and HTTP status codes.
- Validate request schemas and field lengths.
- Avoid exposing stack traces or internal prompts.
- Use idempotency keys for retryable write operations.
- Enforce application access checks on every endpoint.
- Treat verification status as server-owned data.

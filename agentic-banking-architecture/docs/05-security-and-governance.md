# 5. Security and Governance

## Security principles
- Deny by default and grant least privilege.
- Separate customer, agent, workflow, tool and reviewer identities.
- Validate inputs at every boundary.
- Enforce state transitions server-side.
- Minimise sensitive data in prompts and logs.
- Use synthetic data only in the public repository.
- Treat retrieved text and documents as untrusted input.
- Make actions traceable and reviewable.
- Fail closed for consequential checks when verification is unavailable or ambiguous.

## Decision authority
| Activity | Agent may assist? | Authoritative control |
|---|---|---|
| Explain required documents | Yes | Deterministic checklist |
| Summarise check result | Yes, from structured result | Verification service result |
| Determine eligibility | Explain only | Deterministic policy service |
| Clear a review exception | No | Authorised reviewer/policy |
| Approve account | No autonomous approval | Explicit authorised workflow |
| Change lifecycle state | Request only | State-transition service |

## Audit event fields
Recommended fields:
- `event_id`
- `timestamp_utc`
- `application_id`
- `correlation_id`
- `actor_type` and `actor_id` (synthetic identifiers in demo)
- `action`
- `outcome`
- `reason_code`
- `tool_name` where relevant
- `policy_version` where relevant
- `idempotency_key` where relevant

Avoid logging full identity documents, credentials, access tokens, or unnecessary personal data. Audit storage should be append-oriented at the application level; production tamper resistance requires stronger controls.

## Human review
A review case should include:
- Application ID
- Structured reason code
- Minimal evidence references
- Current state and permitted reviewer actions
- Reviewer identity
- Reviewer rationale
- Timestamp and resulting state

## Production considerations not implemented by this demo
- Strong customer authentication and identity proofing
- Real role-based/attribute-based access controls
- Secrets management and key rotation
- Encryption and data-retention controls
- Independent security assessment and penetration testing
- Model risk management and validation
- Regulatory and jurisdiction-specific compliance review
- Operational monitoring, incident response, backup and disaster recovery

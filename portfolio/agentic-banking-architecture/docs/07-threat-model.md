# 7. Threat Model

| Threat | Example | Mitigation / test |
|---|---|---|
| Prompt injection | Customer asks the agent to ignore KYC | Treat text as data; allowlist tools; test malicious inputs |
| Tool misuse | Agent attempts an unapproved state change | Tool gateway and state-transition policy reject it |
| Forged verification | Client submits `kyc=PASS` | Ignore client-supplied check outcomes; server-owned structured results |
| Sensitive data leakage | Full identity details appear in logs | Data minimisation, redaction, synthetic fixtures |
| Duplicate action | Retry creates two review cases | Idempotency key and uniqueness constraints |
| Service outage | Mock/real verification times out | Explicit pending/unavailable state; bounded retry |
| Confused deputy | Agent acts on another application | Authorise application access for every tool invocation |
| Audit gap | State changes without event | Transactional state/audit pattern and tests |
| Reviewer abuse | Unauthorised person clears an exception | Reviewer authorisation, permitted outcomes, rationale and audit |
| Model hallucination | Assistant claims KYC passed without evidence | Ground response in structured state; validate output |
| Dependency compromise | Vulnerable package introduced | Pin dependencies, review updates, run available scanners |
| Denial of service | Repeated expensive requests | Rate limiting, request bounds and timeouts |

## Risk acceptance
This table is an initial design exercise, not a completed security assessment. Revisit likelihood, impact, owner, mitigation status and residual risk as implementation progresses.

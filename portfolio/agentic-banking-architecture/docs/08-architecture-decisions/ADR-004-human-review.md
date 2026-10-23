# ADR-004: Route Defined Exceptions to Human Review

- **Status:** Accepted
- **Date:** 2026-10-22

## Context
Verification ambiguity, risk flags, conflicting evidence and policy exceptions require accountable handling. A model should not independently clear these cases.

## Decision
Route configured exception outcomes to a review queue. Require reviewer authorisation, a permitted outcome, a reason code and an audit event before changing the application state.

## Consequences
### Positive
- Clear accountability
- Traceable exception handling
- Reduced risk of unsafe autonomous decisions

### Negative
- Adds operational steps
- Requires a review interface or API
- Can increase completion time for exception cases

## Revisit when
A particular exception category has an independently validated policy for automated handling, with documented controls and approval.

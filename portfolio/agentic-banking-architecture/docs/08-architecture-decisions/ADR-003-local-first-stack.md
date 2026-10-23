# ADR-003: Use a Local-First, Zero-Cost Baseline

- **Status:** Accepted
- **Date:** 2026-10-22

## Context
The project must run on a Windows laptop without paid APIs or billable cloud resources. The author's Python level is beginner.

## Decision
Use Python, FastAPI, Pydantic, SQLite and Pytest for the initial implementation. Default the assistant interface to a mock implementation. Do not require a hosted model, cloud account or API key.

## Consequences
### Positive
- Reproducible and cost-free baseline
- Simple local development
- Tests do not depend on network or model availability
- No secrets required

### Negative
- SQLite is not a production multi-user banking database
- Mock assistant does not demonstrate model quality
- Production deployment concerns remain documentation topics initially

## Revisit when
A concrete capability requires a model or managed infrastructure and a cost, privacy, security and operational review has been completed.

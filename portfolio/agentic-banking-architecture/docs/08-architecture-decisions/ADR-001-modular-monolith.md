# ADR-001: Start with a Modular Monolith

- **Status:** Accepted for portfolio baseline
- **Date:** 2026-10-22

## Context
The portfolio must be easy to run on a Windows laptop, beginner-friendly, testable and free of cloud dependencies. Premature microservices would add deployment and operational overhead before the domain boundaries are understood.

## Decision
Implement a modular Python application with distinct packages for API, orchestration, agents, domain rules, tools, policy, persistence and audit. Keep interfaces explicit so modules can be separated later.

## Consequences
### Positive
- Simple local setup and debugging
- Low resource use
- Easy automated testing
- Architecture boundaries remain visible

### Negative
- Does not demonstrate distributed deployment in the first iteration
- Process-level failures affect the whole application
- Module boundaries require discipline

## Revisit when
Independent scaling, separate team ownership, stronger isolation, or different availability requirements justify service extraction.

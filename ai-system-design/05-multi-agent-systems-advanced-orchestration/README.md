---
layout: default
title: "Module 05 — Multi-Agent Systems & Advanced Orchestration"
permalink: /ai-system-design/05-multi-agent-systems-advanced-orchestration/README.html
---

# Module 05 — Multi-Agent Systems & Advanced Orchestration

**Level:** Intermediate to Advanced  
**Estimated effort:** 16–22 hours  
**Prerequisites:** Modules 01–04, basic Python and REST API concepts

## Why this module matters

Module 04 introduced agent fundamentals and the decision to use one agent or several. This module goes deeper into engineering coordinated agent systems: choosing collaboration patterns, implementing stateful workflows, integrating tools and external agents, and operating the result safely.

The goal is not to maximize the number of agents. It is to select the simplest architecture that meets the business need, then make its behaviour observable, bounded, testable and recoverable.

## Learning outcomes

By the end, you should be able to:
- Decide when multi-agent decomposition is justified—and when it is not.
- Select supervisor, handoff, pipeline, parallel and hierarchical patterns.
- Model an agent workflow as an explicit state graph.
- Explain the roles of agent frameworks, tool protocols and agent-to-agent protocols.
- Design durable execution with timeouts, retries, idempotency and checkpoints.
- Apply identity, least privilege, data boundaries and approval gates.
- Evaluate quality, safety, latency and cost across the whole workflow.

## Lessons

| Lesson | Topic |
|---|---|
| [05.1](05.1-when-to-use-multi-agent.md) | When to use multi-agent systems |
| [05.2](05.2-coordination-patterns.md) | Coordination and collaboration patterns |
| [05.3](05.3-stateful-orchestration-with-graphs.md) | Stateful orchestration with graphs |
| [05.4](05.4-agent-frameworks-and-selection.md) | Agent frameworks and selection criteria |
| [05.5](05.5-model-context-protocol.md) | Model Context Protocol (MCP) |
| [05.6](05.6-agent-to-agent-communication.md) | Agent-to-agent communication and A2A |
| [05.7](05.7-reliability-and-durable-execution.md) | Reliability and durable execution |
| [05.8](05.8-enterprise-security-and-governance.md) | Enterprise security and governance |
| [05.9](05.9-testing-evaluation-and-operations.md) | Testing, evaluation and operations |
| [05.10](05.10-cost-latency-and-capacity.md) | Cost, latency and capacity engineering |

## Hands-on lab

[Multi-Agent Banking Onboarding Control Tower](lab-multi-agent-banking-control-tower.md) — design and implement a bounded workflow in which specialist agents prepare evidence, check document completeness, retrieve policy guidance and produce a review pack. Deterministic services own eligibility and account decisions; a human approves consequential actions.

## Suggested study sequence

1. Read lessons 05.1–05.4 and sketch two alternative architectures.
2. Read 05.5–05.6 and define the boundary between tools and independent agents.
3. Read 05.7–05.10 and add failure, security, evaluation and cost controls.
4. Complete the lab using synthetic customer data.
5. Record trade-offs in an ADR and publish a reproducible test report.

## Architecture principle

Use deterministic workflows for known business processes. Introduce an agent only where bounded interpretation, planning or adaptation adds measurable value. Keep permissions, business rules, approvals and final system-of-record writes outside the model's unrestricted control.

> All examples are educational. Use synthetic data and approved services only; do not connect experiments to production banking systems.

---
layout: default
title: "Module 04 — Agentic AI Architecture"
permalink: /ai-system-design/04-agentic-ai-architecture/README.html
---

# Module 04 — Agentic AI Architecture

**Level:** Intermediate to Advanced · **Estimated effort:** 14–18 hours

Agentic AI systems use models to interpret goals, select actions, call tools and adapt based on observations. This module focuses on the architecture required to make that behaviour bounded, observable, secure and useful in enterprise environments.

## Learning outcomes
- Distinguish an agent from a prompt chain, workflow and conventional service.
- Design an agent runtime with explicit state, tools, policies and execution limits.
- Choose between single-agent, workflow and multi-agent designs.
- Implement tool contracts, validation, authorization and idempotency.
- Understand planning, task decomposition, memory and context management.
- Design human approval gates and safe handling of consequential actions.
- Evaluate agent quality, reliability, latency, cost and operational risk.

## Lessons
1. [Agent fundamentals](04.1-agent-fundamentals.md)
2. [Reference architecture and runtime](04.2-agent-reference-architecture.md)
3. [Tools, function calling and API integration](04.3-tools-function-calling.md)
4. [Planning and task decomposition](04.4-planning-task-decomposition.md)
5. [Orchestration and workflow patterns](04.5-orchestration-patterns.md)
6. [Single-agent and multi-agent systems](04.6-single-vs-multi-agent.md)
7. [Memory, state and context management](04.7-memory-state-context.md)
8. [Human-in-the-loop and approval gates](04.8-human-in-the-loop.md)
9. [Security, guardrails and responsible autonomy](04.9-security-guardrails.md)
10. [Evaluation, observability and operations](04.10-evaluation-observability.md)
11. [Lab — Banking onboarding operations agent](lab-banking-onboarding-agent.md)

## Recommended study sequence
Read lessons 04.1–04.5 first, then study multi-agent design, memory and human oversight. Finish with security and evaluation before implementing the lab. Do not begin by giving an LLM unrestricted access to production APIs.

## Completion checklist
- [ ] Explain the agent control loop and distinguish it from a deterministic workflow.
- [ ] Draw the runtime, tool gateway, policy, state and observability boundaries.
- [ ] Define typed tool contracts and enforce authorization outside the model.
- [ ] Choose a bounded orchestration pattern and set step/time/token budgets.
- [ ] Explain when a multi-agent design is justified—and when it is not.
- [ ] Define memory retention, access control and deletion behaviour.
- [ ] Identify actions that require human approval.
- [ ] Test prompt injection, tool misuse, retries, duplicate actions and failure recovery.
- [ ] Measure task success, groundedness, policy compliance, latency and cost.

**Architecture principle:** An agent may propose and sequence actions; the application remains responsible for identity, authorization, policy enforcement, transaction integrity and audit.

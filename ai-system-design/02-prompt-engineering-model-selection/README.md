---
layout: default
title: "Module 02 — Prompt Engineering and Model Selection"
permalink: /ai-system-design/02-prompt-engineering-model-selection/README.html
---

# Module 02 — Prompt Engineering and Model Selection

**Level:** Intermediate · **Effort:** 8–10 hours

## Outcomes
- Design prompts with clear tasks, context, constraints and output contracts.
- Separate trusted instructions from untrusted customer/document content.
- Use few-shot examples, decomposition and structured outputs appropriately.
- Understand tool calling as a request for application-controlled execution.
- Select models against quality, latency, cost, security and operational criteria.
- Build model routing, bounded retries and evaluation into the application.

## Lessons
1. [Prompt anatomy and instruction hierarchy](02.1-prompt-anatomy.md)
2. [Prompt design patterns](02.2-prompt-design-patterns.md)
3. [Structured output and tool calling](02.3-structured-output-tool-calling.md)
4. [Model selection](02.4-model-selection.md)
5. [Routing, fallback and evaluation](02.5-routing-fallback-evaluation.md)
6. [Lab — Banking onboarding assistant](lab-banking-onboarding-assistant.md)

## Completion checklist
- [ ] Prompt has a precise task, evidence boundary, constraints and output schema.
- [ ] Untrusted input cannot grant itself permissions or override application policy.
- [ ] Tool arguments are validated and authorization is enforced by backend services.
- [ ] Model choice is supported by workload-specific test results.
- [ ] Prompt/model versions and regression tests are recorded.

**Architecture principle:** A prompt is not a security boundary or a business rules engine. Validate model output and keep consequential decisions in deterministic, auditable services.

---
layout: default
title: "Module 09 — AI Evaluation, Testing & Quality Engineering"
permalink: /ai-system-design/09-ai-evaluation-testing-quality-engineering/README.html
---

# Module 09 — AI Evaluation, Testing & Quality Engineering

## Purpose
Learn to prove that an AI system is useful, reliable, safe and fit for its intended context—not merely that it produces fluent answers. Evaluation is a continuous engineering capability across data, prompts, retrieval, models, tools, workflows and production operations.

## Learning outcomes
- Define measurable quality attributes and acceptance thresholds.
- Build representative evaluation datasets, golden sets and adversarial test suites.
- Evaluate LLM responses, RAG pipelines and agentic workflows.
- Combine deterministic assertions, calibrated model-based evaluation and expert review.
- Test safety, robustness, fairness, privacy, security and operational resilience.
- Establish release gates, regression suites, production monitoring and feedback loops.
- Present an evidence-based go/no-go recommendation for a BFSI AI capability.

## Lessons
1. [09.1 — Evaluation foundations and quality dimensions](09.1-evaluation-foundations-and-quality-dimensions.md)
2. [09.2 — Evaluation datasets, golden sets and test design](09.2-evaluation-datasets-golden-sets-and-test-design.md)
3. [09.3 — Evaluating LLM outputs](09.3-evaluating-llm-outputs.md)
4. [09.4 — RAG evaluation and retrieval diagnostics](09.4-rag-evaluation-and-retrieval-diagnostics.md)
5. [09.5 — Agent and workflow testing](09.5-agent-and-workflow-testing.md)
6. [09.6 — Safety, security and adversarial testing](09.6-safety-security-and-adversarial-testing.md)
7. [09.7 — Human evaluation and expert review](09.7-human-evaluation-and-expert-review.md)
8. [09.8 — Statistical confidence and experiment design](09.8-statistical-confidence-and-experiment-design.md)
9. [09.9 — Regression, release gates and CI/CD](09.9-regression-release-gates-and-cicd.md)
10. [09.10 — Production quality monitoring and continuous evaluation](09.10-production-quality-monitoring-and-continuous-evaluation.md)
11. [Capstone — BFSI AI quality engineering workbench](lab-bfsi-ai-quality-engineering-workbench.md)

## Study sequence
Read 09.1–09.4 for evaluation fundamentals; 09.5–09.8 for complex behaviour and statistical confidence; 09.9–09.10 to operationalise quality. Finish with the capstone.

## Architecture principle
**No single metric proves that an AI system is fit for purpose.** Use layered evidence: deterministic checks, task-specific metrics, calibrated model-based evaluation, human expertise, adversarial testing and production outcomes.

## Banking context
The capstone uses a synthetic retail-banking policy assistant. It may retrieve and explain policy, but must not approve products, change customer records or make credit decisions. Use synthetic data only; never place customer or bank-confidential information in a public repository.

## Portfolio artefacts
Evaluation strategy and quality attribute tree; versioned golden dataset and data card; metric definitions and scoring rubric; RAG and agent evaluation reports; adversarial test catalogue and risk register; CI release-gate configuration; monitoring dashboard specification and incident playbook; architecture decision records.

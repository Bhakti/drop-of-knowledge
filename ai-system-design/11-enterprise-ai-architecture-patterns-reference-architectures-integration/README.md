---
layout: default
title: "Module 11 — AI Architecture Patterns, Reference Architectures & Enterprise Integration"
permalink: /ai-system-design/11-enterprise-ai-architecture-patterns-reference-architectures-integration/README.html
---

# Module 11 — AI Architecture Patterns, Reference Architectures & Enterprise Integration

## Purpose
Move from designing individual AI capabilities to designing an enterprise AI ecosystem that fits the organisation's application, data, security, operating and governance landscape.

This module consolidates the foundations from Modules 01–10 into reusable architecture patterns. The focus is not on choosing a fashionable framework; it is on selecting the smallest reliable pattern that meets business outcomes and enterprise constraints.

## Learning outcomes
By the end of this module, you should be able to:
- Choose an AI architecture pattern based on workflow complexity, risk, latency, data sensitivity and change frequency.
- Design logical and deployment reference architectures for enterprise AI capabilities.
- Integrate AI services with APIs, events, workflow engines, systems of record and legacy platforms.
- Define trust boundaries, data contracts, identity propagation and controlled write paths.
- Select synchronous, asynchronous, event-driven and human-assisted interaction patterns.
- Plan coexistence, strangler modernisation and progressive migration.
- Communicate architecture decisions through context diagrams, sequence diagrams, ADRs and quality-attribute scenarios.

## Lessons
1. [11.1 — Enterprise AI architecture principles](11.1-enterprise-ai-architecture-principles.md)
2. [11.2 — Enterprise AI reference architecture](11.2-enterprise-ai-reference-architecture.md)
3. [11.3 — Architecture patterns and selection criteria](11.3-architecture-patterns-and-selection-criteria.md)
4. [11.4 — API, event and workflow integration](11.4-api-event-and-workflow-integration.md)
5. [11.5 — Data architecture, knowledge boundaries and contracts](11.5-data-architecture-knowledge-boundaries-and-contracts.md)
6. [11.6 — Legacy integration and modernisation](11.6-legacy-integration-and-modernisation.md)
7. [11.7 — Identity, trust boundaries and controlled actions](11.7-identity-trust-boundaries-and-controlled-actions.md)
8. [11.8 — Deployment topologies and platform integration](11.8-deployment-topologies-and-platform-integration.md)
9. [11.9 — Architecture decision records and quality attributes](11.9-architecture-decisions-and-quality-attributes.md)
10. [11.10 — Enterprise architecture assurance and evolution](11.10-enterprise-architecture-assurance-and-evolution.md)
11. [Capstone — Enterprise AI architecture blueprint for retail banking](lab-enterprise-ai-architecture-blueprint.md)

## Suggested study sequence
Read the lessons in order, then complete the capstone. For each design choice, state the requirement, alternatives, trade-off, failure mode and evidence that would validate the choice.

## Prerequisites
Modules 01–10, particularly RAG, agentic systems, BFSI patterns, security and governance, evaluation, production operations and performance engineering.

## Capstone outcome
Produce a review-ready enterprise architecture blueprint for a governed retail-banking AI capability. The design must use synthetic data, separate advice from execution, preserve system-of-record ownership, and include security, resilience, evaluation, observability and migration considerations.

## Architecture principle
AI is a capability within the enterprise architecture—not a replacement for enterprise identity, policy, workflow, data ownership, transaction processing or control functions.

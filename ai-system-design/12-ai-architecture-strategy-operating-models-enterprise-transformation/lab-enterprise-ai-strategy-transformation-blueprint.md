# Capstone — Enterprise AI Strategy and Transformation Blueprint

## Scenario
You are the Principal AI Architect for a fictional retail bank. The executive committee wants to move from isolated AI experiments to a coherent, governed enterprise capability over a multi-year horizon.

The bank has customer onboarding, servicing, operations, fraud and risk domains. Existing technology includes cloud platforms, legacy core systems, API management, event infrastructure, case management and enterprise data platforms. Skills and maturity vary across domains.

Use synthetic information and clearly label all assumptions.

## Your mission
Create an executive-ready strategy and transformation blueprint that connects business priorities to a feasible architecture, operating model, investment roadmap and measurable outcomes.

## Deliverables

### 1. AI ambition and principles
- State the business context and strategic priorities.
- Define a 2–3 year AI ambition.
- Establish 5–8 architecture and responsible-adoption principles.
- Identify where deterministic automation is preferred over AI.

### 2. Opportunity portfolio
- Identify at least ten use cases across the bank.
- Create an opportunity canvas for each.
- Score strategic value, feasibility, risk, readiness and reuse potential.
- Select a balanced first wave and explain what you defer or reject.

### 3. Enterprise capability map
- Map business, AI engineering, platform, data, risk, governance and enablement capabilities.
- Assess current maturity with evidence-based assumptions.
- Identify shared, domain-owned and control-function capabilities.

### 4. Target-state architecture
- Create an enterprise context and capability diagram.
- Show model gateway, retrieval, workflow, identity, policy, integration, data, evaluation and observability capabilities.
- Identify systems of record and trust boundaries.
- Explain how domain teams consume shared capabilities.

### 5. Operating model and decision rights
- Recommend centralised, federated or hybrid model.
- Define product, platform, architecture, data, risk and service ownership.
- Provide a RACI or decision-rights matrix.
- Define exception and escalation routes.

### 6. Governance and risk
- Create risk tiers and proportionate review paths.
- Define mandatory guardrails and evidence.
- Map privacy, security, model risk, third-party, operational and responsible-AI controls.
- Define independent challenge and assurance responsibilities.

### 7. Roadmap and investment
- Build three horizons: establish, scale and transform.
- Show dependencies, stage gates and accountable owners.
- Include platform, integration, people, assurance and run costs.
- Define stop, continue and scale criteria.

### 8. People and sourcing
- Define target skills and roles.
- Identify build, buy and partner decisions.
- Create a training and knowledge-transfer plan.
- Include vendor due diligence and exit considerations.

### 9. Change and adoption
- Identify impacted stakeholder groups.
- Design pilot, communications, training and feedback.
- Define human oversight and revised operating procedures.
- Explain how to measure actual workflow adoption.

### 10. Executive scorecard
Define no more than twelve core measures across value, customer outcomes, adoption, quality, risk, engineering, operations and economics. For each, provide baseline, target assumption, owner, source and review cadence.

## Suggested architecture view
```mermaid
flowchart TB
  EX[Executive strategy and business domains] --> PORT[AI portfolio and product ownership]
  PORT --> DOM[Domain AI products and workflows]
  subgraph Enterprise[Shared enterprise capabilities]
    GOV[Architecture, risk and policy guardrails]
    ID[Identity, consent and authorization]
    MOD[Model gateway and lifecycle]
    KNOW[Knowledge and data services]
    EVAL[Evaluation and assurance]
    OPS[Observability, resilience and FinOps]
  end
  DOM --> ID
  DOM --> MOD
  DOM --> KNOW
  DOM --> EVAL
  DOM --> OPS
  GOV --- DOM
  DOM --> INT[APIs, events and workflow integration]
  INT --> SOR[Enterprise systems of record]
  CHANGE[People, skills and change enablement] --- PORT
  SCORE[Benefits and transformation scorecard] --- PORT
```

## Acceptance criteria
- Every proposed use case has a business owner, user, baseline and measurable outcome.
- Portfolio prioritisation explains both value and risk; high-risk use cases receive proportionate scrutiny.
- Target architecture distinguishes shared capabilities from domain-owned products and systems of record.
- Operating model assigns decision rights and production accountability.
- Governance guardrails are enforceable and have named owners.
- Roadmap reflects dependencies, funding gates and organisational capacity.
- Benefits distinguish realised savings, released capacity, quality, growth and risk reduction.
- Adoption plan addresses workflow change, training and human accountability.
- Executive scorecard has clear definitions, data sources and actions when thresholds are missed.

## Final presentation
Prepare:
1. A one-page AI strategy summary.
2. A target-state architecture diagram.
3. A prioritised use-case portfolio.
4. An operating model and governance view.
5. A three-horizon roadmap and investment summary.
6. A transformation scorecard.
7. Three architecture or strategy ADRs documenting major trade-offs.

## Reflection
Conclude with the three hardest enterprise trade-offs in your strategy. Explain what evidence would cause you to change your recommendation.

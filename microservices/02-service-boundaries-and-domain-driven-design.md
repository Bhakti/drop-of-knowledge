# Service Boundaries and Domain-Driven Design

> **Drop My Knowledge | Architecture Series 02**
>
> Good service boundaries reduce the need for coordination. Poor boundaries distribute complexity across the network.

## 1. Why boundaries matter

Service decomposition is not primarily a code-packaging exercise. It determines where business rules live, which team owns a capability, where data authority resides, and how changes propagate.

Poor boundaries often produce a distributed monolith: independently deployed services that still require coordinated releases and share hidden assumptions.

Domain-Driven Design (DDD) provides useful concepts for discovering boundaries, especially in complex business domains.

## 2. Start with business capabilities

A business capability describes what an organization does, rather than how its software is implemented. Examples in a generic banking context include customer onboarding, identity verification, product eligibility, account servicing, and payments.

Capabilities are useful starting points, but they are not automatically one-to-one with microservices. A capability may be too broad, or several closely related capabilities may belong together.

Ask:

- Which business rules change together?
- Which data must remain consistent within one transaction?
- Which capability has a distinct owner?
- Which workflows require independent scaling or release?
- Where do regulatory or security boundaries exist?

## 3. DDD concepts

### Domain and subdomain

The **domain** is the business area being addressed. A **subdomain** is a distinct part of that business problem. DDD commonly distinguishes core, supporting, and generic subdomains to help prioritize investment and design effort.

### Bounded context

A **bounded context** defines the boundary within which a particular domain model and its language have a consistent meaning.

For example, “customer” may mean a prospective applicant in an onboarding context and an established party in a customer-servicing context. These models may be related without being identical.

A bounded context is a strong input to service design, but it does not mechanically dictate deployment boundaries.

### Ubiquitous language

Use shared business terms within a context. Clarify ambiguous words in APIs, events, documentation, and conversations between business and technology teams.

### Aggregates and invariants

An aggregate is a consistency boundary in the domain model. It helps define which business invariants must be protected together. It should not be treated as an automatic instruction to create a separate microservice or database table.

## 4. A practical boundary-discovery process

1. **Map the business journey.** Identify actors, business outcomes, decisions, and exception paths.
2. **Identify capabilities.** Group behavior by business purpose rather than technical layer.
3. **Map data and invariants.** Determine what must be consistent together and who is authoritative.
4. **Study change patterns.** Identify rules that frequently change together and those that change independently.
5. **Map dependencies.** Distinguish necessary collaboration from accidental coupling.
6. **Propose bounded contexts.** Document their responsibilities, language, and external contracts.
7. **Validate ownership.** Confirm that teams can build, deploy, and operate the proposed units.
8. **Test the design against scenarios.** Include normal flows, failures, policy changes, and peak load.
9. **Record decisions.** Capture alternatives, trade-offs, assumptions, and conditions for revisiting the design.

## 5. Example: customer onboarding

Candidate contexts might include:

- **Application Journey:** Tracks the state and progression of an application.
- **Identity Verification:** Manages verification requests, outcomes, and provider interactions.
- **Eligibility and Risk:** Applies relevant eligibility and risk decisions.
- **Account Opening:** Coordinates creation of an account in an authoritative banking platform.
- **Customer Communications:** Sends approved messages based on business events.

These are illustrative candidates. A real design may combine or split capabilities depending on domain complexity, existing systems, ownership, transaction needs, and regulatory constraints.

A key distinction is between **workflow state** and **business data ownership**. An orchestrator may track that verification has completed without becoming the authoritative owner of the full identity-verification record.

## 6. Avoiding common boundary mistakes

### Splitting by technical layer

Creating separate services for controllers, business logic, and database access can preserve the same coupling while adding network overhead.

**Better approach:** Organize around business responsibilities and meaningful autonomy.

### One service per database table

Tables are implementation details, not reliable business boundaries.

**Better approach:** Group behavior and data around business invariants and ownership.

### Shared write access

When multiple services modify the same data, ownership and consistency become unclear.

**Better approach:** Establish an authoritative owner and expose controlled APIs or events.

### Excessively broad services

A service that owns many unrelated capabilities can become a bottleneck.

**Better approach:** Split when distinct change patterns, scaling needs, ownership, or domain models justify it.

### Splitting too early

Premature decomposition creates operational overhead before boundaries are understood.

**Better approach:** Consider a modular monolith as a stepping stone when it allows domain boundaries to mature before independent deployment is needed.

## 7. Measuring boundary quality

There is no single universal score, but useful signals include:

- Frequency of coordinated changes across services.
- Number of teams needed for a typical feature.
- Cross-service calls required for common business operations.
- Data ownership exceptions and direct database dependencies.
- Deployment coupling and rollback complexity.
- Whether each service has a clear business purpose and accountable owner.
- Whether failure in one capability causes avoidable failure elsewhere.

Use these signals to investigate design problems, not as rigid targets. Some workflows legitimately cross several capabilities.

## 8. Architecture decision record (ADR) template

```markdown
# ADR: [Decision title]

- Status: Proposed | Accepted | Superseded
- Date: YYYY-MM-DD
- Decision owners: [Team or role]

## Context
What business and technical problem are we solving?

## Decision drivers
- Business capability and ownership
- Consistency and transaction requirements
- Change frequency
- Availability and performance
- Security and regulatory requirements
- Operating cost

## Options considered
1. Modular monolith
2. One service per bounded context
3. Alternative decomposition

## Decision
Describe the chosen boundaries and responsibilities.

## Consequences
List benefits, trade-offs, risks, and operational impacts.

## Revisit when
Define evidence or conditions that would trigger reassessment.
```

## 9. Key takeaways

Good boundaries follow business meaning, protect important invariants, enable clear ownership, and minimize unnecessary coordination.

**The goal is not maximum service independence. It is the right degree of autonomy for the business and operating model.**

## Further reading

- [Martin Fowler — Bounded Context](https://martinfowler.com/bliki/BoundedContext.html)
- [Microsoft — Domain Analysis](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis)
- [Martin Fowler — Monolith First](https://martinfowler.com/bliki/MonolithFirst.html)

## Next in the series

**Communication Patterns and API Design: Choosing Between Synchronous Calls, Events, and Messaging.**

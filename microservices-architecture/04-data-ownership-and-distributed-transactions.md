# Data Ownership and Distributed Transactions

> **Drop My Knowledge | Architecture Series 04**
>
> Distributed data is not just a database design problem. It is a business consistency and recovery problem.

## 1. Why data ownership matters

Microservices are intended to own business capabilities. If several services directly read and write the same tables, they become coupled through a shared implementation.

A service should generally be authoritative for the data and business rules within its responsibility. Other services access that information through supported interfaces, events, or purpose-built read models.

This does not mean every service must run a separate database server. Logical ownership, access boundaries, and independent evolution matter more than physical server count.

## 2. Database-per-service

The database-per-service pattern gives each service authority over its own persistence model.

### Benefits

- Reduces direct schema coupling.
- Allows persistence technology to fit a service's needs.
- Supports independent schema evolution.
- Makes ownership and access controls clearer.

### Trade-offs

- Cross-service joins are no longer simple local queries.
- Reporting may need replicated read models.
- Cross-service transactions become harder.
- Data duplication and eventual consistency need explicit governance.

A shared database platform can still be used if services have controlled schemas, permissions, and ownership. The anti-pattern is uncontrolled cross-service access, especially shared writes.

## 3. ACID transactions and distributed workflows

A local relational database transaction can provide atomicity, consistency, isolation, and durability within its transactional boundary.

When a business operation spans multiple services and databases, a single local transaction usually cannot provide atomicity across the whole workflow without introducing additional distributed transaction infrastructure and trade-offs.

The architect must identify which invariants must be immediate and which can be maintained through an asynchronous process.

## 4. Eventual consistency

Eventual consistency means that replicas or downstream views may temporarily differ but converge when updates are successfully processed.

It is often appropriate for notifications, search indexes, analytics, and status views. It may be inappropriate for a decision that must immediately enforce a critical balance or eligibility invariant.

For each workflow, document:

- What is authoritative?
- How stale may a view be?
- What does the user see while processing is pending?
- How are failed updates detected and repaired?
- Which actions require immediate consistency?

## 5. Saga pattern

A Saga coordinates a sequence of local transactions. If a later step fails, the workflow may execute compensating business actions for completed steps.

Two common approaches are:

- **Orchestration:** A coordinator tracks workflow state and directs each step.
- **Choreography:** Services react to events and trigger subsequent actions.

### Illustrative example

1. Create an onboarding application.
2. Complete identity verification.
3. Evaluate eligibility.
4. Request account creation.
5. Record the final outcome and notify the customer.

If account creation fails, the system might retry, leave the application in a pending state, or route it for operational review. It should not assume that all earlier actions can be reversed.

A Saga needs defined timeouts, retry policies, idempotency, durable workflow state, observability, and manual recovery procedures.

## 6. Transactional outbox

A common reliability problem occurs when a service updates its database and publishes an event separately:

1. The database update succeeds.
2. Publishing the event fails.
3. Downstream services never learn about the update.

The transactional outbox pattern writes the business change and an outgoing event record in the same local database transaction. A separate publisher delivers outbox records to the messaging system.

This avoids the database-write/message-publish dual-write gap, but it does not automatically guarantee exactly-once processing end to end. Publishers and consumers still need to handle retries and duplicates safely.

## 7. Idempotency and deduplication

An operation is idempotent when repeating the same operation produces the same intended outcome as performing it once.

In distributed systems, duplicate requests and messages are normal possibilities. Design important commands with a stable operation identifier or idempotency key, durable processing state, and clearly defined duplicate behavior.

Deduplication windows and key retention must match the business risk. A short-lived cache may be insufficient for a high-value business operation.

## 8. CQRS and read models

Command Query Responsibility Segregation (CQRS) separates the model used to change state from the model used to query it.

CQRS can help when read and write workloads or models differ substantially. A read model may be updated asynchronously from events, making queries efficient but potentially stale.

CQRS is not mandatory for microservices. Introduce it when the complexity is justified by distinct requirements.

## 9. Choosing a consistency approach

| Business need | Potential approach | Key consideration |
|---|---|---|
| Enforce an invariant within one service | Local ACID transaction | Keep the invariant within the local boundary where practical |
| Update downstream search or analytics | Event-driven projection | Define acceptable staleness and repair |
| Coordinate a long-running business journey | Saga or durable workflow | Model failure, compensation, and manual recovery |
| Persist state and publish an event reliably | Transactional outbox | Consumers still need idempotency |
| Serve queries across several contexts | Read model or query API | Avoid uncontrolled cross-service database joins |
| Prevent duplicate high-value commands | Idempotency key and durable state | Define scope, retention, and conflict behavior |

## 10. Common anti-patterns

- Shared write access to the same business tables.
- Treating eventual consistency as acceptable without checking business requirements.
- Using a Saga without a recovery or operational intervention path.
- Assuming compensation reverses every external side effect.
- Assuming a message broker provides end-to-end exactly-once business processing.
- Introducing CQRS everywhere without a demonstrated need.
- Building reporting through large numbers of synchronous calls at request time.

## 11. Architecture review checklist

- [ ] Is each data entity's authoritative owner documented?
- [ ] Are transactional invariants identified?
- [ ] Is the consistency model explicit for each workflow?
- [ ] Are outbox or equivalent reliable-publishing controls needed?
- [ ] Are duplicate commands and messages handled safely?
- [ ] Are Saga timeouts, retries, compensation, and manual recovery defined?
- [ ] Are read models allowed to be stale, and by how much?
- [ ] Can failed or missing events be detected and repaired?
- [ ] Are data retention, privacy, and audit obligations addressed?

## 12. Key takeaways

Data ownership defines authority. Consistency requirements define what the system must guarantee. Patterns such as Saga, outbox, idempotency, and CQRS address different problems and should not be treated as interchangeable.

**Design around business invariants first; choose distributed-data patterns only after the consistency and recovery requirements are explicit.**

## Further reading

- [Martin Fowler — Database per Service](https://microservices.io/patterns/data/database-per-service.html)
- [microservices.io — Saga pattern](https://microservices.io/patterns/data/saga.html)
- [microservices.io — Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox.html)
- [Martin Fowler — CQRS](https://martinfowler.com/bliki/CQRS.html)

## Next in the series

**Resilience, Security, and Observability: Designing for Partial Failure.**

# Communication Patterns and API Design

> **Drop My Knowledge | Architecture Series 03**
>
> Communication choices define latency, coupling, failure behavior, and how independently services can evolve.

## 1. The architectural decision

Microservices communicate over networks, where latency, partial failure, duplicate delivery, and incompatible contracts are normal design concerns.

The key decision is not simply REST versus messaging. It is: **What interaction does the business require, and what failure and consistency behavior is acceptable?**

## 2. Synchronous communication

With synchronous communication, a caller sends a request and waits for a response. HTTP APIs using REST conventions are a common example.

### Advantages

- Straightforward request-response semantics.
- Immediate success or failure feedback.
- Easy fit for queries and commands requiring a timely response.

### Trade-offs

- The caller depends on the availability and latency of the downstream service.
- Long call chains amplify latency and failure propagation.
- Changes to API contracts can affect multiple consumers.

Use synchronous calls when an immediate answer is genuinely required and the dependency can be managed with clear timeouts and failure behavior.

## 3. Asynchronous messaging and events

A producer sends a message to a broker or event platform. Processing may happen later, decoupling the producer from the consumer's immediate availability.

### Commands, events, and messages

- **Command:** Requests that a particular action be performed, such as `OpenAccount`.
- **Event:** States that something has happened, such as `AccountOpened`.
- **Message:** A general envelope used to convey a command, event, or other payload.

Events should describe meaningful facts, not merely mirror internal implementation details.

### Advantages

- Temporal decoupling between producer and consumer.
- Better support for buffering and burst handling.
- Multiple consumers can react to a business event.
- Useful for long-running workflows and integration.

### Trade-offs

- Eventual consistency and delayed feedback.
- Duplicate delivery and ordering considerations.
- More difficult debugging without correlation and tracing.
- Schema evolution and replay require discipline.

A message broker does not eliminate coupling automatically. Consumers may still depend heavily on event schemas and business semantics.

## 4. Choosing a communication style

| Requirement | Likely fit | Important caveat |
|---|---|---|
| Retrieve current application status | Synchronous query | Protect against slow downstream dependencies |
| Validate a value needed immediately | Synchronous request | Keep the call bounded and define failure behavior |
| Notify multiple systems that an account opened | Domain event | Define schema evolution and delivery semantics |
| Process documents asynchronously | Queue or event-driven worker | Track progress and expose status |
| Coordinate a long-running onboarding journey | Workflow orchestration, often with asynchronous steps | Define timeouts, retries, compensation, and manual recovery |
| Update a local read model from domain changes | Event subscription | Handle duplicates, ordering, and replay |

Choose based on business semantics, not technology fashion. A single system may appropriately use REST, messaging, and events.

## 5. API design principles

### Design around business intent

Prefer APIs that express business capabilities rather than exposing internal database structure.

### Keep contracts explicit

Document request and response schemas, validation, errors, authorization, rate limits, and expected behavior.

### Use consistent error semantics

Differentiate validation errors, authorization failures, conflicts, throttling, transient dependency failures, and unexpected server errors.

### Plan for compatibility

Prefer additive changes when possible. Consumers should tolerate unknown optional fields where the contract permits. Breaking changes need an explicit migration and versioning strategy.

### Apply idempotency where needed

For operations such as payment initiation or account-opening requests, a client retry must not accidentally create duplicate business actions. An idempotency key can help, but its scope, retention, and conflict behavior must be defined.

### Secure every boundary

Authenticate callers, authorize actions, validate input, limit abusive traffic, and avoid exposing sensitive information in responses or logs.

## 6. Event contract design

A useful event envelope may include:

- Event identifier.
- Event type and schema version.
- Occurrence timestamp.
- Producer or source.
- Correlation or causation identifier where relevant.
- Business entity identifier.
- Event payload with only necessary data.

For example:

```json
{
  "eventId": "example-event-001",
  "eventType": "AccountOpened",
  "schemaVersion": 1,
  "occurredAt": "2026-10-18T10:00:00Z",
  "correlationId": "example-journey-123",
  "data": {
    "accountReference": "example-account-456",
    "productType": "CURRENT"
  }
}
```

All values above are illustrative. Avoid putting unnecessary personal, financial, or confidential information in events. Consider whether consumers should receive a reference and retrieve details through an authorized interface instead.

## 7. Reliability patterns for communication

- **Timeouts:** Bound how long a caller waits.
- **Retries:** Retry only suitable failures, with bounded backoff and jitter.
- **Circuit breakers:** Stop repeated calls to a dependency that is failing.
- **Bulkheads:** Limit how much one dependency can consume.
- **Dead-letter handling:** Quarantine messages that cannot be processed, with monitoring and controlled replay.
- **Idempotent consumers:** Safely handle duplicate messages.
- **Correlation IDs:** Connect logs and traces across service boundaries.

These patterns need explicit policies. For example, retrying a request after a timeout may be unsafe if the original operation succeeded but the response was lost.

## 8. Avoiding communication anti-patterns

- Avoid deep synchronous call chains for work that does not require an immediate response.
- Avoid using events as a substitute for a clearly defined domain model.
- Avoid exposing internal persistence models as public contracts.
- Avoid unbounded retries and retry storms.
- Avoid assuming message delivery is exactly once end to end.
- Avoid versioning every API change as breaking; prefer compatible evolution where feasible.
- Avoid creating a shared event schema that forces unrelated domains to change together.

## 9. Architecture review checklist

- [ ] Is the interaction synchronous or asynchronous for a clear business reason?
- [ ] Are latency and availability requirements documented?
- [ ] Are timeout and retry policies explicit?
- [ ] Are commands and events semantically distinct?
- [ ] Are contracts documented and compatibility tested?
- [ ] Are authorization and sensitive-data controls defined?
- [ ] Are duplicate delivery and idempotency addressed?
- [ ] Are correlation, tracing, and operational ownership in place?
- [ ] Is there a recovery strategy for failed requests or messages?

## 10. Key takeaways

Communication patterns are architectural decisions. They determine the strength of dependencies, failure propagation, and the consistency experienced by customers and downstream systems.

**Use synchronous communication for bounded interactions that need an immediate response; use asynchronous messaging and events when temporal decoupling and eventual processing better fit the business.**

## Further reading

- [Microsoft — Communication in microservices](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/architect-microservice-container-applications/communication-in-microservice-architecture)
- [AWS — Messaging and event-driven architecture](https://aws.amazon.com/event-driven-architecture/)
- [CloudEvents specification](https://cloudevents.io/)

## Next in the series

**Data Ownership and Distributed Transactions: Consistency Without a Shared Database Transaction.**

Load Balancer: Distributes incoming traffic across multiple servers.

API Gateway: Provides a single entry point for routing, authentication, and rate limiting.

CQRS: Separates read and write models when their requirements differ significantly.

Cache-Aside: Loads data into the cache on demand.

Write-Through: Updates the cache and database together.

Materialized View: Precomputes data to make expensive queries faster.

Circuit Breaker: Stops repeated calls to a failing dependency.

Retry with Exponential Backoff: Retries transient failures with increasing delays.

Bulkhead: Isolates failures so one overloaded component doesn't bring down everything.

Timeout: Prevents requests from waiting indefinitely.

Event-Driven Architecture: Components communicate through events.

Saga Pattern: Coordinates distributed transactions using local transactions and compensating actions.

Transactional Outbox: Helps reliably publish events alongside database changes.

Idempotency: Makes repeated requests safe, especially in payment systems.

Strangler Fig: Enables gradual migration from a legacy system to a new architecture.


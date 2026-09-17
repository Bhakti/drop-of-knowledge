# Cloud-Native Banking Payment System — Design Document

## 1. Problem framing

Design a system that lets a customer move money from Account A to Account B (or to an external bank via a rail like ACH/RTP/SWIFT), with:

- Correctness: money is never created or destroyed (conservation invariant)
- Exactly-once effect despite retries, timeouts, and partial failures
- Auditability: every state transition is traceable
- Horizontal scalability and multi-region resilience
- Regulatory constraints: PCI-DSS, data residency, audit trails, reconciliation

This is a distributed transaction problem across service boundaries, which is why it's a canonical interview question — it forces you to talk about consistency, idempotency, and failure handling instead of just CRUD.

---

## 2. High-Level Design (HLD)

### 2.1 Core services

| Service | Responsibility | Store |
|---|---|---|
| API Gateway | AuthN/Z, rate limiting, request routing, TLS termination | — |
| Payment Service | Accepts payment requests, validates input, owns idempotency, emits `payment.initiated` | Payment DB (Postgres) |
| Fraud/Risk Service | Real-time risk scoring, rules + ML model | Risk DB / feature store |
| Account Service | Holds/releases funds, enforces balance & limit checks | Account DB (Postgres, strongly consistent) |
| Ledger Service | Double-entry bookkeeping, source of truth for money movement | Ledger DB (append-only) |
| Saga Orchestrator | Coordinates the multi-step transaction and compensations | Saga state store |
| Notification Service | Emails/SMS/push/webhooks to customer & merchant | — |
| Reconciliation Service | Batch job comparing ledger vs external rail statements | — |

### 2.2 Why this shape

- Each service owns its own database (database-per-service) so teams can scale and deploy independently.
- Money movement is split into **Account Service** (mutable balances, used for fast checks) and **Ledger Service** (immutable double-entry journal, the actual source of truth). This separation is what most real banking cores do — balances are a materialized, cached projection of the ledger.
- Kafka decouples the services temporally: a slow/down downstream service doesn't block the caller, and every event is replayable for audit/reconciliation.

### 2.3 Request flow (happy path)

1. Client → API Gateway → Payment Service: `POST /payments` with an `Idempotency-Key`.
2. Payment Service persists a `PENDING` payment row in the same transaction it checks/writes the idempotency key (see §6), then publishes `payment.initiated` to Kafka and returns `202 Accepted` with a payment ID.
3. Saga Orchestrator consumes `payment.initiated` and drives the saga:
   a. Call Fraud Service → `fraud.approved` / `fraud.rejected`
   b. Call Account Service to **hold/debit** the sender → `funds.reserved` / `funds.insufficient`
   c. Call Ledger Service to write the double-entry journal (debit sender, credit receiver) → `ledger.posted`
   d. Call Account Service to release the hold and finalize / credit receiver's account → `funds.settled`
   e. Publish `payment.completed`, trigger Notification Service
4. Any step failing triggers **compensating transactions** in reverse order (§5).

---

## 3. APIs

### 3.1 Create payment

```
POST /v1/payments
Headers:
  Authorization: Bearer <JWT>
  Idempotency-Key: <client-generated UUID>
Body:
{
  "sourceAccountId": "acc_123",
  "destinationAccountId": "acc_456",
  "amount": "250.00",
  "currency": "USD",
  "reference": "invoice-9981",
  "paymentType": "INTERNAL_TRANSFER"
}

201 Created / 202 Accepted
{
  "paymentId": "pay_9f3a...",
  "status": "PENDING",
  "createdAt": "2026-09-13T10:00:00Z"
}
```

### 3.2 Get payment status

```
GET /v1/payments/{paymentId}
200 OK
{
  "paymentId": "pay_9f3a...",
  "status": "COMPLETED | PENDING | FAILED | COMPENSATING | REVERSED",
  "amount": "250.00",
  "currency": "USD",
  "failureReason": null,
  "history": [
    {"state": "PENDING", "at": "..."},
    {"state": "FRAUD_APPROVED", "at": "..."},
    {"state": "FUNDS_RESERVED", "at": "..."},
    {"state": "LEDGER_POSTED", "at": "..."},
    {"state": "COMPLETED", "at": "..."}
  ]
}
```

### 3.3 Cancel payment (only while PENDING)

```
POST /v1/payments/{paymentId}/cancel
Idempotency-Key: <uuid>
200 OK { "paymentId": "...", "status": "CANCELLED" }
409 Conflict  -> if already past the cancellable window
```

### 3.4 Webhook (server-to-server, e.g. to merchant)

```
POST <merchant_callback_url>
{
  "eventId": "evt_...",
  "paymentId": "pay_...",
  "status": "COMPLETED",
  "signature": "HMAC-SHA256(...)"   // for the receiver to verify authenticity
}
```

Design notes for the API surface:
- `Idempotency-Key` is mandatory on every mutating endpoint — see §6.
- Status endpoint is polling-friendly; a websocket/SSE stream or webhook is offered for real-time updates so clients aren't forced to poll.
- All amounts are transmitted as strings/decimal, never floats.

---

## 4. Database schema

Each service owns its schema; no cross-service joins. Below are the key tables.

### 4.1 Payment Service (Postgres)

```sql
CREATE TABLE payments (
  payment_id       UUID PRIMARY KEY,
  source_account   UUID NOT NULL,
  dest_account     UUID NOT NULL,
  amount           NUMERIC(18,2) NOT NULL,
  currency         CHAR(3) NOT NULL,
  status           VARCHAR(20) NOT NULL,      -- PENDING/COMPLETED/FAILED/COMPENSATING/REVERSED
  reference        VARCHAR(255),
  created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at       TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE idempotency_keys (
  idempotency_key  VARCHAR(64) PRIMARY KEY,
  request_hash     VARCHAR(64) NOT NULL,      -- hash of request body, to detect key reuse w/ different payload
  payment_id       UUID REFERENCES payments(payment_id),
  response_snapshot JSONB,
  created_at       TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Transactional outbox: written in the SAME db transaction as the payment row
CREATE TABLE outbox_events (
  id               BIGSERIAL PRIMARY KEY,
  aggregate_id     UUID NOT NULL,             -- payment_id
  event_type       VARCHAR(60) NOT NULL,      -- e.g. payment.initiated
  payload          JSONB NOT NULL,
  created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
  published        BOOLEAN NOT NULL DEFAULT false
);
```

### 4.2 Ledger Service (append-only, double-entry)

```sql
CREATE TABLE ledger_entries (
  entry_id       UUID PRIMARY KEY,
  transaction_id UUID NOT NULL,        -- groups the debit+credit pair
  account_id     UUID NOT NULL,
  direction      VARCHAR(6) NOT NULL,  -- DEBIT | CREDIT
  amount         NUMERIC(18,2) NOT NULL,
  currency       CHAR(3) NOT NULL,
  balance_after  NUMERIC(18,2) NOT NULL,
  posted_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  payment_id     UUID NOT NULL
);
-- Invariant enforced at the application layer + a nightly reconciliation job:
-- SUM(debits) == SUM(credits) for every transaction_id
CREATE UNIQUE INDEX ux_ledger_txn_account_dir ON ledger_entries(transaction_id, account_id, direction);
```

### 4.3 Account Service

```sql
CREATE TABLE accounts (
  account_id      UUID PRIMARY KEY,
  available_balance NUMERIC(18,2) NOT NULL,
  held_balance      NUMERIC(18,2) NOT NULL DEFAULT 0,
  currency          CHAR(3) NOT NULL,
  version           BIGINT NOT NULL DEFAULT 0   -- optimistic concurrency
);

CREATE TABLE holds (
  hold_id      UUID PRIMARY KEY,
  account_id   UUID REFERENCES accounts(account_id),
  payment_id   UUID NOT NULL,
  amount       NUMERIC(18,2) NOT NULL,
  status       VARCHAR(20) NOT NULL,  -- ACTIVE/RELEASED/CAPTURED
  created_at   TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

`version` on `accounts` is used for optimistic locking (`UPDATE accounts SET available_balance = ..., version = version+1 WHERE account_id=? AND version=?`) so concurrent debits never lost-update each other.

---

## 5. Kafka topics and Saga design

### 5.1 Topics

| Topic | Producer | Key | Purpose |
|---|---|---|---|
| `payment.initiated` | Payment Service | paymentId | Kicks off the saga |
| `fraud.check.requested` | Orchestrator | paymentId | Ask fraud service to score |
| `fraud.checked` | Fraud Service | paymentId | approved/rejected |
| `funds.reserve.requested` | Orchestrator | paymentId | Ask account service to hold funds |
| `funds.reserved` / `funds.insufficient` | Account Service | paymentId | Result of hold |
| `ledger.post.requested` | Orchestrator | paymentId | Ask ledger to record double-entry |
| `ledger.posted` / `ledger.failed` | Ledger Service | paymentId | Result |
| `funds.settle.requested` | Orchestrator | paymentId | Capture the hold, credit receiver |
| `payment.completed` / `payment.failed` | Orchestrator | paymentId | Terminal state |
| `saga.compensate` | Orchestrator | paymentId | Triggers rollback steps |
| `payment.dlq` | (any consumer) | paymentId | Dead-letter for poison messages |

Partitioning by `paymentId` guarantees ordering per payment while allowing horizontal scale across partitions. Each topic has a matching `*.dlq` after N retries (backoff + max-retry consumer wrapper).

### 5.2 Choreography vs orchestration

- **Choreography** (services react to each other's events with no central brain) scales well and decouples teams, but the overall transaction flow becomes implicit — hard to see, hard to debug, hard to add new compensations to.
- **Orchestration** (a Saga Orchestrator explicitly calls each step and tracks state) is what most banking systems use in practice, because auditors and engineers need one place that says "here is the exact state of this transaction and here is what happens next." That's the design used above.

### 5.3 Saga steps and compensations

| Step | Forward action | Compensating action |
|---|---|---|
| 1 | Fraud check | (none — no side effect yet) |
| 2 | Reserve funds (hold) on sender account | Release hold |
| 3 | Post ledger double-entry (debit sender, credit receiver, both pending) | Post a reversing ledger entry |
| 4 | Capture hold, finalize sender debit, credit receiver's available balance | Reverse the credit, restore sender balance |
| 5 | Notify customer | Send a "payment reversed" notification |

The orchestrator persists its own state machine (`saga_state` table: `payment_id`, `current_step`, `status`, `last_event`) so that if the orchestrator instance crashes, another instance can resume from the last durably recorded step instead of restarting or losing track.

---

## 6. Idempotency (this is usually the crux of the interview)

Payments must never be double-processed even if:
- The client retries a timed-out request
- Kafka redelivers a message (at-least-once delivery)
- A consumer crashes after doing work but before committing its offset

**Mechanisms, layered:**

1. **Client-supplied `Idempotency-Key`** on every mutating API call. The Payment Service stores `(idempotency_key, request_hash) → response` in the same DB transaction as the payment row. A repeated request with the same key and same body short-circuits to the stored response; same key with a *different* body returns `422`.
2. **Transactional outbox pattern** for publishing: the `payment.initiated` event row is written to `outbox_events` in the *same* local DB transaction as the payment row, and a separate poller/CDC (e.g. Debezium) publishes it to Kafka and marks it published. This avoids the classic "DB commit succeeded, Kafka publish failed" split-brain.
3. **Consumer-side dedup**: every event carries the same key (`paymentId` + step name). Consumers keep a `processed_events(event_id PRIMARY KEY)` table and do `INSERT ... ON CONFLICT DO NOTHING` before performing side effects, so a redelivered message is a no-op.
4. **Idempotent ledger writes**: the unique index on `(transaction_id, account_id, direction)` makes re-posting the same ledger entry fail safely instead of double-booking.
5. **Optimistic concurrency** on `accounts.version` prevents two concurrent debits from silently overwriting each other's balance update.

---

## 7. Failure scenarios

| Scenario | Handling |
|---|---|
| Client times out waiting for `POST /payments`, retries | Same `Idempotency-Key` → returns the original `paymentId`/status, no duplicate payment created |
| Orchestrator crashes mid-saga | New instance reads `saga_state` table, resumes from `current_step` |
| Fraud service is down | Orchestrator retries with backoff; after max retries, payment moves to `FAILED` (fail-closed for money movement) |
| Account debit succeeds but ledger post fails | Compensation releases the hold; payment marked `FAILED`; no money actually left the account since the hold was never captured |
| Ledger post succeeds but downstream settle fails | Saga triggers a reversing ledger entry, restoring balances, before marking `REVERSED` |
| Kafka broker outage | Producers buffer/retry with `acks=all`; consumers pause and resume from last committed offset — no data loss, some added latency |
| Duplicate Kafka delivery (at-least-once) | Consumer-side idempotency table makes reprocessing a no-op |
| Poison message (malformed event) | Retried N times with backoff, then routed to `*.dlq` topic for manual/automatic remediation, alert fired |
| Two concurrent transfers debit the same account | Optimistic concurrency (`version` column) — the loser retries against the fresh balance |
| Partial network partition between regions | Each region's writes are scoped to accounts owned by that region (data locality); cross-region transfers go through the saga with longer timeouts and explicit compensation, never a blocking 2PC |
| Reconciliation mismatch (ledger vs external bank rail) | Nightly batch job flags mismatched transaction IDs for manual review; system does not auto-correct customer-facing balances without a human-reviewed adjustment entry |

---

## 8. Security

- **Transport**: mTLS between all internal services; TLS 1.3 for all external endpoints.
- **AuthN/Z**: OAuth2/OIDC + short-lived JWTs at the edge; internal service-to-service calls use SPIFFE/SPIFFE-style workload identity rather than shared secrets.
- **PCI-DSS scope reduction**: PANs/card data are tokenized at the edge (or never touch our systems if using a PCI-compliant vault/processor); only tokens flow through internal services.
- **Encryption at rest**: AES-256 for all databases; envelope encryption with keys managed by a KMS/HSM; separate keys per data domain so a compromise doesn't expose everything.
- **Secrets management**: Vault/KMS-issued short-lived credentials, no secrets in code or config files.
- **Least privilege**: Account Service and Ledger Service are the only services with write access to money-movement tables; everything else calls them through their APIs.
- **Audit logging**: every state transition and every ledger entry is immutable and append-only, signed/hash-chained so tampering is detectable; logs shipped to a separate, access-restricted store.
- **Rate limiting & anomaly detection** at the gateway to blunt credential-stuffing and enumeration attacks.
- **Idempotency keys and webhook payloads are HMAC-signed** so a receiver can verify authenticity and replay-protect using a nonce + timestamp window.
- **Data residency**: account and ledger data pinned to the customer's region to satisfy regulatory requirements; cross-region replication is for DR only, encrypted in transit and at rest.

---

## 9. Non-functional requirements (NFRs)

| NFR | Target / approach |
|---|---|
| Availability | 99.99% for the payment initiation path; achieved via multi-AZ deployment, multi-region active-active for read paths and active-passive with fast failover for the ledger write path |
| Latency | p50 < 100ms, p99 < 300ms for `POST /payments` (this only needs to durably record intent + emit the event — the saga itself completes asynchronously in the background, typically within seconds) |
| Throughput | Horizontally scale Payment Service and Kafka partitions; target designed per peak TPS with headroom (e.g. 5,000 TPS sustained, 3x burst) |
| Consistency | Strong consistency within each service's own DB (ACID); eventual consistency across the saga, bounded by saga step timeouts and monitored SLAs |
| Durability | Ledger entries and outbox events are never lost — replicated DB, `acks=all` on Kafka producers, WAL-based backups |
| Scalability | Stateless services behind the gateway scale horizontally; databases scale via read replicas and (for very high volume) sharding by account ID |
| Observability | Distributed tracing (a single `paymentId`/trace ID follows the request through every service and Kafka hop), structured logs, metrics + alerting on saga step failure rates and DLQ depth |
| Disaster recovery | RPO near-zero for ledger (synchronous or near-synchronous cross-AZ replication), RTO in minutes via automated failover runbooks; regular DR game days |
| Compliance | PCI-DSS, SOC 2, regional banking regulations (e.g. reserve requirements on holds, reporting for large transactions) |

---

## 10. How to talk through this in an interview

A good structure, in order:
1. Clarify scope (internal transfer vs external rail, sync vs async response, volume).
2. Draw the HLD — client → gateway → payment service → Kafka → saga orchestrator → account/ledger/fraud/notification.
3. Walk through the happy path step by step.
4. Immediately raise "what if step 3 fails after step 2 succeeded?" and introduce the Saga pattern with compensations — this is usually the signal the interviewer is listening for.
5. Explain idempotency at every layer (API key, outbox, consumer dedup, ledger unique constraint) — most candidates only mention the API-level key and miss the outbox/consumer-dedup pieces.
6. Cover the ledger's double-entry invariant as the actual source of truth, with account balances as a fast-read projection.
7. Close with security and NFRs, tying each choice back to a concrete constraint (PCI scope, RPO/RTO, latency budget) rather than listing buzzwords.

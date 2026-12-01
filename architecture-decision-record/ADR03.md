# ADR-003: Adopt Amazon MSK Over Amazon EventBridge for Core Payments Event Backbone

## Status

Accepted

## Date

2026-10-29

## Authors

Enterprise Architecture Review Board

---

# Title

Adopt Amazon MSK Instead of Amazon EventBridge as the Primary Event Backbone for Corporate Payments Processing

---

# Context

The Corporate Payments Platform processes:

- High-value payments
- Bulk payments
- Cross-border payments
- Real-time payment events
- Settlement instructions
- Payment status updates
- Regulatory reporting events

The platform is expected to support:

- Millions of payment events per day
- Near real-time processing
- Event replay capabilities
- Exactly-once processing patterns
- Long-term retention
- Auditability
- Independent microservice scalability

Potential event routing technologies evaluated:

1. Amazon EventBridge
2. Amazon MSK (Managed Streaming for Apache Kafka)

The platform requires durable event streaming and event replay capabilities beyond simple event routing.

---

# Decision

We will adopt **Amazon MSK (Managed Streaming for Apache Kafka)** as the strategic event backbone for the Corporate Payments Platform.

Amazon EventBridge will continue to be used selectively for:

- AWS service integrations
- Operational events
- Infrastructure automation
- SaaS integrations

However, payment business events will be transported through Amazon MSK.

---

# Architecture Overview

```text
Payment Initiated
        |
        v

+-------------------+
| Payment Service   |
+---------+---------+
          |
          v

+-------------------+
| Amazon MSK        |
| Payment Topics    |
+---------+---------+
          |
          +------------------+
          |                  |
          v                  v

+--------------+    +------------------+
| Fraud Check  |    | AML Screening    |
+--------------+    +------------------+

          |
          v

+-------------------+
| Settlement Svc    |
+-------------------+

          |
          v

+-------------------+
| Ledger Service    |
+-------------------+
```

---

# Decision Drivers

| Driver | Importance |
|----------|------------|
| Event Replay | Critical |
| Auditability | Critical |
| Throughput | Critical |
| Event Retention | High |
| Payment Reliability | Critical |
| Event Ordering | High |
| Consumer Scalability | High |
| AWS Integration Simplicity | Medium |

---

# Options Considered

## Option 1: Amazon EventBridge

### Advantages

- Fully managed service
- No broker management
- Native AWS integrations
- Simple routing model
- Schema Registry support
- Event filtering capabilities

### Disadvantages

- Limited event retention
- Not designed as an event store
- Limited replay capabilities
- Less suitable for high-throughput streaming workloads
- Reduced control over partitioning strategy
- Less suited for large-scale financial event processing

---

## Option 2: Amazon MSK

### Advantages

- High throughput event streaming
- Long-term event retention
- Event replay capability
- Partition-based scalability
- Strong consumer group model
- Industry-standard Kafka ecosystem
- Supports event sourcing architectures
- Better alignment with payment processing requirements

### Disadvantages

- Greater operational complexity
- Kafka expertise required
- Higher infrastructure costs
- Capacity planning responsibilities

---

# Decision Rationale

The Corporate Payments Platform requires event streaming rather than simple event distribution.

Core requirements include:

### Event Replay

Ability to replay historical payment events.

Example:

```text
Fraud Service Outage

Replay Events
  From 10:00 AM
  To 10:15 AM

Recover Missing Processing
```

EventBridge is not optimized for this model.

MSK provides native replay capabilities.

---

### Payment Auditability

Banking regulations require complete payment lineage.

Example:

```text
Payment Created
Payment Validated
Fraud Check Passed
AML Approved
Settlement Completed
```

All events must remain available for audit and investigation.

MSK retention policies support this requirement.

---

### High Throughput Processing

Expected future workloads:

```text
Millions of Payment Events
Per Day
```

Kafka's partition model supports horizontal scaling of both producers and consumers.

---

### Event Ordering

Certain payment workflows require ordered event processing.

Examples:

```text
Payment Created
Payment Approved
Payment Settled
```

Kafka partitions provide deterministic ordering within keys such as:

```text
PaymentId
AccountId
CustomerId
```

---

### Event Sourcing Readiness

Future modernization initiatives may adopt:

- Event Sourcing
- CQRS
- Real-Time Analytics
- Fraud Detection Streams

MSK provides better architectural alignment for these patterns.

---

# Consequences

## Positive

### Durable Event Backbone

Events can be retained for extended periods.

### Replay Capability

Supports recovery and reprocessing.

### Scalability

Independent scaling of producers and consumers.

### Ecosystem Support

Large Kafka ecosystem including:

- Kafka Streams
- Flink
- Spark
- OpenSearch connectors

### Future-Proofing

Supports advanced streaming architectures.

---

## Negative

### Operational Complexity

Requires Kafka operational expertise.

### Cost

More expensive than simple event routing solutions.

### Governance Requirements

Topic management and schema governance become critical.

---

# Usage Guidelines

## Use Amazon MSK For

### Business-Critical Events

Examples:

```text
Payment Events
Settlement Events
Ledger Events
Fraud Events
AML Events
Customer Transaction Events
```

### Event Streaming

Examples:

```text
Real-Time Payments
Transaction Processing
Analytics Streams
Event Sourcing
```

---

## Use Amazon EventBridge For

### Operational Events

Examples:

```text
Application Deployment
Infrastructure Events
Platform Notifications
```

### AWS Service Integration

Examples:

```text
Lambda Triggers
Step Functions
CloudWatch Events
SaaS Integrations
```

---

# Architecture Principles

1. Payment events are immutable.
2. Kafka topics are the system of event record.
3. Consumers must be idempotent.
4. Event schemas must be versioned.
5. Sensitive data must be encrypted.
6. Replay must be supported without data loss.
7. Event ordering must be preserved per payment.

---

# Future Considerations

The architecture may evolve to:

```text
Amazon MSK
      +
Flink
      +
Real-Time Fraud Engine
```

or

```text
Amazon MSK
      +
CQRS
      +
Event Sourcing
```

without requiring major redesign.

---

# Final Decision

The organization will adopt **Amazon MSK as the strategic event backbone** for the Corporate Payments Platform because the solution requires durable event streaming, replayability, high throughput, ordered processing, and auditability.

Amazon EventBridge remains the preferred solution for infrastructure events, AWS service integrations, and lightweight event routing but is not selected as the primary payments event backbone.
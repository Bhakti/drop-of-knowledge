# ADR-004: Messaging and Event Backbone Strategy for Corporate Payments Platform

## Status

Accepted

## Date

2026-10-29

## Authors

Enterprise Architecture Review Board

---

# Title

Adopt Amazon MSK, Amazon SQS, and Amazon EventBridge as Complementary Messaging Services for the Corporate Payments Platform

---

# Context

The Corporate Payments Platform supports:

- Domestic Payments
- Cross-Border Payments
- Bulk Payments
- Real-Time Payments
- Treasury Payments
- Liquidity Management
- Settlement Processing
- Regulatory Reporting

The platform must satisfy:

- High Availability
- Event Replay
- Auditability
- Exactly-Once Processing
- Asynchronous Workflows
- Operational Resilience
- Independent Service Scalability
- Cloud-Native Architecture

The architecture team evaluated:

1. Amazon MSK
2. Amazon SQS
3. Amazon EventBridge

A key finding was that these services solve different architectural problems and should not be treated as mutually exclusive alternatives.

---

# Decision

The Corporate Payments Platform will adopt a **multi-tier messaging architecture**:

| Service | Purpose |
|----------|----------|
| Amazon MSK | Strategic business event backbone |
| Amazon SQS | Asynchronous task processing and retries |
| Amazon EventBridge | AWS integration and operational events |

Each service will be used according to its strengths.

---

# Architecture Overview

```text
                Payment API

                      |
                      v

               Payment Service
                      |
                      v

              ==================
              Amazon MSK
              ==================

                      |
      -----------------------------------------
      |            |             |            |
      v            v             v            v

   Fraud Svc   AML Svc    Ledger Svc   Reporting Svc

                      |
                      v

               Settlement Service

                      |
        --------------------------------
        |              |              |
        v              v              v

      SQS           SQS           SQS
    Queue         Queue         Queue

     Email         PDF          Archive
     Jobs       Generation      Jobs


                      |

     ===================================
            Amazon EventBridge
     ===================================

              AWS Events
              Monitoring
              Operations
              Notifications
              SaaS Integrations
```

---

# Decision Drivers

| Driver | Importance |
|----------|------------|
| Payment Reliability | Critical |
| Auditability | Critical |
| Event Replay | Critical |
| Operational Simplicity | High |
| Cost Optimization | High |
| Scalability | High |
| Regulatory Compliance | Critical |
| Service Decoupling | High |

---

# Service Responsibilities

## Amazon MSK

### Purpose

Strategic event backbone for business events.

### Typical Events

```text
Payment Initiated
Payment Approved
Fraud Evaluated
AML Cleared
Payment Settled
Ledger Posted
```

### Why MSK

- Event replay
- Long retention
- Streaming analytics
- Consumer groups
- Event sourcing support
- Ordered processing

### Retention

```text
Days to Years
```

### Consumer Model

```text
One Producer

Multiple Independent Consumers
```

Example:

```text
Payment Topic

Fraud Service
AML Service
Ledger Service
Analytics Service
Reporting Service
```

---

## Amazon SQS

### Purpose

Work queue and asynchronous task processing.

### Typical Workloads

```text
Email Notifications
Statement Generation
PDF Creation
Document Archiving
Batch Processing
Retry Processing
```

### Why SQS

- Simplicity
- Durability
- Built-in retries
- Dead Letter Queues
- Low operational effort

### Pattern

```text
Producer
   ↓
Queue
   ↓
Worker
```

### Characteristics

- Point-to-point messaging
- At-least-once delivery
- Excellent for background jobs

---

## Amazon EventBridge

### Purpose

Event routing and AWS ecosystem integration.

### Typical Events

```text
Infrastructure Events
CloudWatch Events
Security Events
Platform Notifications
SaaS Integrations
```

### Why EventBridge

- Fully managed
- Lightweight
- Native AWS integration
- Event routing and filtering

### Pattern

```text
Publish
    ↓
Route
    ↓
Target Systems
```

---

# Cost Comparison

| Area | MSK | SQS | EventBridge |
|--------|-----|-----|------------|
| Entry Cost | High | Low | Low |
| Operational Cost | Medium-High | Very Low | Very Low |
| Scaling Cost | Medium | Low | Low |
| Infrastructure Overhead | Medium | Minimal | Minimal |
| Idle Cost | Continuous | Near Zero | Near Zero |
| TCO for Enterprise Streaming | Best | Moderate | High at scale |

---

# Operational Comparison

| Area | MSK | SQS | EventBridge |
|--------|-----|-----|------------|
| Operational Complexity | High | Low | Very Low |
| Capacity Planning | Required | None | None |
| Broker Management | Required | None | None |
| Monitoring Complexity | Medium-High | Low | Low |
| Skill Requirements | Kafka Expertise | AWS Knowledge | AWS Knowledge |
| Replay Support | Excellent | Limited | Limited |
| Audit Support | Excellent | Moderate | Moderate |

---

# Technology Selection Matrix

| Requirement | Recommended Service |
|------------|----------------------|
| Payment Event Backbone | MSK |
| Fraud Processing Events | MSK |
| AML Event Streaming | MSK |
| Ledger Events | MSK |
| Event Replay | MSK |
| Event Sourcing | MSK |
| Statement Generation | SQS |
| Notification Delivery | SQS |
| Retry Processing | SQS |
| Dead Letter Handling | SQS |
| AWS Service Events | EventBridge |
| CloudWatch Integration | EventBridge |
| Security Automation | EventBridge |
| SaaS Integration | EventBridge |

---

# Alternatives Considered

## Option 1: SQS Only

### Advantages

- Lowest complexity
- Low cost

### Disadvantages

- No event replay
- Poor multi-consumer support
- Limited audit capabilities

### Decision

Rejected.

Not suitable as enterprise payment event backbone.

---

## Option 2: EventBridge Only

### Advantages

- Fully managed
- AWS-native

### Disadvantages

- Not an event store
- Limited replay
- Limited retention

### Decision

Rejected.

Best suited for event routing rather than payment processing.

---

## Option 3: MSK Only

### Advantages

- Powerful streaming platform

### Disadvantages

- Overkill for background jobs
- Increased operational costs

### Decision

Rejected.

Using Kafka for simple task queues creates unnecessary complexity.

---

# Consequences

## Positive

### Right Tool for the Right Job

Each messaging requirement uses the most suitable AWS service.

### Lower Total Cost

Avoids using Kafka where simple queues suffice.

### Improved Resilience

Failure domains are isolated.

### Better Scalability

Streaming and task processing scale independently.

### Future-Proof Architecture

Supports:

- Event Sourcing
- CQRS
- Real-Time Analytics
- AI-driven Fraud Detection

---

## Negative

### More Components

Three messaging technologies require governance.

### Platform Standards Needed

Naming conventions, monitoring, and security controls must be standardized.

---

# Architecture Principles

1. Business events are published to MSK.
2. Long-term event retention resides in MSK.
3. Background processing uses SQS.
4. Failed asynchronous jobs use DLQs.
5. AWS and infrastructure events use EventBridge.
6. Consumers must be idempotent.
7. Observability must span all messaging platforms.
8. Payment processing must support replay and audit requirements.

---

# Final Decision

The Corporate Payments Platform will adopt a hybrid messaging architecture:

- **Amazon MSK** for payment and business event streaming.
- **Amazon SQS** for asynchronous work queues, retries, and background processing.
- **Amazon EventBridge** for AWS-native integrations and operational event routing.

This approach provides the optimal balance of reliability, auditability, operational simplicity, scalability, and cost efficiency while supporting the long-term modernization strategy of the payments platform.
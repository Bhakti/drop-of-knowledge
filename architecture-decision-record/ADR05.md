# ADR-005: Disaster Recovery Strategy - Active-Passive vs Active-Active

## Status

Accepted

## Date

2026-10-29

## Authors

Lead Solution Architect

---

# Title

Adopt Active-Passive Disaster Recovery Strategy Instead of Active-Active for the Corporate Payments Platform

---

# Context

The Corporate Payments Platform is a business-critical system supporting:

- Domestic Payments
- Cross-Border Payments
- High-Value Payments
- Bulk Payments
- Treasury Payments
- Liquidity Operations

The platform must satisfy:

- High Availability (99.99%)
- Low Recovery Point Objective (RPO)
- Low Recovery Time Objective (RTO)
- Regulatory Compliance
- Cost Optimization
- Operational Simplicity

The architecture team evaluated two disaster recovery patterns:

1. Active-Passive
2. Active-Active

---

# Decision

The platform will adopt an **Active-Passive Multi-Region Disaster Recovery Architecture**.

The secondary region will remain on standby and will assume production workloads only during disaster recovery events or planned failover exercises.

---

# Architecture Overview

## Selected: Active-Passive

```text
                Users
                  |
                  v

         +------------------+
         | Route53 / GSLB   |
         +--------+---------+
                  |
                  v

    =================================
    Primary Region (Active)
    =================================

    EKS / ECS
    Aurora
    MSK

                  |
          Continuous Replication
                  |
                  v

    =================================
    Secondary Region (Passive)
    =================================

    EKS Standby
    Aurora Replica
    MSK Replica
```

---

# Alternative Considered

## Active-Active

```text
                Users
                   |
        -------------------
        |                 |
        v                 v

    Region A         Region B

    Active           Active
    Serving          Serving
    Traffic          Traffic
```

---

# Decision Drivers

| Driver | Importance |
|----------|------------|
| Payment Integrity | Critical |
| Operational Simplicity | High |
| Cost Efficiency | High |
| Regulatory Compliance | Critical |
| Multi-Region Availability | High |
| Zero Data Loss | Critical |
| Business Continuity | Critical |
| Traffic Distribution | Medium |

---

# Option 1: Active-Passive

## Advantages

### Simpler Architecture

Only one region actively processes payments.

Benefits:

- Single source of truth
- Simplified reconciliation
- Easier troubleshooting
- Reduced failure scenarios

---

### Lower Cost

Secondary region remains largely idle.

Example:

```text
Region A

100% Production Capacity

Region B

Minimal Standby Capacity
```

Result:

```text
Lower Infrastructure Cost
```

---

### Easier Regulatory Compliance

Payment processing remains localized.

Benefits:

- Simpler audit trails
- Simpler transaction tracking
- Reduced data consistency concerns

---

### Reduced Data Complexity

No active multi-region writes.

Avoids:

- Split-brain scenarios
- Multi-master conflicts
- Duplicate settlement risks

---

### Better Operational Control

Failover is deliberate and controlled.

Example:

```text
Primary Failure
        ↓
DR Validation
        ↓
Failover
        ↓
Business Confirmation
```

---

## Disadvantages

### Higher RTO

Failover takes time.

Typical target:

```text
RTO < 15 Minutes
```

---

### Idle Infrastructure

Standby resources may remain underutilized.

---

# Option 2: Active-Active

## Advantages

### Near-Zero RTO

Traffic automatically shifts between regions.

Example:

```text
Region A Failure
       ↓
Region B Continues
```

---

### Capacity Utilization

Both regions process production traffic.

---

### Geographic Performance

Users can connect to the nearest region.

---

## Disadvantages

### Significant Complexity

Requires:

- Global routing
- Distributed data management
- Conflict resolution
- Traffic balancing

---

### Data Consistency Challenges

Example:

```text
Customer Update
     ↓
Region A

Customer Update
     ↓
Region B
```

Conflict resolution becomes necessary.

---

### Payment Integrity Risks

Active-Active financial systems must handle:

- Duplicate requests
- Network partitions
- Event ordering challenges
- Reconciliation complexities

---

### Higher Operating Costs

Both regions operate at production scale.

```text
100% Capacity
+
100% Capacity
```

---

# Cost Comparison

| Area | Active-Passive | Active-Active |
|--------|---------------|---------------|
| Infrastructure Cost | Lower | Highest |
| Operational Cost | Lower | Higher |
| Monitoring Complexity | Low | High |
| Data Management Complexity | Low | High |
| Network Cost | Lower | Higher |
| Runbook Complexity | Medium | High |

---

# Operations Comparison

| Area | Active-Passive | Active-Active |
|--------|---------------|---------------|
| Production Regions | 1 | 2 |
| Failover Process | Controlled | Automatic |
| Operational Overhead | Moderate | High |
| Incident Complexity | Lower | Higher |
| Support Effort | Lower | Higher |
| Disaster Testing | Easier | More Complex |

---

# AWS Implementation

## Active-Passive

### Primary Region

```text
Amazon EKS
Aurora PostgreSQL
Amazon MSK
S3
```

### Secondary Region

```text
Aurora Global Database
MSK Replication
EKS Warm Standby
```

### Routing

```text
Amazon Route53
Health Checks
Failover Routing
```

### Disaster Recovery

```text
Route53
Aurora Global Database
AWS Backup
Elastic Disaster Recovery
```

---

# Recovery Objectives

| Metric | Target |
|----------|---------|
| RTO | ≤ 15 Minutes |
| RPO | ≤ 1 Minute |
| Availability | 99.99% |
| Data Loss | Near Zero |

---

# When Active-Active Would Be Preferred

The architecture should be reconsidered if:

### Ultra-Low Recovery Objectives

```text
RTO Near Zero
```

is mandatory.

---

### Global User Base

Large-scale global workloads where latency is a critical factor.

---

### Massive Transaction Scale

```text
10,000+ TPS
```

across multiple continents.

---

### Proven Multi-Region Data Strategy

Including:

- Conflict resolution
- Global ledger design
- Regional sovereignty controls

---

# Architecture Principles

1. Payments must have a single authoritative processing region.
2. Financial reconciliation must remain deterministic.
3. Disaster recovery must be regularly tested.
4. Failover must be automated but governed.
5. Recovery must preserve payment integrity.
6. Operational simplicity is preferred over unnecessary complexity.

---

# Consequences

## Positive

- Lower operational complexity.
- Lower infrastructure cost.
- Simpler payment reconciliation.
- Easier compliance and auditability.
- Reduced risk of duplicate payment processing.

## Negative

- Slightly longer recovery times.
- Standby infrastructure cost.
- Regional failover procedures required.

---

# Final Decision

The Corporate Payments Platform will adopt an **Active-Passive Disaster Recovery Strategy** using AWS Multi-Region deployment capabilities.

The architecture prioritizes:

- Payment integrity
- Operational simplicity
- Regulatory compliance
- Cost efficiency

over the additional complexity introduced by an Active-Active architecture.

Active-Active may be reconsidered in the future if business requirements demand near-zero recovery times, global active traffic distribution, or significantly larger transaction volumes.
# Architecture Interview Playbook: Microservices, DDD, APIs, Resilience & Governance

A curated collection of senior Solution Architect and Principal Architect interview answers covering microservices, Domain-Driven Design (DDD), API design, distributed systems, resilience, governance, and enterprise architecture decision-making.

---

# How Do You Decide Between Microservices and a Monolith?

### Interview Answer

I start with business capabilities, domain boundaries, change frequency, scaling needs, team ownership, and operational complexity.

Microservices are useful when capabilities require independent deployment, scaling, or ownership. However, they introduce additional complexity including:

- Network latency
- Distributed failures
- Observability challenges
- Data consistency concerns
- Operational overhead

A modular monolith is often more appropriate when:

- The domain is cohesive
- Teams are relatively small
- Independent deployment provides limited business value
- Simplicity is preferred over flexibility

In banking, I favor clear domain boundaries and independently deployable services where justified, rather than decomposing every function into a separate service.

The decision should always consider operational maturity and total cost of ownership (TCO).

### Decision Matrix

| Factor | Modular Monolith | Microservices |
|----------|----------|----------|
| Team Size | Small to Medium | Large |
| Deployment Independence | Low Need | High Need |
| Operational Complexity | Low | High |
| Scalability Requirements | Moderate | High |
| Domain Complexity | Low to Medium | High |
| Release Cadence | Shared | Independent |

---

# How Do You Identify a Service Boundary?

### Interview Answer

I identify service boundaries using Domain-Driven Design (DDD) principles.

I start with business capabilities and bounded contexts, ensuring each service:

- Has a single reason to change
- Owns its data
- Maintains high cohesion
- Minimizes coupling
- Aligns with team ownership

I also evaluate:

- Transaction boundaries
- Communication patterns
- Data ownership
- Consistency requirements

Event Storming workshops with domain experts are often the most effective way to discover natural service boundaries.

---

## Core Principle

> A service should own a business capability, not a technical function.

### Good Examples

- Customer Service
- Payment Service
- Fraud Detection Service
- Loan Processing Service

### Poor Examples

- Database Service
- CRUD Service
- Shared Utility Service

---

## 1. Start with Business Capabilities

Ask:

> "What business problem does this service solve independently?"

### Banking Example

| Business Capability | Service |
|--------------------|----------|
| Customer Onboarding | Customer Service |
| KYC Verification | KYC Service |
| Account Management | Account Service |
| Loan Origination | Loan Service |
| Payments | Payment Service |

If a capability can be explained to a business stakeholder without technical details, it is often a strong service candidate.

---

## 2. Look for High Cohesion

Everything within a service should change for similar reasons.

### Example

Customer Service:

- Customer Profile
- Address
- Contact Details
- Preferences

These usually evolve together, indicating strong cohesion.

Combining Customer and Payment functionality violates cohesion:

| Domain | Reason for Change |
|----------|----------|
| Customer | Profile Rules |
| Payment | Payment Regulations |

Different reasons to change suggest separate services.

---

## 3. Minimize Cross-Service Communication

A common warning sign:

> Two services constantly invoke each other synchronously.

Ask:

> "Can the use case complete with minimal network calls?"

High communication frequency often indicates poor boundaries.

---

## 4. Apply Domain-Driven Design (DDD)

DDD introduces **Bounded Contexts**.

Each bounded context is a potential microservice boundary.

### E-Commerce Example

- Customer Context
- Order Context
- Inventory Context
- Payment Context
- Shipping Context

Each context:

- Owns its rules
- Owns its data
- Uses its own language

---

## 5. Data Ownership Rule

One service should own one set of data.

### Example

Customer Service owns:

- Customer
- Address
- Contact Information

Other services consume the data but do not update it.

Benefits:

- Reduced coupling
- Clear ownership
- Better autonomy

---

## 6. Identify Transaction Boundaries

Ask:

> "Which operations require strong consistency?"

### Same Service

Customer Creation:

- Create Customer
- Create Address
- Create Contact

Must succeed together.

### Separate Services

Customer Creation + Welcome Email

Can be eventually consistent.

---

## 7. Conway's Law Check

> Systems tend to mirror organizational structure.

If the organization contains:

- Customer Team
- Payments Team
- Fraud Team

Then corresponding services are usually natural boundaries.

---

## 8. Reason-to-Change Test

Ask:

> Why would this service change?

| Service | Reason |
|----------|----------|
| Customer | Customer Rules |
| Payment | Gateway Changes |
| Fraud | Detection Logic |
| Notification | Communication Channels |

Different reasons to change indicate separate services.

---

## 9. Event Storming (Recommended)

Gather business experts and identify domain events.

### Example Events

- Customer Registered
- Customer Updated
- KYC Completed
- Account Opened
- Loan Applied
- Payment Authorized

Cluster related events.

Resulting clusters frequently reveal service boundaries.

---

## 10. Common Anti-Patterns

### Nano Services

Avoid overly granular services.

Examples:

- Address Service
- Email Service
- Phone Number Service

### Distributed Monolith

Services appear independent but require constant synchronous communication.

### Shared Database

Multiple services updating the same tables.

Not true microservices.

---

# What Is a Bounded Context in DDD?

### Interview Answer

A bounded context is a logical boundary within which a domain model has a consistent meaning and language.

It separates parts of the domain that have different:

- Business rules
- Terminology
- Data ownership
- Responsibilities

### Banking Example

The term **Customer** may be represented differently in:

- Onboarding
- Lending
- Marketing

Bounded contexts reduce coupling and often become the foundation for microservice boundaries.

---

# How Do You Avoid a Distributed Monolith?

### Interview Answer

To avoid a distributed monolith:

- Ensure each service owns its data
- Avoid shared databases
- Reduce synchronous dependencies
- Adopt event-driven patterns where appropriate
- Design for eventual consistency
- Enable independent deployment

A useful warning sign is:

> If services must always deploy together, the boundaries are probably incorrect.

---

# How Do You Manage API Versioning and Backward Compatibility?

### Interview Answer

I prefer additive, backward-compatible changes whenever possible.

Examples:

- Add optional fields
- Add new endpoints
- Extend response payloads

For breaking changes:

- Introduce a new version (v1 → v2)
- Support both versions during migration
- Publish deprecation timelines

### Best Practices

- OpenAPI / Swagger Contracts
- Consumer-Driven Contract Testing (Pact)
- API Usage Monitoring
- Migration Guides
- Version Governance

---

# REST vs Event-Driven Architecture

### Interview Answer

I use REST when the caller needs an immediate response.

Examples:

- Validation
- Eligibility checks
- Real-time decisions

I use Event-Driven Architecture when consumers can react asynchronously.

Examples:

- Notifications
- Workflow progression
- Downstream integrations

### Comparison

| Concern | REST (Synchronous) | Events (Asynchronous) |
|----------|----------|----------|
| Response | Immediate | Delayed |
| Coupling | Higher | Lower |
| Failures | Retry / Circuit Breaker | Replay / DLQ |
| Consistency | Immediate | Eventual |
| Best For | Queries & Decisions | Workflows & Notifications |

---

# How Do You Ensure API Security in Banking?

### Interview Answer

API security starts with strong identity and access management.

### Key Controls

- OAuth 2.0
- OpenID Connect
- MFA
- JWT Tokens
- TLS 1.2+
- Mutual TLS (mTLS)
- API Gateway
- WAF
- DDoS Protection
- RBAC / ABAC
- Secret Management
- Audit Logging
- SIEM Monitoring

### Compliance Alignment

- OWASP API Security Top 10
- PCI-DSS
- Banking Regulations

### Core Principle

> Every API request must be authenticated, authorized, encrypted, monitored, and auditable.

---

# How Do You Design for High Availability and Disaster Recovery?

### Interview Answer

I begin by understanding:

- Business criticality
- Availability requirements
- Recovery objectives

Then identify single points of failure across:

- Applications
- Infrastructure
- Databases
- Networks
- Third-party dependencies

### Common Techniques

- Multi-AZ Deployments
- Replication
- Load Balancing
- Health Checks
- Controlled Failover
- Automated Recovery
- Regular DR Testing

### Important Definitions

#### RTO

Recovery Time Objective

How quickly the service must be restored.

#### RPO

Recovery Point Objective

Maximum acceptable data loss.

#### Active-Active

Multiple sites serve traffic simultaneously.

#### Active-Passive

Standby site activates during failure.

---

# Orchestration vs Choreography

### Interview Answer

### Orchestration

A central coordinator manages workflow execution.

Examples:

- Customer onboarding
- Loan approval workflows
- Human approval processes

### Choreography

Services react independently to events.

Examples:

- Notifications
- Analytics
- Downstream integrations

### Comparison

| Area | Orchestration | Choreography |
|--------|--------|--------|
| Control | Centralized | Distributed |
| Visibility | High | Lower |
| Coupling | Moderate | Low |
| Complexity | Easier to Govern | Easier to Scale |

---

# How Do You Handle Distributed Transactions?

### Interview Answer

I avoid assuming ACID transactions can span independently owned services.

Preferred approaches:

- Saga Pattern
- Compensating Transactions
- Transactional Outbox
- Idempotency Keys
- Reconciliation Processes

For financial transactions, distinguish between:

- Business Compensation
- True Financial Reversal

Some operations cannot simply be undone.

---

# How Would You Diagnose a Slow Onboarding Journey?

### Interview Answer

I first locate the bottleneck using evidence.

### Investigation Areas

- Distributed tracing
- API latency percentiles
- Application logs
- Database metrics
- Queue delays
- Third-party dependencies

### Common Causes

- Slow database queries
- Long synchronous call chains
- Pool exhaustion
- Large payloads
- Poor caching
- External SLA issues

Always validate improvements against:

- End-to-end latency
- Error rates
- Business SLAs

---

# How Do You Conduct Architecture Governance?

### Interview Answer

Architecture governance should enable delivery rather than become an approval barrier.

### Governance Activities

- Review requirements
- Validate NFRs
- Assess security controls
- Evaluate resilience
- Review integration patterns
- Document architecture decisions

### ADR Structure

- Context
- Options Considered
- Decision
- Rationale
- Risks
- Consequences

Where standards cannot be met:

- Document exceptions
- Define compensating controls
- Assign owners
- Obtain risk acceptance

---

# How Do You Balance Time-to-Market and Technical Debt?

### Interview Answer

I make trade-offs explicit.

I evaluate:

- Business deadlines
- Customer impact
- Security risks
- Regulatory obligations
- Cost of delay
- Future change costs

### Rule of Thumb

Accept:

- Temporary compromises
- Controlled debt
- Documented risks

Do Not Accept:

- Critical security gaps
- Compliance breaches
- Unrecoverable operational risks

Every accepted debt item should have:

- Owner
- Remediation Plan
- Target Resolution Date

---

# What Would You Do If Two Architects Disagreed?

### Interview Answer

I bring the conversation back to facts, requirements, and measurable criteria.

Decision factors:

- Security
- Resilience
- Scalability
- Cost
- Delivery Time
- Maintainability
- Strategic Alignment

If disagreement remains:

- Document alternatives
- Review trade-offs
- Escalate through governance forums
- Support the final decision

### Principle

> The objective is not to win the argument. The objective is to make the best decision for the organization.

---

# How Do You Measure the Success of Architecture?

### Interview Answer

Architecture should be measured through business outcomes and engineering metrics.

### Business Metrics

- Journey Completion Rate
- Customer Abandonment Rate
- Time to Open Account
- Customer Satisfaction

### Engineering Metrics

- API Latency
- Availability
- Error Rates
- Lead Time for Change
- Deployment Frequency
- Production Incidents

### Operational Metrics

- MTTR
- Recovery Success Rate
- Platform Cost
- Resource Utilization

### Core Principle

> Architecture is successful when it enables the business to deliver valuable change safely, reliably, and repeatedly.

---

# A fraud-check provider is unavailable. What would you do?


### Interview Answer


I would first determine whether the fraud check is mandatory for the product and customer risk profile. I would not automatically bypass a control to preserve journey completion.

I would apply bounded timeouts and retries, isolate the dependency using a circuit breaker, and preserve the application state so the customer does not have to start again. If the business permits it, I would route the application into a controlled pending or manual-review state.

I would make sure the failure is visible through monitoring and operational alerts, with clear customer messaging and an auditable record of the decision. Once the provider recovers, the application can resume through a controlled, idempotent process.

Any fallback must be explicitly approved by the appropriate business and risk owners.

---

# How would you modernise a legacy onboarding platform without a risky big-bang migration?



### Interview Answer

I would begin with dependency mapping, capability decomposition, business criticality and an assessment of the existing platform's risks.

I would define a target state and migration roadmap, then prioritise capabilities based on business value, technical risk and dependency readiness. The Strangler pattern may allow new capabilities to be introduced incrementally while existing functionality continues to operate.

I would use clear API contracts, data ownership boundaries, coexistence patterns, reconciliation and progressive cutover. Each migration stage would have measurable exit criteria, monitoring, rollback or recovery plans and business sign-off.

I would avoid moving legacy complexity into a new platform without improving the underlying domain boundaries and operational model.

---


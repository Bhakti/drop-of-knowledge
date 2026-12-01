# Resilience, Security, and Observability

> **Drop My Knowledge | Architecture Series 05**
>
> A service is not production-ready because it works on the happy path. It is production-ready when its failures are controlled, visible, and recoverable.

## 1. Resilience starts with failure assumptions

In a distributed system, dependencies can be slow, unavailable, overloaded, or inconsistent. Networks can fail, messages can be duplicated, and deployments can introduce defects.

A resilient architecture does not assume failures can be eliminated. It defines how the system detects, contains, responds to, and recovers from them.

Start by identifying business-critical journeys, availability objectives, acceptable degradation, recovery objectives, and dependencies.

## 2. Core resilience patterns

### Timeouts

Every network request should have an appropriate timeout. A timeout should reflect the business operation and end-to-end latency budget rather than an arbitrary global value.

### Retries with backoff and jitter

Retry transient failures only when the operation is safe to retry. Use bounded attempts, exponential backoff, and jitter to reduce synchronized retry spikes.

Avoid retries at multiple layers without an overall budget; they can multiply traffic during an outage.

### Circuit breakers

A circuit breaker can stop calls to a dependency that is repeatedly failing, allowing recovery and avoiding wasted resources. Define when it opens, how recovery is tested, and what the caller does while it is open.

### Bulkheads and concurrency limits

Limit the resources one dependency or workload can consume. Separate execution pools or apply concurrency controls so one slow integration does not exhaust all capacity.

### Rate limiting and load shedding

Protect critical services from overload and prioritize essential work where appropriate. Degradation behavior must be explicit and must not silently violate business or regulatory obligations.

### Graceful degradation

Where the business permits it, provide a reduced but useful experience. For example, an optional recommendation feature might be unavailable while the core application status remains accessible. Do not degrade a mandatory fraud or regulatory control without an approved business and risk decision.

## 3. Reliability is an end-to-end property

If a customer journey depends on several services, its reliability is influenced by all critical dependencies and their interactions. Independent service uptime figures do not automatically guarantee end-to-end availability.

Map critical paths, measure user-visible outcomes, identify single points of failure, and test failure scenarios. Avoid simplistic availability calculations unless independence assumptions are justified.

## 4. Security architecture

### Identity and authorization

Authenticate users and services, then authorize each action using the appropriate identity, permissions, and business context. Use least privilege and avoid relying on network location alone as a trust signal.

### Service-to-service security

Use secure communication, managed service identities, and appropriate credential or certificate rotation. Protect administrative and control-plane interfaces as carefully as public APIs.

### Data protection

Classify data, minimize collection and propagation, encrypt where required, and control access to logs, traces, events, and backups. Observability data can itself contain sensitive information.

### API protection

Validate input, apply rate limits, control payload sizes, and define safe error responses. Avoid returning stack traces, internal identifiers, or sensitive business details to untrusted callers.

### Supply-chain and configuration security

Manage dependencies, container images, infrastructure definitions, secrets, and deployment permissions through controlled processes. Scan and patch according to risk and policy.

### Auditability

Record security-relevant and regulated business decisions with suitable integrity, access control, retention, and traceability. Application logs are not automatically a compliant audit trail.

## 5. Observability: logs, metrics, and traces

### Logs

Logs capture discrete events. Prefer structured fields, consistent severity, correlation identifiers, and redaction of sensitive values.

### Metrics

Metrics show aggregate behavior over time. Useful examples include request rate, error rate, latency percentiles, queue depth, retry volume, and business completion rates.

Avoid high-cardinality metric labels such as raw customer IDs.

### Distributed traces

Traces show the path of a request across services and dependencies. They help identify latency bottlenecks and failure propagation.

Tracing should be instrumented consistently, with sampling designed around operational needs and privacy constraints.

## 6. SLOs and error budgets

A Service Level Indicator (SLI) is a measured aspect of service behavior, such as successful request rate or latency.

A Service Level Objective (SLO) is a target for an SLI over a defined period. An error budget represents the tolerated unreliability implied by that target.

Example: a hypothetical service might target 99.9% successful eligible requests over a rolling 30-day period. The exact target must be based on business needs, architecture, and cost—not copied as a universal standard.

Use SLOs to guide engineering priorities, release decisions, and reliability investment.

## 7. Failure scenario walkthrough

**Scenario:** The identity-verification provider becomes slow during peak onboarding.

A mature design should answer:

1. How quickly is the latency increase detected?
2. What timeout and concurrency limits protect the onboarding platform?
3. Are retries safe, bounded, and coordinated?
4. Is the application placed into a clear pending state?
5. Can customers safely resume without duplicate verification requests?
6. Are operators alerted with useful traces and business impact?
7. How are queued or failed applications reconciled after recovery?
8. Are the recovery steps documented and tested?

This is the difference between adding a circuit breaker and designing a resilient business journey.

## 8. Testing resilience and security

- Unit and contract tests for expected and invalid behavior.
- Integration tests for dependency failures and schema compatibility.
- Load and stress tests for latency, throughput, and resource limits.
- Fault-injection tests where appropriate and safely controlled.
- Recovery exercises for queues, databases, and external dependencies.
- Security testing and threat modeling.
- Deployment and rollback tests.
- Operational game days with clear scope and stop conditions.

Testing must be proportional to risk and conducted in controlled environments.

## 9. Architecture review checklist

- [ ] Critical user journeys and availability objectives are documented.
- [ ] Timeouts, retry budgets, and concurrency limits are explicit.
- [ ] Circuit breakers and load shedding are used where appropriate.
- [ ] Failure and degraded-mode behavior are agreed with business owners.
- [ ] Identity, authorization, secrets, and service communication are secured.
- [ ] Sensitive data is controlled in logs, traces, and events.
- [ ] SLIs, SLOs, alerts, and ownership are defined.
- [ ] Distributed tracing and correlation are implemented.
- [ ] Recovery and reconciliation procedures are tested.
- [ ] Security, load, and failure testing are planned.

## 10. Key takeaways

Resilience, security, and observability are foundational architectural qualities, not optional operational add-ons. They must be designed across the full customer journey and validated under realistic failure conditions.

**Design for partial failure, make business impact observable, and ensure every critical failure has a controlled recovery path.**

## Further reading

- [Google SRE — Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
- [Microsoft — Resiliency in microservices](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/implement-resilient-applications/)
- [OWASP — API Security](https://owasp.org/www-project-api-security/)

## Next in the series

**Production-Ready Microservices and Evolution: From Deployment Automation to Platform Governance.**

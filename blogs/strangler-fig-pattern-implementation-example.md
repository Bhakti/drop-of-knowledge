---
layout: default
title: "Explain the Strangler Fig Pattern with a Practical Implementation Example"
description: "A practical guide to the Strangler Fig pattern, showing how to incrementally extract a Customer Profile capability from a legacy Java banking monolith into a Spring Boot service on AWS."
permalink: /blogs/strangler-fig-pattern-implementation-example/
date: 2026-12-09
primary_pillar: ai-system-design
latest_pillar: "AI & Cloud-Native System Architecture"
pillars:
  - ai-system-design
---

<article class="page-shell">
  <p class="eyebrow">03 / AI &amp; CLOUD-NATIVE SYSTEM ARCHITECTURE</p>
  <h1 class="page-title">The Strangler Fig Pattern: From Legacy Monolith to Modern Services<span>.</span></h1>
  <p class="page-lede">How do you modernise a business-critical application without stopping the business? The Strangler Fig pattern gives us a way to replace a legacy system gradually, one capability at a time.</p>

  <p>Imagine a banking application that has been running successfully for fifteen years. It handles customer profiles, account opening, account servicing, statements and several other capabilities. It is dependable, but every change takes longer than it should. A small enhancement can require a full application release, regression testing across unrelated modules and coordination between multiple teams.</p>
  <p>Replacing the entire application sounds attractive—until we consider the business risk, undocumented rules, data dependencies and years of behaviour that must be preserved.</p>
  <p>This is where the <strong>Strangler Fig pattern</strong> becomes useful. Instead of replacing the monolith in one large programme, we gradually move selected capabilities to new services. Traffic is directed to the new implementation when it is ready, while the rest of the application continues to run.</p>

  <h2>1. What is the Strangler Fig pattern?</h2>
  <p>The Strangler Fig pattern is an incremental modernisation approach. A new system is built around an existing system and gradually takes over its responsibilities. As more capabilities move to the new system, the legacy application becomes smaller. Eventually, when all required capabilities have been migrated and validated, the old system can be retired.</p>
  <p>The name comes from a strangler fig tree. The plant grows around an existing tree, gradually developing its own structure. In software, the new services grow around the legacy application until they can take over its responsibilities.</p>

  <pre>
                 START                              OVER TIME

Channels         Channels                           Channels
    |                |                                  |
    v                v                                  v
Routing layer    Routing layer                     Routing layer
    |                |                                  |
    v                +----------+                       |
Legacy monolith    +----------+ |                       |
(all capabilities) |          | |                       |
                   v          v v                       v
                 Legacy     New service              New services
                 monolith   (one capability)         (more capabilities)
  </pre>

  <p>The important idea is not simply to create microservices. It is to establish a controlled path for moving business capability and customer traffic from the old implementation to the new one.</p>

  <h2>2. Why and when should we use it?</h2>
  <p>Use the pattern when the existing application still provides business value but parts of it need to evolve independently. It is particularly useful when a full rewrite would introduce unacceptable delivery or operational risk.</p>
  <ul>
    <li><strong>Reduce change risk:</strong> replace a small, well-understood capability instead of changing the entire application.</li>
    <li><strong>Deliver value earlier:</strong> release a new capability while other modules continue to run in the monolith.</li>
    <li><strong>Improve team ownership:</strong> give a team clear responsibility for a service and its lifecycle.</li>
    <li><strong>Modernise selectively:</strong> choose suitable technologies and deployment models for new capabilities without forcing an immediate rewrite of everything.</li>
    <li><strong>Learn before scaling:</strong> validate architecture, delivery practices, observability and operational readiness with one extraction before repeating the approach.</li>
  </ul>
  <p>It may not be the best choice when the legacy application is small and inexpensive to replace, when the business is already committed to a short and low-risk shutdown, or when the team cannot operate two implementations during transition. The pattern also does not fix unclear domain boundaries by itself.</p>

  <h2>3. Our implementation scenario: Customer Profile in a banking monolith</h2>
  <p>Consider a fictional bank with a Java Spring application. The application supports several capabilities:</p>
  <ul>
    <li>Customer Profile — personal details, contact information and communication preferences.</li>
    <li>Account Opening — application capture, eligibility and onboarding workflow.</li>
    <li>Account Servicing — customer account maintenance and servicing requests.</li>
    <li>Statements and Documents — statement generation and document retrieval.</li>
  </ul>
  <p>All capabilities are deployed together and use a shared relational database. We decide to extract Customer Profile first because it has a reasonably clear business boundary and can be separated without moving the bank's ledger or payment-posting logic.</p>
  <p>Our target is a Spring Boot Customer Profile service deployed on Amazon ECS with AWS Fargate, backed by an appropriately secured relational data store. The legacy application continues to handle the other capabilities.</p>

  <h2>4. Understand the current system before writing code</h2>
  <p>Do not begin by creating a new repository and copying a few Java classes. First understand what the capability actually does.</p>
  <ul>
    <li>Identify all screens, APIs, batch jobs and downstream systems that read or update customer profile data.</li>
    <li>Find business rules hidden in Java code, database triggers, stored procedures and scheduled jobs.</li>
    <li>Map the tables and fields used by Customer Profile and identify other modules that directly access them.</li>
    <li>Document security rules, consent, data classification, retention and audit requirements.</li>
    <li>Capture baseline latency, throughput, error rates and business outcomes.</li>
    <li>Agree which component is authoritative for each operation during every migration phase.</li>
  </ul>
  <p>This discovery is essential. If Account Opening or a nightly batch process updates the same customer tables directly, moving only the profile API will not create genuine service ownership.</p>

  <h2>5. Design the routing layer</h2>
  <p>The routing layer—sometimes called a façade, gateway or anti-corruption layer—sits between consumers and the implementations. It decides whether a request should go to the legacy application or the new service.</p>
  <pre>
Web / Mobile / Branch / Partner Channels
                  |
          API entry point
       (Amazon API Gateway)
                  |
       Customer capability route
                  |
          Routing decision
             /       \
            /         \
     Legacy Java     Customer Profile
       Monolith        Spring Boot
            |               |
      Existing data     New service data
  </pre>
  <p>For an HTTP API, the routing decision can be implemented at an API gateway, reverse proxy, application façade or an existing channel integration layer. Choose the location that fits the bank's platform, security controls and operational ownership. Avoid scattering migration flags across every consumer.</p>
  <p>Keep the external API contract stable where possible. Consumers should not need to know whether the request is served by the monolith or the new service.</p>

  <h2>6. Implement a simple routing façade in Java</h2>
  <p>The following simplified Spring Boot example illustrates the decision. In a real banking platform, routing would also include authentication, authorisation, schema validation, rate limits, timeouts, tracing and carefully managed configuration.</p>
  <pre><code>public interface CustomerProfileClient {
    CustomerProfile getProfile(String customerId);
}

@Service
public class CustomerProfileRouter {

    private final LegacyCustomerProfileClient legacyClient;
    private final NewCustomerProfileClient newClient;
    private final MigrationProperties migration;

    public CustomerProfileRouter(
            LegacyCustomerProfileClient legacyClient,
            NewCustomerProfileClient newClient,
            MigrationProperties migration) {
        this.legacyClient = legacyClient;
        this.newClient = newClient;
        this.migration = migration;
    }

    public CustomerProfile getProfile(String customerId) {
        if (migration.isCustomerProfileEnabled(customerId)) {
            return newClient.getProfile(customerId);
        }
        return legacyClient.getProfile(customerId);
    }
}</code></pre>
  <p><code>MigrationProperties</code> should be backed by controlled configuration or a feature-flag service. Do not hard-code customer identifiers or expose a public request parameter that lets a caller choose the backend.</p>
  <p>For a simple first release, the flag can route all traffic to the legacy implementation. After the new service is validated, the team can enable it for an internal test group, selected cohorts and eventually all eligible traffic.</p>

  <h2>7. Build the new Spring Boot service</h2>
  <p>The new service should own the Customer Profile business rules and expose a documented contract. For example, a read endpoint could look like this:</p>
  <pre><code>@RestController
@RequestMapping("/customers")
public class CustomerProfileController {

    private final CustomerProfileService profileService;

    public CustomerProfileController(CustomerProfileService profileService) {
        this.profileService = profileService;
    }

    @GetMapping("/{customerId}/profile")
    public ResponseEntity<CustomerProfileResponse> getProfile(
            @PathVariable String customerId) {
        return ResponseEntity.ok(profileService.getProfile(customerId));
    }
}</code></pre>
  <p>The service layer should enforce business rules and call its repository through a clearly defined persistence boundary. The API must not return database entities directly; use versioned request and response models, validate inputs and avoid exposing fields that the caller is not authorised to see.</p>
  <p>For updates, use explicit commands and ensure the service checks the caller's permissions and the customer's status. Record who changed what and when, while protecting sensitive values in logs.</p>

  <h2>8. The difficult part: data ownership and migration</h2>
  <p>Extracting Java code is often straightforward compared with separating data. If the monolith and new service both write to the same customer table indefinitely, the architecture remains coupled—even if two applications are deployed independently.</p>
  <p>A safer migration is staged:</p>
  <ol>
    <li><strong>Map the data:</strong> identify the tables, relationships, constraints, triggers and all consumers that read or write Customer Profile data.</li>
    <li><strong>Choose the source of truth:</strong> document which system owns reads and writes at each stage. There must be no ambiguity about which version is authoritative.</li>
    <li><strong>Backfill existing records:</strong> copy the required customer profile data into the new service's store. Preserve identifiers and relevant audit metadata.</li>
    <li><strong>Capture ongoing changes:</strong> use a controlled change-data-capture or event-based approach if changes can occur while the backfill runs. AWS Database Migration Service can support suitable database replication and CDC scenarios, but application semantics still need validation.</li>
    <li><strong>Validate:</strong> compare record counts and business-relevant fields, investigate mismatches and test edge cases. A matching row count alone does not prove correctness.</li>
    <li><strong>Move writes deliberately:</strong> switch the write authority using a controlled cutover. Avoid uncontrolled dual writes from two applications.</li>
    <li><strong>Move reads:</strong> route eligible reads to the new service after the data is sufficiently current and validated.</li>
    <li><strong>Retire old access:</strong> remove legacy writes and direct database access only after all consumers have migrated.</li>
  </ol>
  <p>Dual writes are especially risky: one write may succeed while the other fails. If temporary replication is required, use a defined mechanism with retries, idempotency, monitoring and reconciliation. Do not treat two independent database writes as one atomic transaction.</p>

  <h2>9. Progressive traffic migration</h2>
  <p>Once the new service is deployed and its data is ready, move traffic gradually. A possible rollout sequence is:</p>
  <ol>
    <li><strong>Internal validation:</strong> use test identities and controlled internal traffic to validate the new implementation.</li>
    <li><strong>Small cohort:</strong> route a limited, approved set of requests to the new service.</li>
    <li><strong>Expand gradually:</strong> increase the cohort only when technical and business metrics remain healthy.</li>
    <li><strong>Full cutover:</strong> route all eligible Customer Profile traffic to the new service after agreed acceptance criteria are met.</li>
    <li><strong>Decommission:</strong> remove the legacy capability and its unused data paths after a defined observation period and formal sign-off.</li>
  </ol>
  <p>Feature flags are useful for controlled routing, but they need ownership, auditability, expiry dates and a clear rollback procedure. A flag that nobody removes becomes another form of technical debt.</p>

  <h2>10. Test the new and old implementations safely</h2>
  <ul>
    <li><strong>Contract tests:</strong> verify that the new service honours the API contract expected by consumers.</li>
    <li><strong>Characterisation tests:</strong> capture important existing behaviour before replacing it, including awkward legacy edge cases that are still relied upon.</li>
    <li><strong>Integration tests:</strong> validate identity, database, messaging and downstream integrations.</li>
    <li><strong>Data reconciliation:</strong> compare results and state transitions between the old and new paths using controlled test data.</li>
    <li><strong>Performance tests:</strong> verify expected load, peak traffic, latency and dependency behaviour.</li>
    <li><strong>Security tests:</strong> verify authorisation, tenant/customer isolation, sensitive-data handling and audit events.</li>
    <li><strong>Resilience tests:</strong> simulate timeouts, dependency failures, throttling and service unavailability.</li>
  </ul>
  <p>Shadow traffic can help compare read behaviour by sending a safe copy of selected requests to the new implementation without using its response for the customer journey. Do not shadow production writes unless the design guarantees that they cannot create duplicate or unintended side effects.</p>

  <h2>11. Deploy and operate on AWS</h2>
  <p>For this example, the Customer Profile service is packaged as a container and deployed to Amazon ECS using AWS Fargate. One possible deployment view is:</p>
  <pre>
                    Customer channels
                           |
                    Amazon API Gateway
                           |
                 Routing / authorisation
                           |
                 Application Load Balancer
                           |
                  Amazon ECS on Fargate
                           |
                 Spring Boot profile service
                           |
                    Amazon RDS / Aurora
                           
     Supporting controls and services:
     IAM roles | KMS | Secrets Manager | AWS WAF
     CloudWatch | X-Ray / OpenTelemetry | CloudTrail
     CI/CD pipeline | Infrastructure as Code
  </pre>
  <p>This is an illustrative option, not a universal AWS blueprint. API Gateway, an Application Load Balancer or an existing enterprise gateway may be used depending on the organisation's ingress design. Select RDS or Aurora based on the relational data model, engine compatibility, availability and performance requirements.</p>
  <ul>
    <li>Run tasks across multiple Availability Zones where appropriate and configure health checks and autoscaling.</li>
    <li>Use task execution and task IAM roles with least-privilege permissions.</li>
    <li>Store secrets in AWS Secrets Manager and manage encryption keys with AWS KMS.</li>
    <li>Keep databases private and apply network segmentation and security groups.</li>
    <li>Use CloudWatch metrics, logs and alarms, with distributed tracing and correlation IDs across the gateway, monolith and service.</li>
    <li>Automate build, test, image scanning and deployment through the bank's approved CI/CD process.</li>
  </ul>

  <h2>12. Rollback and failure handling</h2>
  <p>A migration plan is incomplete without a rollback plan. Before each traffic increase, agree what signals trigger a stop and who can make the decision.</p>
  <ul>
    <li>Keep the legacy route available while the new service is being validated.</li>
    <li>Use timeouts and bounded retries; do not retry non-idempotent operations blindly.</li>
    <li>Monitor error rate, latency, saturation, dependency health and business outcomes.</li>
    <li>Define how to respond if the new service is unavailable or its data is behind.</li>
    <li>Preserve a safe route back only while data ownership and write history make that route consistent.</li>
    <li>For updates, establish how changes made after cutover will be reconciled before any rollback to the old writer.</li>
  </ul>
  <p>Switching traffic back is not always a safe rollback. If the new service has accepted writes that the monolith does not know about, sending requests back may lose or overwrite data. A rollback plan must cover both application routing and data consistency.</p>

  <h2>13. What should we measure?</h2>
  <p>Measure the outcome of the migration, not just the number of services created.</p>
  <ul>
    <li>Customer Profile API availability, latency and error rate.</li>
    <li>Customer-impacting failures and support incidents.</li>
    <li>Data replication lag, reconciliation mismatches and duplicate updates.</li>
    <li>Deployment frequency, lead time for change and change failure rate.</li>
    <li>Infrastructure and operational cost per meaningful business transaction.</li>
    <li>Number of remaining legacy consumers and direct database dependencies.</li>
    <li>Time required to make a change to Customer Profile without releasing the whole monolith.</li>
  </ul>

  <h2>14. Common mistakes to avoid</h2>
  <ul>
    <li><strong>Extracting by technical layer:</strong> moving all controllers or repositories into separate services does not create meaningful business boundaries.</li>
    <li><strong>Starting with the most critical domain:</strong> extracting ledger or payment posting first can create unnecessary risk. Learn with a capability whose dependencies are better understood.</li>
    <li><strong>Leaving shared database access untouched:</strong> this preserves hidden coupling and makes independent change difficult.</li>
    <li><strong>Creating a permanent routing maze:</strong> centralise routing decisions, document ownership and remove obsolete routes.</li>
    <li><strong>Ignoring operational ownership:</strong> a service needs monitoring, on-call support, runbooks, security controls and a team accountable for it.</li>
    <li><strong>Assuming rollback is just a routing switch:</strong> data changes after cutover may make switching back unsafe.</li>
    <li><strong>Moving everything because microservices are fashionable:</strong> retain capabilities in the monolith when the benefits of extraction do not justify the cost.</li>
  </ul>

  <h2>15. How I would explain it in an architecture interview</h2>
  <blockquote>
    <p>“I would use the Strangler Fig pattern to modernise the monolith incrementally rather than rewrite the whole banking application in one release. First, I would map the business capabilities, dependencies, data ownership and non-functional requirements. Then I would select a capability with a clear boundary—for example, Customer Profile—and build a new Spring Boot service around it.</p>
    <p>I would introduce a routing façade so consumers continue using a stable API while traffic can be directed to either the legacy module or the new service. I would backfill the required data, capture changes during migration, validate consistency and define one authoritative writer at each stage. After contract, integration, security and performance testing, I would shift traffic progressively using controlled feature flags.</p>
    <p>I would monitor both technical and business metrics and retain a rollback path that accounts for data changes, not just routing. Once the new service is proven and all consumers have moved, I would remove the old implementation and its database access. I would repeat this process for the next capability only when the business value justifies it.”</p>
  </blockquote>

  <h2>Conclusion: replace capabilities, not the whole world at once</h2>
  <p>The Strangler Fig pattern is a way to make modernisation manageable. It gives teams room to learn, deliver value and reduce risk while the existing application continues to support the business.</p>
  <p>The real work lies in choosing the right capability, understanding its dependencies, establishing data ownership, routing traffic safely and proving that the new implementation behaves correctly. Done well, the pattern creates a deliberate path from a tightly coupled legacy application to a platform that can evolve one business capability at a time.</p>
  <blockquote><strong>Do not modernise everything at once. Make each replacement small enough to control—and valuable enough to matter.</strong></blockquote>

  <h2>Further reading</h2>
  <ul>
    <li><a href="https://docs.aws.amazon.com/prescriptive-guidance/latest/strangler-fig-pattern/introduction.html">AWS Prescriptive Guidance — Strangler Fig Pattern</a></li>
    <li><a href="https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-introduction/welcome.html">AWS Prescriptive Guidance — Modernization</a></li>
    <li><a href="https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html">AWS Database Migration Service documentation</a></li>
    <li><a href="https://docs.aws.amazon.com/AmazonECS/latest/developerguide/Welcome.html">Amazon ECS documentation</a></li>
  </ul>

  <p class="eyebrow">ALSO EXPLORE</p>
  <p><a href="{{ '/blogs/modernising-legacy-java-monolith-on-aws/' | relative_url }}">How Would You Modernise a Legacy Java Monolithic Application on AWS?</a> · <a href="{{ '/blogs/when-to-choose-microservices-over-modular-monolith/' | relative_url }}">When Would You Choose Microservices Over a Modular Monolith?</a></p>
  <p><a class="text-link" href="{{ '/blogs/' | relative_url }}">← Back to all blogs</a></p>
</article>

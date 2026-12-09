---
layout: default
title: "Event-Driven Architecture in Practice: How to Design and Implement Reliable Event-Driven Systems"
description: "A practical guide to implementing event-driven architecture, from event modelling and broker selection to transactional outbox, idempotent consumers, retries, ordering, security and observability, with a digital-banking example."
permalink: /blogs/event-driven-architecture-in-practice/
date: 2026-12-09
latest_pillar: "AI & Cloud-Native System Architecture"
primary_pillar: "ai-system-design"
pillars:
  - ai-system-design
---

<article class="page-shell">
  <p class="eyebrow">03 / AI &amp; CLOUD-NATIVE SYSTEM ARCHITECTURE</p>
  <h1 class="page-title">Event-Driven Architecture in Practice: How to Design and Implement Reliable Event-Driven Systems<span>.</span></h1>
  <p class="page-lede">Event-driven architecture helps independent parts of a system react to business changes without being tightly connected. But publishing a message is the easy part. The real engineering challenge is making events reliable, meaningful, secure and observable across a distributed system.</p>

  <p>Imagine a customer opening a bank account through a mobile application. Once the account is created, several things need to happen: the customer should receive a confirmation, the account should become visible in digital banking, an onboarding case may need to be updated, and analytics may need to record the milestone.</p>

  <p>A tightly coupled implementation might make the account service call each of these systems one after another. If the notification provider is slow or unavailable, should account creation fail? Should every downstream team release in step with the account team?</p>

  <p>Event-driven architecture offers another approach. The account service records the business outcome and publishes an event such as <code>AccountOpened</code>. Interested systems consume that event independently and perform their own work.</p>

  <h2>1. What is event-driven architecture?</h2>
  <p>Event-driven architecture (EDA) is an architectural style in which components communicate by producing and consuming events. An event is a record that something meaningful has happened in the business or in the system.</p>
  <p>For example, <code>CustomerRegistered</code>, <code>PaymentInitiated</code>, <code>PaymentSettled</code> and <code>AccountOpened</code> describe facts that have already occurred. An event is not simply a command asking another service to do something.</p>
  <p>The producer does not need to know every consumer. It publishes an event to a messaging or event-broker platform. The broker routes or stores it, and one or more consumers process it.</p>

  <pre>
+-------------------+       +----------------------+
| Account Service   | ----> | Event Broker         |
| Event Producer    |       |                      |
+-------------------+       +----------+-----------+
                                       |
                    +------------------+------------------+
                    |                  |                  |
                    v                  v                  v
             +-------------+    +-------------+    +-------------+
             | Notification|    | Digital     |    | Analytics   |
             | Consumer    |    | Banking     |    | Consumer    |
             +-------------+    +-------------+    +-------------+

       Producer publishes a fact; consumers react independently.
  </pre>

  <p>This separation reduces direct dependencies and allows consumers to scale, deploy and evolve independently. It does not remove dependencies altogether: consumers still depend on event meaning, schema compatibility, delivery guarantees and the availability of the broker.</p>

  <h2>2. Understand the core building blocks</h2>
  <h3>Event producer</h3>
  <p>A producer owns the business action and creates an event when that action has successfully occurred. For example, the Account Service publishes <code>AccountOpened</code> after its account-opening transaction commits. It should not publish a success event before the business state is durable.</p>

  <h3>Event broker or event bus</h3>
  <p>The broker receives, routes and sometimes durably stores events. It can support filtering, fan-out, buffering, replay and consumer groups, depending on the technology. It is infrastructure, not the owner of business decisions.</p>

  <h3>Event consumer</h3>
  <p>A consumer subscribes to relevant events and performs its own business responsibility. A notification consumer might send a message, while a digital-banking consumer updates a read model. Consumers should not assume that another consumer has completed its work first unless an explicit workflow coordinates that dependency.</p>

  <h3>Event contract</h3>
  <p>The contract defines the event's name, meaning, schema, required fields, versioning policy and ownership. A clear contract prevents every consumer from interpreting the same payload differently.</p>

  <h2>3. Events, commands and messages are not the same</h2>
  <p>These terms are related, but the distinction matters when designing a system.</p>
  <ul>
    <li><strong>Command:</strong> a request to perform an action, such as <code>OpenAccount</code>. It expresses intent and may be rejected.</li>
    <li><strong>Event:</strong> a fact that an action happened, such as <code>AccountOpened</code>. It should be immutable and expressed in the past tense.</li>
    <li><strong>Message:</strong> a general communication envelope. Commands and events can both be carried as messages.</li>
  </ul>
  <p>A command is usually directed to a specific owner that can accept or reject it. An event can be distributed to multiple interested consumers. Treating an event as a command often creates hidden coupling and ambiguous ownership.</p>

  <h2>4. How would I implement an event-driven system?</h2>
  <p>Start with the business flow and reliability requirements, not with a decision to use Kafka or an event bus. The following sequence gives an implementation approach that can be applied to a Spring Boot service, a cloud-native platform or a larger enterprise system.</p>

  <h3>Step 1: Identify business events and boundaries</h3>
  <p>Work with domain experts and product teams to identify meaningful state changes. Event storming can help teams map commands, domain events, policies, aggregates and external systems.</p>
  <p>For the account-opening example, a simplified sequence might be:</p>
  <ol>
    <li><code>AccountOpeningRequested</code> — a request has been received.</li>
    <li><code>IdentityVerified</code> — identity verification has completed successfully.</li>
    <li><code>AccountOpeningApproved</code> — eligibility and required checks have passed.</li>
    <li><code>AccountOpened</code> — the account has been created and committed.</li>
    <li><code>WelcomeNotificationRequested</code> — a notification workflow has accepted the work.</li>
  </ol>
  <p>Do not publish every internal method call as an event. Events should represent business facts that other parts of the system have a reason to know about.</p>

  <h3>Step 2: Define an event envelope and schema</h3>
  <p>Use a consistent envelope so that infrastructure and consumers can identify, trace and validate events. A practical event might look like this:</p>
  <pre>
{
  "id": "evt-8f12a9",
  "type": "com.bank.account.opened.v1",
  "source": "account-service",
  "subject": "account/acc-48291",
  "time": "2026-12-09T10:15:30Z",
  "correlationId": "journey-73921",
  "aggregateId": "acc-48291",
  "aggregateVersion": 1,
  "data": {
    "accountId": "acc-48291",
    "customerId": "cus-19382",
    "productCode": "SAVINGS",
    "currency": "INR"
  }
}
  </pre>
  <p>The example follows the spirit of the CloudEvents envelope. The exact schema should be agreed across teams. Include a unique event ID, event type, source, occurrence time and correlation information. Add domain-specific data only where consumers need it.</p>
  <p>Do not put passwords, authentication tokens, full identity documents or unnecessary personal and financial information in events. Prefer identifiers and let authorised consumers retrieve sensitive data through controlled interfaces.</p>

  <h3>Step 3: Choose the messaging model and broker</h3>
  <p>Two common models are publish-subscribe messaging and event streaming. They solve related but different problems.</p>
  <ul>
    <li><strong>Publish-subscribe:</strong> a producer publishes to a topic or event bus and the platform delivers messages to interested subscribers. This is useful for business-event fan-out and integration.</li>
    <li><strong>Event streaming:</strong> events are written to a durable, ordered log, typically partitioned. Consumers maintain offsets and can replay retained events. This is useful for high-throughput streams, data pipelines and rebuilding derived views.</li>
  </ul>
  <p>Technology selection should follow the use case:</p>
  <table>
    <thead><tr><th>Technology</th><th>Typical fit</th><th>Considerations</th></tr></thead>
    <tbody>
      <tr><td>Amazon EventBridge</td><td>Routing application and SaaS events using rules and event buses</td><td>Managed routing, filtering and integrations; understand delivery, retry and archive policies.</td></tr>
      <tr><td>Amazon SNS</td><td>Managed pub-sub fan-out to multiple subscribers</td><td>Useful with SQS subscriptions; design subscriber-specific failure handling.</td></tr>
      <tr><td>Amazon SQS</td><td>Durable work queues and competing consumers</td><td>Visibility timeout, redrive policy, dead-letter queues and at-least-once delivery behaviour matter.</td></tr>
      <tr><td>Apache Kafka / Amazon MSK</td><td>High-throughput event streams and replayable ordered logs</td><td>Partition keys, retention, consumer offsets, replication and operational ownership matter.</td></tr>
      <tr><td>Azure Event Hubs / Service Bus</td><td>Streaming ingestion or enterprise messaging on Azure</td><td>Choose the service based on streaming versus brokered-messaging requirements.</td></tr>
    </tbody>
  </table>
  <p>For example, an account service could publish domain events to EventBridge for routing to independent consumers. A consumer that needs durable work buffering can receive through SQS. A bank processing a high-volume transaction event stream may choose Kafka or a managed streaming service. These technologies are not interchangeable in every scenario.</p>

  <h3>Step 4: Publish events reliably with the transactional outbox</h3>
  <p>One of the most important implementation problems is the dual-write problem. Suppose the Account Service writes an account row to its database and then publishes <code>AccountOpened</code> to the broker. What happens if the database commit succeeds but the broker is unavailable? The account exists, but downstream consumers never hear about it.</p>
  <p>Reversing the order is not safe either: the event could be published, followed by a failed database transaction. Consumers would then react to an account that was never created.</p>
  <p>The transactional outbox pattern addresses this by writing the business change and an event record to the same database transaction.</p>
  <pre>
BEGIN TRANSACTION;

INSERT INTO account (...);

INSERT INTO outbox_event (
  event_id, aggregate_id, event_type, payload, created_at
);

COMMIT;

       Outbox relay / CDC process
                  |
                  v
             Event Broker
                  |
                  v
             Consumers
  </pre>
  <p>If the transaction commits, both the account change and the outbox record exist. If it rolls back, neither exists. A separate relay process publishes outbox records to the broker and marks or tracks successful publication.</p>
  <p>The relay can publish the same event more than once, for example if it crashes after publishing but before recording progress. That is expected. The design must combine reliable publication with idempotent consumers rather than assume exactly-once delivery end to end.</p>
  <p>For high-volume systems, change data capture (CDC) can read committed outbox rows from the database log and publish them. A polling relay is also valid for simpler workloads. Choose based on throughput, latency, database technology and operational maturity.</p>

  <h3>Step 5: Build idempotent consumers</h3>
  <p>Most brokers and delivery mechanisms provide at-least-once delivery in common configurations. A consumer may receive the same event again after a timeout, retry or acknowledgement failure. Therefore, processing must be safe when an event is delivered more than once.</p>
  <p>A common approach is to maintain a processed-event table with a unique event ID. In one local database transaction, the consumer records the event ID and applies its business change. If the same event arrives again, the unique constraint prevents the business action from being applied twice.</p>
  <pre>
BEGIN TRANSACTION;

INSERT INTO processed_event (event_id)
VALUES ('evt-8f12a9');
-- unique constraint on event_id

UPDATE customer_account_view
SET status = 'OPEN'
WHERE account_id = 'acc-48291';

COMMIT;

-- If event_id already exists, treat it as a duplicate.
  </pre>
  <p>For an external side effect such as sending a payment instruction or calling a notification provider, use the provider's idempotency capability where available. A local deduplication record alone cannot guarantee exactly-once behaviour across an external system.</p>

  <h3>Step 6: Handle failures, retries and dead-letter queues</h3>
  <p>Consumers should distinguish transient failures from permanent failures.</p>
  <ul>
    <li><strong>Transient:</strong> temporary network errors, throttling or unavailable dependencies. Retry with exponential backoff and jitter, using a bounded retry policy.</li>
    <li><strong>Permanent:</strong> invalid schema, unsupported event version or business validation failure. Do not retry indefinitely; route for investigation or rejection according to the contract.</li>
    <li><strong>Poison message:</strong> an event that repeatedly causes a consumer to fail. Move it to a dead-letter queue or quarantine after the configured attempts, preserving the original payload and failure context.</li>
  </ul>
  <p>Alert on dead-letter queue growth and establish an operational process to inspect, correct and safely replay messages. Replaying should preserve event identity and should not bypass idempotency or business controls.</p>

  <h3>Step 7: Design ordering and concurrency deliberately</h3>
  <p>Do not assume that all events across a distributed system arrive in global order. Many brokers guarantee ordering only within a partition, message group or queue configuration.</p>
  <p>If events for one account must be processed in order, use the account ID as a partition or message-group key where supported. Include an aggregate version or sequence number so consumers can detect stale, duplicated or out-of-order events.</p>
  <p>Ordering has a cost: a hot key can limit parallelism, and strict ordering can reduce throughput. Apply it only where the business invariant requires it. For independent notifications or analytics, parallel processing may be entirely acceptable.</p>

  <h3>Step 8: Manage event schema evolution</h3>
  <p>Producers and consumers are deployed independently, so a schema change must not unexpectedly break existing consumers.</p>
  <ul>
    <li>Prefer backward-compatible additions, such as optional fields with safe defaults.</li>
    <li>Avoid changing the meaning or data type of an existing field in place.</li>
    <li>Use explicit event type and version conventions.</li>
    <li>Validate schemas in CI/CD and consider a schema registry for shared event platforms.</li>
    <li>Run contract tests against representative producer and consumer versions.</li>
    <li>Use a new event version or event type for breaking semantic changes, and plan consumer migration.</li>
  </ul>
  <p>Schema compatibility is a governance practice as much as a technical feature. Define who owns each event and how consumers discover its contract.</p>

  <h2>5. End-to-end banking reference architecture</h2>
  <p>Consider an account-opening journey where a bank wants account creation to remain available even if notifications or analytics are temporarily unavailable.</p>
  <pre>
 Mobile / Web Channels
          |
          v
  API Gateway / BFF
          |
          v
  Account Opening Service
          |
          |  Local DB transaction
          +---- Account table
          +---- Outbox table
                    |
                    v
             Outbox Relay / CDC
                    |
                    v
             EventBridge / Kafka
                    |
       +------------+-------------+----------------+
       |            |             |                |
       v            v             v                v
   SQS Queue    SQS Queue     Stream Topic     Audit /
   Notification Digital View  Risk / Analytics  Compliance
       |            |             |                |
       v            v             v                v
   Email/SMS    Read Model     Data Platform    Audit Store

  </pre>
  <p>In this design, the Account Opening Service owns the account-opening decision and writes its authoritative state. The event broker distributes the committed fact. Each consumer owns its own processing and data. Notification failure does not roll back an account that has already been opened; instead, the notification consumer retries and exposes its failure operationally.</p>
  <p>For a regulated workflow, not every step should be fire-and-forget. KYC approval, sanctions screening, fraud decisions and account activation may be mandatory gates. Model those as explicit workflow states and controlled commands. Use events to communicate completed facts, and use an orchestrated process or Saga when the business process needs sequencing, deadlines, compensation or human intervention.</p>
  <p>Never treat an event bus as a substitute for the bank's authoritative ledger or transaction controls. Financial posting, balance correctness, reconciliation and audit requirements must remain explicit in the domain design.</p>

  <h2>6. Security and governance considerations</h2>
  <ul>
    <li><strong>Least privilege:</strong> give producers permission to publish only to the required destinations and consumers permission to read only the required streams or queues.</li>
    <li><strong>Encryption:</strong> protect messages in transit and at rest, with managed key policies and rotation appropriate to the platform.</li>
    <li><strong>Data minimisation:</strong> publish references rather than sensitive customer data wherever possible. Apply retention and deletion policies to event stores and archives.</li>
    <li><strong>Trust boundaries:</strong> validate event source, schema and authorised producer identity. Do not blindly trust messages from external integrations.</li>
    <li><strong>Auditability:</strong> retain event IDs, correlation IDs, producer identity, timestamps and processing outcomes in line with policy.</li>
    <li><strong>Operational governance:</strong> maintain an event catalogue, ownership metadata, schema lifecycle, retention rules and consumer inventory.</li>
  </ul>

  <h2>7. Observability: know what happened to every event</h2>
  <p>Distributed event processing is asynchronous. A successful API response may mean only that an event was accepted for publication, not that every consumer completed its work.</p>
  <p>Instrument the full lifecycle with metrics, logs and traces. Useful measures include:</p>
  <ul>
    <li>Published, delivered, acknowledged and failed event counts.</li>
    <li>End-to-end event age and consumer processing latency.</li>
    <li>Queue depth, stream lag and oldest unprocessed message age.</li>
    <li>Retry rates, duplicate rates and dead-letter queue volume.</li>
    <li>Outbox backlog and time between database commit and broker publication.</li>
    <li>Consumer availability and business-level completion rates.</li>
  </ul>
  <p>Propagate correlation and causation identifiers across services. A support engineer should be able to follow one account-opening journey from the initial request through publication and consumer processing without exposing sensitive payloads in logs.</p>

  <h2>8. Common mistakes to avoid</h2>
  <ul>
    <li><strong>Publishing before the database commit:</strong> consumers may act on a business change that later rolls back.</li>
    <li><strong>Assuming exactly-once delivery:</strong> design for duplicates and make state changes idempotent.</li>
    <li><strong>Creating events for every technical action:</strong> noisy events make contracts hard to understand and maintain.</li>
    <li><strong>Building hidden synchronous dependencies:</strong> a consumer should not need to call the producer for every event just to understand its meaning.</li>
    <li><strong>Ignoring consumer lag:</strong> a broker can be healthy while a business process is falling behind.</li>
    <li><strong>Retrying forever:</strong> unbounded retries can create poison-message loops and operational backlogs.</li>
    <li><strong>Using a shared database across services:</strong> it undermines ownership and creates hidden coupling.</li>
    <li><strong>Putting sensitive data in event payloads:</strong> messages can be retained, replayed and delivered to multiple systems.</li>
    <li><strong>Choosing Kafka or an event bus by fashion:</strong> select technology based on routing, replay, throughput, ordering and operational needs.</li>
  </ul>

  <h2>9. When should you use event-driven architecture?</h2>
  <p>EDA is a strong fit when multiple independent consumers need to react to the same business fact, when producers and consumers need independent scaling, when asynchronous processing improves responsiveness, or when event history and replay are valuable.</p>
  <p>It may be unnecessary when a simple synchronous request-response interaction is sufficient, when the system is small and tightly cohesive, or when a workflow requires an immediate authoritative answer. Event-driven systems introduce eventual consistency, operational complexity and new failure modes. Use them where those trade-offs create real value.</p>

  <h2>10. An architect's implementation checklist</h2>
  <ul>
    <li>Have we identified business events and their domain owners?</li>
    <li>Are events facts, with clear names, meanings and versioned contracts?</li>
    <li>Does the producer publish only after the business state is committed?</li>
    <li>Have we addressed the dual-write problem with an outbox or equivalent reliable mechanism?</li>
    <li>Are consumers idempotent and safe under duplicate delivery?</li>
    <li>Are retries bounded, with dead-letter handling and replay procedures?</li>
    <li>Are ordering, partitioning and concurrency aligned to business invariants?</li>
    <li>Are sensitive data, identities, permissions, encryption and retention governed?</li>
    <li>Can operations trace an event from creation to every consumer outcome?</li>
    <li>Have we tested broker outages, consumer crashes, duplicate events, schema changes and backlog recovery?</li>
  </ul>

  <h2>Conclusion: design for the event's entire journey</h2>
  <p>Event-driven architecture is not simply a broker between services. It is a way of organising business capabilities around meaningful events while accepting that communication is asynchronous and failures are part of normal operation.</p>
  <p>A reliable implementation starts with well-defined domain events, clear ownership and stable contracts. It then adds durable publication, idempotent consumers, deliberate retry and ordering policies, schema governance, security and end-to-end observability.</p>
  <p>For an architect, the most important question is not “Which messaging technology should we use?” It is “What business outcome are we enabling, what consistency does it require, and how will the system behave when any part of the event journey fails?”</p>

  <p class="article-note">The banking scenarios in this article are illustrative architecture examples, not a description of any specific bank's implementation.</p>
</article>

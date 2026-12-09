---
layout: default
title: "Saga Pattern: Orchestration vs Choreography Explained"
description: "Understand distributed transactions, local transactions, compensating actions and how to choose between Saga orchestration and event-driven choreography, with a banking example and AWS implementation options."
permalink: /blogs/saga-orchestration-vs-choreography/
date: 2026-12-09
latest_pillar: "AI & Cloud-Native System Architecture"
primary_pillar: "ai-system-design"
pillars:
  - ai-system-design
---
<article class="page-shell">
  <p class="eyebrow">03 / AI &amp; CLOUD-NATIVE SYSTEM ARCHITECTURE</p>
  <h1 class="page-title">Saga Pattern: Orchestration vs Choreography Explained<span>.</span></h1>
  <p class="page-lede">When a business transaction crosses multiple microservices, one database transaction cannot protect the entire journey. The Saga pattern coordinates a sequence of local transactions and defines what should happen when a step fails. There are two common ways to coordinate it: orchestration and choreography.</p>

  <p>Imagine a customer opening a bank account. The journey may create a customer profile, complete identity checks, establish an account, arrange an initial deposit and send a confirmation. Each capability may be owned by a different service and database.</p>
  <p>What happens if the account is created successfully but the initial deposit fails? We cannot simply roll back every database because the services have already committed independent transactions. We need a business-level recovery strategy. This is the problem the Saga pattern helps solve.</p>

  <h2>1. Why do we need the Saga pattern?</h2>
  <p>In a traditional application using one relational database, several updates can often be performed inside a single ACID transaction. If one operation fails, the database can roll back the whole transaction.</p>
  <p>In a microservices architecture, each service should own its data. A customer service, account service and payment service may each have a separate database. A single ACID transaction generally cannot span all of them safely or practically.</p>
  <pre>
Customer Service       Account Service       Payment Service
      |                       |                     |
  Create profile  ------&gt;  Open account  ------&gt;  Take deposit
      |                       |                     |
  Commit locally          Commit locally        Commit locally
  </pre>
  <p>Each service commits its own work. The overall business process may take seconds, minutes or longer, and failures can occur between steps. The system needs to remember progress and decide how to recover.</p>
  <p>A Saga is a sequence of local transactions. Each successful step advances the business process. If a later step cannot complete, the workflow may execute compensating transactions to address the business effects of earlier steps.</p>
  <p><strong>Important:</strong> compensation is not a database rollback. It is a new business action. If a reservation was made, compensation may cancel it. If money was posted, compensation may require a separately authorised reversal or adjustment with its own audit record.</p>

  <h2>2. How does a Saga work?</h2>
  <p>A Saga defines forward transactions, compensating transactions, process state and failure policies. Forward transactions move the process ahead. Compensating transactions counteract completed steps when the process cannot continue. Process state records the current step, completed actions, failures and final outcome. Failure policies define timeouts, retries, escalation and handling for actions that cannot be compensated automatically.</p>
  <p>Consider a travel booking example:</p>
  <table>
    <thead><tr><th>Forward step</th><th>Possible compensation</th></tr></thead>
    <tbody>
      <tr><td>Reserve flight</td><td>Cancel flight reservation</td></tr>
      <tr><td>Reserve hotel</td><td>Cancel hotel reservation</td></tr>
      <tr><td>Charge customer</td><td>Refund or reverse the charge, subject to payment rules</td></tr>
    </tbody>
  </table>
  <p>If the hotel reservation fails after the flight has been reserved, the workflow may cancel the flight reservation. If the customer has already been charged, payment compensation may be a refund rather than erasing the original charge. Now let's look at the two ways to coordinate these steps.</p>

  <h2>3. Saga orchestration: one coordinator directs the workflow</h2>
  <p>In orchestration, a central component called the <strong>Saga orchestrator</strong> owns the workflow logic. It knows the sequence of steps, tells each service what to do, records the outcome and decides what happens next.</p>
  <pre>
                 +-----------------------+
                 |   Saga Orchestrator   |
                 | State + Workflow      |
                 | Retry + Timeout       |
                 | Compensation logic   |
                 +-----------+-----------+
                             |
             +---------------+---------------+
             |               |               |
             v               v               v
       +-----------+   +-----------+   +-----------+
       | Customer  |   | Account   |   | Payment   |
       | Service   |   | Service   |   | Service   |
       +-----------+   +-----------+   +-----------+
             |               |               |
          Database        Database        Database
  </pre>
  <p>A typical account-opening flow works like this:</p>
  <ol>
    <li>The orchestrator creates a Saga instance and records that account opening has started.</li>
    <li>It commands Customer Service to create the customer profile.</li>
    <li>After a successful result, it commands KYC Service to perform the required checks.</li>
    <li>After approval, it commands Account Service to open the account.</li>
    <li>It commands Payment Service to collect the initial deposit.</li>
    <li>If all required steps succeed, it marks the Saga as completed. If a step fails or times out, it applies the defined retry or compensation policy and records the outcome.</li>
  </ol>
  <pre>
Orchestrator
    |
    |-- CreateCustomer --------&gt; Customer Service
    |&lt;-- CustomerCreated -------|
    |
    |-- PerformKYC ------------&gt; KYC Service
    |&lt;-- KYCApproved -----------|
    |
    |-- OpenAccount ------------&gt; Account Service
    |&lt;-- AccountOpened ---------|
    |
    |-- CollectInitialDeposit -&gt; Payment Service
    |&lt;-- PaymentFailed ---------|
    |
    |-- Compensate or remediate completed steps
    |-- Record failure and raise an operations case if needed
    |
    v
  Saga status: COMPENSATION_REQUIRED / FAILED
  </pre>
  <p>The exact compensation depends on the bank's business rules. An account may be placed in a pending or restricted state rather than physically deleted. If a financial posting has occurred, the bank may need a controlled reversal and reconciliation process.</p>
  <h3>Advantages of orchestration</h3>
  <ul>
    <li><strong>Central visibility:</strong> workflow progress and state are visible in one place.</li>
    <li><strong>Explicit process logic:</strong> sequencing, branching, timeouts and compensation are easier to understand.</li>
    <li><strong>Suitable for complex workflows:</strong> approval steps, conditional paths and long-running processes can be modelled deliberately.</li>
    <li><strong>Operational support:</strong> teams can inspect a Saga instance and understand which step is pending or failed.</li>
  </ul>
  <h3>Trade-offs of orchestration</h3>
  <ul>
    <li>The orchestrator becomes an important runtime dependency and needs high availability and durable state.</li>
    <li>Workflow logic can become too centralised if the orchestrator starts owning every service's business rules.</li>
    <li>It introduces a coordination component that must be secured, monitored, scaled and operated.</li>
    <li>Teams need clear ownership boundaries so the orchestrator coordinates services without becoming a large central business application.</li>
  </ul>

  <h2>4. Saga choreography: services react to events</h2>
  <p>In choreography, there is no central coordinator directing every step. Each service performs its local transaction and publishes an event describing what happened. Other interested services subscribe to those events and decide whether to perform their own work. The workflow emerges from interactions between event producers and consumers.</p>
  <pre>
+------------------+      CustomerCreated      +------------------+
| Customer Service | ------------------------&gt; | KYC Service      |
+------------------+                            +------------------+
                                                        |
                                                   KYCApproved
                                                        |
                                                        v
                                                +------------------+
                                                | Account Service  |
                                                +------------------+
                                                        |
                                                   AccountOpened
                                                        |
                                                        v
                                                +------------------+
                                                | Payment Service  |
                                                +------------------+
                                                        |
                                                  DepositCollected
                                                        |
                                                        v
                                                +------------------+
                                                | Notification     |
                                                | Service          |
                                                +------------------+

                Events flow through a message broker
  </pre>
  <p>For example, Customer Service creates a customer and publishes CustomerCreated. KYC Service consumes the event, performs checks and publishes KYCApproved or KYCRejected. Account Service reacts to KYCApproved, opens the account and publishes AccountOpened. Payment Service reacts to AccountOpened and processes the initial deposit. Notification Service independently consumes relevant events and sends customer updates.</p>
  <p>If KYC is rejected, the relevant service publishes KYCRejected. Services that have already performed work must respond according to the business process—for example, an onboarding process manager or affected services may place the application on hold and initiate required cancellation actions.</p>
  <h3>Advantages of choreography</h3>
  <ul>
    <li><strong>Loose coupling:</strong> producers do not need to know every downstream consumer.</li>
    <li><strong>Service autonomy:</strong> each service owns its local behaviour and event handling.</li>
    <li><strong>Natural event-driven integration:</strong> multiple consumers can react to the same business event.</li>
    <li><strong>Fewer central workflow dependencies:</strong> no single orchestrator directs every step.</li>
  </ul>
  <h3>Trade-offs of choreography</h3>
  <ul>
    <li><strong>Workflow visibility is harder:</strong> the end-to-end process is distributed across services and event subscriptions.</li>
    <li><strong>Dependencies can become implicit:</strong> it may be difficult to see which events trigger downstream actions.</li>
    <li><strong>Complex flows become difficult to reason about:</strong> branching, compensation and timeouts may be spread across many services.</li>
    <li><strong>Debugging requires strong observability:</strong> correlation IDs, event history and distributed tracing are essential.</li>
    <li><strong>Event contracts need governance:</strong> schema evolution, duplicate delivery and consumer compatibility must be managed.</li>
  </ul>

  <h2>5. Orchestration vs choreography: side-by-side comparison</h2>
  <table>
    <thead><tr><th>Dimension</th><th>Orchestration</th><th>Choreography</th></tr></thead>
    <tbody>
      <tr><td>Control</td><td>Central orchestrator directs the steps</td><td>Services react to events</td></tr>
      <tr><td>Workflow logic</td><td>Explicitly defined in the orchestrator</td><td>Distributed across event producers and consumers</td></tr>
      <tr><td>Coupling</td><td>Services depend on commands and workflow contracts</td><td>Services use event contracts, but event dependencies still exist</td></tr>
      <tr><td>Visibility</td><td>Central view of workflow state is easier to provide</td><td>Requires event correlation and distributed process tracking</td></tr>
      <tr><td>Complex workflows</td><td>Often easier to model with branching and compensation</td><td>Can become difficult as event interactions multiply</td></tr>
      <tr><td>Service autonomy</td><td>Services execute commands while the coordinator controls sequence</td><td>Services decide how to react to subscribed events</td></tr>
      <tr><td>Failure handling</td><td>Coordinator manages retries, timeouts and compensation policy</td><td>Consumers and process components coordinate recovery through events</td></tr>
      <tr><td>Best fit</td><td>Long-running, business-critical and explicitly controlled workflows</td><td>Simple event-driven reactions and loosely coupled integrations</td></tr>
    </tbody>
  </table>
  <p>Neither approach removes distributed-systems complexity. Orchestration makes process control explicit; choreography distributes that control across event-driven services.</p>

  <h2>6. How do you choose the right approach?</h2>
  <p>There is no universal winner. Choose based on the shape of the business process, the level of control required and the team's ability to operate the workflow.</p>
  <h3>Choose orchestration when:</h3>
  <ul>
    <li>The workflow has several dependent steps and conditional branches.</li>
    <li>The process needs explicit timeouts, retries, approval and compensation policies.</li>
    <li>Operations teams need a clear end-to-end view of each business transaction.</li>
    <li>The process is long-running and must survive service restarts or infrastructure failures.</li>
    <li>There is a clear business process owner responsible for the overall journey.</li>
  </ul>
  <h3>Choose choreography when:</h3>
  <ul>
    <li>The interactions are relatively simple and naturally event-driven.</li>
    <li>Several independent consumers need to react to the same business event.</li>
    <li>Services should evolve without a central workflow coordinating every action.</li>
    <li>The process does not require complex central branching or compensation logic.</li>
    <li>The organisation has mature event governance, tracing and operational practices.</li>
  </ul>
  <p><strong>A practical rule of thumb:</strong> If you need to answer, “What is the current state of this business process, what happens next, and how do we recover?”, orchestration is often a strong fit. If the requirement is, “When this business event occurs, which independent capabilities should react?”, choreography may be more natural.</p>

  <h2>7. Banking example: which approach would I choose?</h2>
  <p>Consider a digital account-opening journey involving customer creation, KYC, fraud screening, product eligibility, account creation, initial funding and customer notification.</p>
  <p>This is a business-critical workflow. It may involve external providers, variable response times, manual review, regulatory controls and customer-visible status. The process needs clear state transitions and an auditable record of decisions.</p>
  <p>For the core account-opening journey, I would generally favour <strong>orchestration</strong>. A durable workflow coordinator can manage the sequence of KYC, fraud, eligibility and account-creation steps; conditional paths such as manual review; timeouts and controlled retries for external provider calls; compensation or remediation when a later step cannot complete; and the end-to-end status shown to customer channels and operations teams.</p>
  <p>I would still use <strong>choreography for downstream reactions</strong>. After an account is successfully opened, an AccountOpened event can be consumed independently by notification, analytics, customer communication and document-generation services.</p>
  <p>This is not a contradiction. A solution can use orchestration for the core business process and choreography for independent reactions to business events. The important thing is to define ownership and avoid having two components compete to control the same workflow.</p>

  <h2>8. Implementation considerations: make either approach reliable</h2>
  <h3>Durable state and recovery</h3>
  <p>Persist workflow progress so a process can resume after a service restart. Track the Saga ID, current state, completed steps, attempts, deadlines and compensation status. Avoid relying on in-memory state for a long-running business process.</p>
  <h3>Idempotency and duplicate messages</h3>
  <p>Messages may be delivered more than once. Each command handler and event consumer should be idempotent. Use stable message or operation identifiers and persist processed-message records where appropriate. A repeated command must not create a second account or collect a second deposit.</p>
  <h3>Transactional outbox and inbox</h3>
  <p>A service can commit its database update but fail before publishing its event. The transactional outbox pattern writes the business change and the event record in the same local transaction. A publisher sends the event later. Consumers can use an inbox or deduplication mechanism to avoid applying the same event twice.</p>
  <h3>Timeouts, retries and dead-letter handling</h3>
  <p>Set explicit timeouts. Retry only transient failures, use bounded exponential backoff with jitter, and avoid retry storms. Messages that repeatedly fail should move to a dead-letter or quarantine path with a controlled investigation and replay process.</p>
  <h3>Compensation is a business decision</h3>
  <p>Not every action can be undone automatically. A payment may need a reversal; a customer record may need a correction; an account may need to be restricted pending review. Define which actions are compensatable, which require manual intervention and which must never be reversed automatically.</p>
  <h3>Observability and audit</h3>
  <p>Propagate a correlation ID and Saga ID across APIs, messages and logs. Record state transitions and business decisions in an auditable way. Monitor stuck workflows, overdue steps, repeated retries, compensation failures and manual-review queues.</p>

  <h2>9. What can you use on AWS?</h2>
  <p>AWS offers building blocks for both approaches. The service choice should follow workflow requirements rather than determine the design.</p>
  <table>
    <thead><tr><th>AWS service</th><th>How it can help</th></tr></thead>
    <tbody>
      <tr><td><strong>AWS Step Functions</strong></td><td>Model and execute explicit workflows with state, branching, retries, timeouts and service integrations. A common choice for orchestration.</td></tr>
      <tr><td><strong>Amazon EventBridge</strong></td><td>Route business events to independent consumers and integrate event-driven services.</td></tr>
      <tr><td><strong>Amazon SQS</strong></td><td>Buffer work, decouple producers and consumers, and support controlled retry and dead-letter handling.</td></tr>
      <tr><td><strong>Amazon SNS</strong></td><td>Fan out notifications to multiple subscribers.</td></tr>
      <tr><td><strong>Amazon MSK</strong></td><td>Provide managed Apache Kafka for event-streaming use cases that need its ecosystem, retention and stream-processing capabilities.</td></tr>
      <tr><td><strong>Amazon DynamoDB or a relational database</strong></td><td>Persist workflow state, idempotency records or service-owned business data, based on access and consistency requirements.</td></tr>
      <tr><td><strong>Amazon CloudWatch and AWS X-Ray</strong></td><td>Monitor execution, capture logs and metrics, and trace interactions across components.</td></tr>
    </tbody>
  </table>
  <p>For example, Step Functions can coordinate account-opening steps and invoke services through supported integrations or application endpoints. EventBridge and SQS can distribute resulting business events to independent consumers. The workflow state store and financial records still need explicit ownership and consistency design.</p>

  <h2>10. Common mistakes to avoid</h2>
  <ul>
    <li><strong>Treating compensation as rollback.</strong> Compensation is a new business action and may not perfectly restore the original state.</li>
    <li><strong>Assuming exactly-once delivery.</strong> Design for duplicate messages and idempotent processing.</li>
    <li><strong>Putting every business rule in the orchestrator.</strong> Services should retain ownership of their domain rules and data.</li>
    <li><strong>Creating an uncontrolled event mesh.</strong> Document event ownership, consumers, schemas and process boundaries.</li>
    <li><strong>Ignoring stuck workflows.</strong> Define deadlines, escalation, operational dashboards and recovery procedures.</li>
    <li><strong>Automatically reversing financial actions.</strong> Financial corrections require appropriate authorisation, audit and reconciliation.</li>
    <li><strong>Using a Saga for every interaction.</strong> A simple synchronous operation or a single local transaction may be more appropriate when no distributed business process exists.</li>
  </ul>

  <h2>11. How to explain this in an architecture interview</h2>
  <p>If asked, “Explain Saga orchestration versus choreography,” start with the distributed transaction problem, not with a product name.</p>
  <blockquote class="article-highlight">
    “In a microservices architecture, each service owns its data and commits its own local transaction. When a business process spans several services, a single ACID transaction generally cannot cover the complete workflow. The Saga pattern handles this through a sequence of local transactions and compensating business actions if a later step fails.
    <br><br>
    In orchestration, a central coordinator manages the workflow, sends commands, tracks state and initiates compensation. In choreography, services publish and consume events, and the workflow emerges from those interactions.
    <br><br>
    I would choose orchestration for complex, long-running business processes that need explicit state and recovery—for example, digital account opening. I would choose choreography for simpler, loosely coupled event reactions such as notifications or analytics. In many enterprise designs, I would combine both carefully.”
  </blockquote>
  <p>Then draw the two flows, explain a failure scenario and discuss idempotency, durable state, retries, compensation and observability. This demonstrates that you understand not just the definitions, but the operational consequences.</p>

  <h2>Final thought</h2>
  <p>Saga orchestration and choreography solve the same fundamental problem: coordinating business work across independently owned services without relying on one global database transaction.</p>
  <p>Orchestration makes the process explicit and centrally visible. Choreography allows services to react independently to events. Neither is automatically more scalable or more resilient. The better choice depends on the complexity of the business process, the required control, and the organisation's ability to operate distributed workflows.</p>
  <blockquote class="article-highlight"><strong>Good distributed architecture is not about avoiding failure. It is about making progress, recovering safely and preserving business correctness when failure happens.</strong></blockquote>
  <p><a class="text-link" href="{{ '/blogs/' | relative_url }}">← Back to all blogs</a></p>
</article>

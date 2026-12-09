---
layout: default
title: "When Would You Choose Microservices Over a Modular Monolith?"
description: "A practical architecture guide to deciding when independent services are worth their operational cost, with decision criteria, trade-offs and a banking example."
permalink: /blogs/when-to-choose-microservices-over-modular-monolith/
date: 2026-12-09
latest_pillar: "AI & Cloud-Native System Architecture"
primary_pillar: "ai-system-design"
pillars:
  - ai-system-design
---

<article class="page-shell">
  <p class="eyebrow">03 / AI &amp; CLOUD-NATIVE SYSTEM ARCHITECTURE</p>
  <h1 class="page-title">When Would You Choose Microservices Over a Modular Monolith?<span>.</span></h1>
  <p class="page-lede">Microservices can help teams scale independently and evolve complex systems. But they also introduce networks, distributed data and operational overhead. The important question is not whether microservices are modern. It is whether your problem is large enough to justify them.</p>

  <p>Imagine a banking platform that supports customer onboarding, savings accounts, payments, cards and servicing. The platform is growing. More teams are joining. Releases are becoming harder to coordinate, and a change in one area sometimes affects another.</p>

  <p>It is tempting to conclude that the answer is microservices. Split the application into smaller services, give each team ownership and deploy everything independently.</p>

  <p>Sometimes that is exactly the right direction. At other times, it simply moves complexity from the codebase into the network, deployment platform and operating model.</p>

  <p>A well-structured modular monolith may solve the problem with far less complexity. So how do we decide?</p>

  <h2>1. First, understand the two architecture styles</h2>

  <h3>What is a modular monolith?</h3>
  <p>A modular monolith is an application deployed as one unit, but internally organised into well-defined business modules. Each module owns a clear responsibility and exposes a deliberate interface to other modules.</p>

  <p>For example, a banking application might contain Customer, Onboarding, Account, Payments and Notifications modules. They run in the same deployable application, but the design keeps their business logic and dependencies separated.</p>

  <pre>
+------------------------------------------------------+
|                 Banking Application                  |
|                                                      |
|  +------------+  +-----------+  +----------------+   |
|  | Customer   |  | Onboarding|  | Account        |   |
|  | Module     |  | Module    |  | Module         |   |
|  +------------+  +-----------+  +----------------+   |
|                                                      |
|  +------------+  +-----------+  +----------------+   |
|  | Payments   |  | Servicing |  | Notifications  |   |
|  | Module     |  | Module    |  | Module         |   |
|  +------------+  +-----------+  +----------------+   |
|                                                      |
|       One application deployment / release          |
+------------------------------------------------------+
                 |
             Shared database
  </pre>

  <p>The modules should not freely reach into each other's internal classes or tables. They communicate through defined interfaces and follow explicit ownership rules. This is what makes the application modular rather than simply a large codebase with folders.</p>

  <h3>What are microservices?</h3>
  <p>Microservices take the separation further. Business capabilities are implemented as independently deployable services. Each service can have its own runtime, release cycle, scaling policy and data ownership.</p>

  <pre>
+----------------+       +----------------+
| Customer       |       | Onboarding     |
| Service        |       | Service        |
+----------------+       +----------------+
        |                         |
        +-----------+-------------+
                    |
             API / Event contracts
                    |
      +-------------+--------------+
      |             |              |
+-----------+  +-----------+  +-------------+
| Account   |  | Payments  |  | Notifications|
| Service   |  | Service   |  | Service      |
+-----------+  +-----------+  +-------------+
      |             |              |
  Own data       Own data        Own data

       Independently deployable services
  </pre>

  <p>Services interact through APIs or asynchronous events. A service should own its business rules and data; other services should use its published contract rather than directly accessing its database.</p>

  <p>Independent deployment is a major difference, but it comes with distributed-systems responsibilities: network failures, timeouts, retries, duplicate messages, eventual consistency, observability and service-to-service security.</p>

  <h2>2. Start with the simplest architecture that meets the need</h2>

  <p>A useful starting point is a modular monolith. It lets a team establish clear domain boundaries without immediately taking on the cost of operating a distributed system.</p>

  <p>That does not mean a monolith is automatically simple or that microservices are automatically complex. A poorly designed monolith can become tightly coupled, and a carefully designed microservices platform can be well governed. The point is to avoid introducing distributed complexity before there is a concrete reason for it.</p>

  <p>Architecture should respond to evidence: delivery bottlenecks, scaling patterns, ownership boundaries, reliability requirements and the rate at which different parts of the business change.</p>

  <h2>3. When should you choose microservices?</h2>

  <h3>1. Different business capabilities need to evolve independently</h3>
  <p>Consider a bank where payments, customer onboarding and account servicing are owned by separate product teams. Their roadmaps, regulatory changes and release schedules are different. A small change in one capability should not require a coordinated release of the entire platform.</p>

  <p>Microservices become attractive when the business boundaries are understood and teams genuinely need to deliver those capabilities independently. The service boundaries should follow business capabilities, not simply technical layers such as Controller, Service and Repository.</p>

  <h3>2. Workloads have materially different scaling needs</h3>
  <p>Not every part of an application experiences the same traffic. A payment authorisation capability may have sharp peaks, while a back-office profile service has a relatively steady workload. If both are packaged together, scaling the payment workload may require scaling the entire application.</p>

  <p>With separate services, the high-volume capability can scale independently. This is valuable when measurements show that the scaling difference is significant enough to justify the additional infrastructure and operational cost.</p>

  <h3>3. Strong team ownership and release independence are required</h3>
  <p>As an organisation grows, multiple teams may need to work on the same platform without coordinating every deployment. A service can provide a clear ownership boundary: one team is responsible for its code, interface, data, service-level objectives and production support.</p>

  <p>This works only when the organisation supports it. Teams need mature CI/CD, automated testing, service catalogues, observability, incident response and clear API and event-contract governance. Splitting an application into services without changing ownership and delivery practices rarely creates the independence people expect.</p>

  <h3>4. Availability and fault isolation need to differ by capability</h3>
  <p>Some business capabilities may have stricter availability requirements than others. A failure in a statement-generation feature should not necessarily make payment processing unavailable.</p>

  <p>Separate services can create useful fault-containment boundaries. But separation alone does not guarantee resilience. Synchronous dependency chains can spread failures across services. Each boundary needs sensible timeouts, bounded retries, circuit breakers where appropriate, bulkheads, graceful degradation and clear recovery behaviour.</p>

  <h3>5. The domain has stable, meaningful boundaries</h3>
  <p>Microservices work best when the business domain can be divided into cohesive capabilities with clear responsibilities. Domain-driven design concepts such as bounded contexts can help identify these boundaries.</p>

  <p>If teams cannot agree who owns a business rule or a piece of data, creating a service boundary will not resolve the ambiguity. It may turn a design discussion into a cross-service dependency problem.</p>

  <h3>6. Different capabilities need different technology or runtime characteristics</h3>
  <p>There may be a genuine reason for one capability to use a different runtime, data store or processing model. For example, a real-time risk-scoring service may have different latency and compute requirements from a document-processing workflow.</p>

  <p>Technology diversity should be driven by a measurable need, not by each team choosing a different stack for convenience. Every additional platform increases the skills, security, support and upgrade burden.</p>

  <h2>4. When is a modular monolith the better choice?</h2>

  <ul>
    <li><strong>The product or domain is still changing rapidly.</strong> Boundaries are not yet clear, and extracting services now may lock in the wrong decomposition.</li>
    <li><strong>The team is small or relatively centralised.</strong> Independent deployments and service ownership may not provide enough value to offset the platform overhead.</li>
    <li><strong>Most use cases need strongly consistent transactions.</strong> A single application and database can make transactional workflows easier to implement and reason about. Distributed transactions require more deliberate patterns.</li>
    <li><strong>Scaling requirements are broadly similar.</strong> If the whole application scales together without material waste, separate services may add little benefit.</li>
    <li><strong>Operational maturity is limited.</strong> If automated deployment, monitoring, tracing, incident management and platform support are not in place, microservices can make production support harder.</li>
    <li><strong>Release coordination is not a real bottleneck.</strong> Do not pay for independent deployment if teams do not need it.</li>
  </ul>

  <p>A modular monolith is not a temporary or inferior architecture by definition. It can support substantial business workloads when its modules, data access and deployment practices are designed well.</p>

  <h2>5. A practical decision matrix</h2>

  <p>Use the following questions to make the discussion concrete. No single answer determines the architecture; look for a consistent pattern across the business and technical needs.</p>

  <table>
    <thead>
      <tr><th>Decision factor</th><th>Modular monolith is a good fit when…</th><th>Microservices are worth considering when…</th></tr>
    </thead>
    <tbody>
      <tr><td>Business boundaries</td><td>Capabilities are still emerging or tightly connected</td><td>Bounded contexts are clear and cohesive</td></tr>
      <tr><td>Scaling</td><td>Most modules have similar load patterns</td><td>Specific capabilities need independent scaling</td></tr>
      <tr><td>Teams</td><td>A small team owns most of the application</td><td>Multiple teams need autonomous ownership</td></tr>
      <tr><td>Releases</td><td>Coordinated releases are manageable</td><td>Release coupling slows delivery or increases risk</td></tr>
      <tr><td>Availability</td><td>One operational boundary is acceptable</td><td>Capabilities need distinct fault and availability boundaries</td></tr>
      <tr><td>Data</td><td>Shared transactional consistency is central</td><td>Services can own data and tolerate asynchronous consistency where needed</td></tr>
      <tr><td>Operations</td><td>Platform and observability capabilities are still basic</td><td>CI/CD, monitoring, tracing and on-call practices are mature</td></tr>
    </tbody>
  </table>

  <h2>6. Banking example: account opening and payments</h2>

  <p>Imagine an enterprise banking platform that supports digital account opening and payments. It has capabilities such as customer identity, KYC checks, product eligibility, account creation, funding and payment execution.</p>

  <p>At an early stage, these capabilities might be implemented as modules in one application. The team can keep the onboarding journey cohesive, enforce clear module boundaries and use local transactions where the business process requires them.</p>

  <p>As the platform grows, evidence may emerge that some capabilities need a different operating model:</p>

  <ul>
    <li><strong>Payment execution</strong> has high and variable throughput, strict latency targets and a distinct resilience profile.</li>
    <li><strong>Customer identity and profile</strong> is reused by multiple channels and products, with its own access and data-governance requirements.</li>
    <li><strong>KYC orchestration</strong> integrates with external providers, handles variable processing times and may use asynchronous callbacks.</li>
    <li><strong>Notifications</strong> can process events asynchronously and scale independently of the customer-facing journey.</li>
  </ul>

  <p>These are candidates for service boundaries if the ownership, data and operational requirements support the separation. It would not automatically follow that every module should become a microservice. Product eligibility or a tightly coupled part of account creation may remain within a larger domain boundary until there is a clear reason to separate it.</p>

  <p>For banking, data ownership is especially important. A payment service should own the authoritative payment state. An account or ledger capability should own its own records and enforce the required financial controls. Other services should integrate through authorised APIs or events rather than writing directly into another service's tables.</p>

  <p>For workflows spanning services, avoid assuming that one database transaction can cover the entire journey. Use explicit process state, idempotent operations, durable messaging and patterns such as Saga where a business process needs coordinated steps and compensating actions. Financial posting and ledger controls still require carefully designed consistency and reconciliation; eventual consistency is not a reason to weaken financial correctness.</p>

  <h2>7. What changes when you move to microservices?</h2>

  <p>Moving from a modular monolith to microservices changes more than deployment packaging. It changes how the system communicates, stores data, handles failure and is operated.</p>

  <ul>
    <li><strong>Communication:</strong> define versioned API and event contracts. Choose synchronous calls for interactions that need an immediate response and asynchronous messaging for decoupled workflows.</li>
    <li><strong>Data ownership:</strong> give each service authority over its data. Avoid a shared database that allows every service to bypass another service's business rules.</li>
    <li><strong>Consistency:</strong> decide where strong consistency is essential and where eventual consistency is acceptable. Design idempotency, deduplication, reconciliation and compensating actions explicitly.</li>
    <li><strong>Resilience:</strong> assume networks and dependencies can fail. Set timeouts, limit retries, prevent retry storms and define what the user or calling service should experience during an outage.</li>
    <li><strong>Observability:</strong> use centralised logs, metrics and distributed tracing with correlation identifiers so a request can be followed across service boundaries.</li>
    <li><strong>Security:</strong> authenticate and authorise service-to-service communication, protect secrets, apply least privilege and maintain an auditable record of sensitive operations.</li>
    <li><strong>Delivery:</strong> automate build, test, security scanning, deployment and rollback. Manage compatibility between independently released services.</li>
  </ul>

  <p>These capabilities are not optional extras. They are part of the architecture cost of running a distributed system.</p>

  <h2>8. How do you move from a modular monolith to microservices?</h2>

  <p>If a modular monolith is reaching its limits, avoid splitting it all at once. A gradual approach is usually safer.</p>

  <ol>
    <li><strong>Understand the current system.</strong> Map business capabilities, dependencies, data ownership, traffic patterns, release pain points and operational incidents.</li>
    <li><strong>Strengthen module boundaries.</strong> Remove direct access to internal classes and tables. Introduce explicit interfaces and tests around module behaviour.</li>
    <li><strong>Find a justified extraction candidate.</strong> Choose a capability with a clear business boundary and a measurable reason to separate, such as independent scaling or release ownership.</li>
    <li><strong>Define the contract and data ownership.</strong> Decide how the new service will be called, what events it publishes, which data it owns and how existing consumers will migrate.</li>
    <li><strong>Extract incrementally.</strong> Route selected functionality to the new service while keeping the rest of the application working. A Strangler Fig approach can help replace parts of the old system gradually.</li>
    <li><strong>Prove the operating model.</strong> Validate deployment, monitoring, security, resilience, support and rollback before extracting the next capability.</li>
    <li><strong>Measure the outcome.</strong> Check whether release lead time, scaling efficiency, reliability or team autonomy actually improved. Stop extracting when the expected benefit no longer justifies the cost.</li>
  </ol>

  <h2>9. Common mistakes to avoid</h2>

  <ul>
    <li><strong>Splitting by technical layer.</strong> A separate service for every controller, repository or database table creates chatty systems rather than meaningful business boundaries.</li>
    <li><strong>Creating too many tiny services.</strong> Every service adds deployment, security, monitoring, versioning and support responsibilities.</li>
    <li><strong>Keeping one shared database.</strong> Independent services that freely share tables are still tightly coupled and cannot safely evolve their data models.</li>
    <li><strong>Building long synchronous call chains.</strong> A request that depends on many services can inherit the latency and availability problems of all of them.</li>
    <li><strong>Ignoring team topology.</strong> Service boundaries without clear ownership can increase hand-offs instead of reducing them.</li>
    <li><strong>Assuming containers equal microservices.</strong> Packaging an application in containers does not make it independently deployable or independently owned.</li>
    <li><strong>Measuring success by service count.</strong> More services are not an architecture achievement. Better business outcomes and manageable operations are.</li>
  </ul>

  <h2>10. The architect's decision: value versus complexity</h2>

  <p>Before recommending microservices, I would ask a few direct questions:</p>

  <ol>
    <li>Which business capability needs to change, scale or operate independently?</li>
    <li>What evidence shows that the current modular structure is preventing that?</li>
    <li>Can we define a stable boundary with clear ownership of business rules and data?</li>
    <li>Can the organisation operate another production service safely?</li>
    <li>What measurable improvement will justify the additional distributed-systems complexity?</li>
  </ol>

  <p>If these questions have clear answers, microservices may be the right choice. If not, a modular monolith is often the more responsible design.</p>

  <h2>One thought to take away</h2>

  <p>Microservices are not the destination every growing application must reach. They are an architectural option for systems whose business boundaries, scaling needs, team ownership and operational maturity justify independent services.</p>

  <p>Start by designing a modular system with clear boundaries. Let real constraints tell you when a boundary needs to become a separately deployable service. And when you do make that move, invest in the engineering and operating practices that make distributed systems dependable.</p>

  <blockquote>
    <strong>Choose microservices when independence creates measurable value — not simply because splitting an application feels like progress.</strong>
  </blockquote>

  <p><a class="text-link" href="{{ '/blogs/' | relative_url }}">← Back to all blogs</a></p>
</article>

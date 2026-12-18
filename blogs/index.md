---
layout: default
title: Blogs
description: Articles on Artificial Intelligence, AI Engineering, AI & Cloud-Native System Architecture, Enterprise AI Architecture, Forward Deployed Engineering, and Leadership & Mindset.
permalink: /blogs/
---
<section class="page-shell">
  <p class="eyebrow">THE IDEAS JOURNAL</p>
  <h1 class="page-title">Blogs<span>.</span></h1>
  <p class="page-lede">Perspectives, practical insights and lessons across AI, modern engineering, system design, enterprise architecture, forward deployed delivery, leadership and personal growth.</p>
  <section class="section latest-thoughts" id="latest-thoughts">
    <p class="eyebrow">FRESH PERSPECTIVES</p><h2>Latest Drops<span>.</span></h2>
    <p class="section-lede">Start with the newest ideas and reflections, then explore the collections below.</p>
    <div class="latest-grid">
    {% assign latest_articles = site.pages | where_exp: "item", "item.path contains 'blogs/' and item.path != 'blogs/index.md' and item.latest_pillar" | sort: "date" | reverse %}
    {% for article in latest_articles limit:6 %}
      <a class="latest-card" href="{{ article.url | relative_url }}"><span class="domain-label">{{ article.latest_pillar | upcase }}</span><h3>{{ article.title }}</h3><p>{{ article.description }}</p><span class="text-link">Read article →</span></a>
    {% endfor %}
  </div>
  </section>

  <section class="section topic-discovery" id="explore-topics">
    <div class="section-heading"><div><p class="eyebrow">FOLLOW YOUR CURIOSITY</p><h2>Explore by topic<span>.</span></h2><p class="section-lede">Find related ideas across the six knowledge pillars.</p></div></div>
    <div class="topic-tags">
      <a class="topic-tag" href="{{ '/blogs/?q=Agentic%20AI' | relative_url }}">Agentic AI</a>
      <a class="topic-tag" href="{{ '/blogs/?q=Generative%20AI' | relative_url }}">Generative AI</a>
      <a class="topic-tag" href="{{ '/blogs/?q=LLM%20RAG' | relative_url }}">LLMs &amp; RAG</a>
      <a class="topic-tag" href="{{ '/blogs/?q=MCP' | relative_url }}">MCP</a>
      <a class="topic-tag" href="{{ '/blogs/?q=AI%20Architecture' | relative_url }}">AI Architecture</a>
      <a class="topic-tag" href="{{ '/blogs/?q=Cloud%20Native' | relative_url }}">Cloud Native</a>
      <a class="topic-tag" href="{{ '/blogs/?q=System%20Design' | relative_url }}">System Design</a>
      <a class="topic-tag" href="{{ '/blogs/?q=Forward%20Deployed%20Engineering' | relative_url }}">Forward Deployed Engineering</a>
      <a class="topic-tag" href="{{ '/blogs/?q=Banking' | relative_url }}">Banking &amp; Digital Onboarding</a>
      <a class="topic-tag" href="{{ '/blogs/?q=Leadership' | relative_url }}">Technology Leadership</a>
      <a class="topic-tag" href="{{ '/blogs/?q=Career%20Growth' | relative_url }}">Career Growth</a>
      <a class="topic-tag" href="{{ '/blogs/?q=Personal%20Growth' | relative_url }}">Personal Growth</a>
    </div>
  </section>
  
  <div class="content-grid">
    <article class="content-card"><span class="domain-label">01 / ARTIFICIAL INTELLIGENCE</span><h2>Artificial Intelligence</h2><p>AI foundations, Generative AI, LLMs, RAG, agentic AI, evaluation and responsible AI.</p><a class="text-link" href="#artificial-intelligence">Explore AI articles →</a></article>
    <article class="content-card"><span class="domain-label">02 / AI ENGINEERING</span><h2>AI Engineering</h2><p>Building AI applications, agents, orchestration workflows, evaluation pipelines and production systems.</p><a class="text-link" href="#ai-engineering">Explore AI engineering articles →</a></article>
    <article class="content-card"><span class="domain-label">03 / AI &amp; CLOUD-NATIVE ARCHITECTURE</span><h2>AI &amp; Cloud-Native System Architecture</h2><p>AI system architecture, distributed systems, microservices, scalability, resilience and cloud-native platforms.</p><a class="text-link" href="#ai-system-design">Explore system design articles →</a></article>
    <article class="content-card"><span class="domain-label">04 / ENTERPRISE ARCHITECTURE</span><h2>Enterprise AI Architecture</h2><p>Enterprise AI strategy, reference architectures, integration, governance, security and BFSI perspectives.</p><a class="text-link" href="#enterprise-ai-architecture">Explore architecture articles →</a></article>
    <article class="content-card"><span class="domain-label">05 / FORWARD DEPLOYED ENGINEERING</span><h2>Forward Deployed Engineering (FDE)</h2><p>Translating business problems into integrated, production-ready technology solutions with measurable outcomes.</p><a class="text-link" href="#forward-deployed-engineering">Explore FDE articles →</a></article>
    <article class="content-card"><span class="domain-label">06 / LEADERSHIP &amp; MINDSET</span><h2>Leadership &amp; Mindset</h2><p>Technical leadership, strategic thinking, decision-making, communication, influence, continuous learning and career growth.</p><a class="text-link" href="#leadership-and-mindset">Explore leadership articles →</a></article>
  </div>
  <section class="section" id="artificial-intelligence"><p class="eyebrow">01 / ARTIFICIAL INTELLIGENCE</p><h2>Artificial Intelligence</h2><p class="section-lede">Understand AI concepts, models and practical applications.</p>
    <article class="content-card"><span class="domain-label">AI FOUNDATIONS / LARGE LANGUAGE MODELS</span><h3><a href="{{ '/blogs/how-large-language-models-work/' | relative_url }}">How Do Large Language Models Work? From Words to Intelligence</a></h3><p>A visual, step-by-step explanation of tokenisation, embeddings, Transformer architecture, self-attention and next-token prediction.</p><a class="text-link" href="{{ '/blogs/how-large-language-models-work/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">AI FOUNDATIONS / RETRIEVAL-AUGMENTED GENERATION</span><h3><a href="{{ '/blogs/retrieval-augmented-generation-rag/' | relative_url }}">RAG: Retrieval-Augmented Generation — Giving AI the Right Knowledge</a></h3><p>A practical, easy-to-understand guide to what RAG is, why and when to use it, how it works and the architecture behind enterprise RAG.</p><a class="text-link" href="{{ '/blogs/retrieval-augmented-generation-rag/' | relative_url }}">Read the article →</a></article>
  </section>
  <section class="section" id="ai-engineering"><p class="eyebrow">02 / AI ENGINEERING</p><h2>AI Engineering</h2><p class="section-lede">Build, evaluate, test and operate AI-powered applications and agentic systems.</p><article class="content-card"><span class="domain-label">FOUNDATIONS / AI ENGINEERING</span><h3><a href="{{ '/blogs/what-is-ai-engineering/' | relative_url }}">What Is AI Engineering?</a></h3><p>Writing a good prompt is a useful starting point. Explore what it takes to turn an impressive AI response into a useful, secure and dependable application.</p><a class="text-link" href="{{ '/blogs/what-is-ai-engineering/' | relative_url }}">Read the article →</a></article><article class="content-card"><span class="domain-label">AI ENGINEERING / AGENT SYSTEMS</span><h3><a href="{{ '/blogs/agent-harness-engineering/' | relative_url }}">Agent Harness Engineering: What, Why, How and When?</a></h3><p>Explore the runtime, context, tools, orchestration, verification and controls that make agents dependable.</p><a class="text-link" href="{{ '/blogs/agent-harness-engineering/' | relative_url }}">Read the article →</a></article></section>
  <section class="section" id="ai-system-design"><p class="eyebrow">03 / AI SYSTEM DESIGN &amp; CLOUD NATIVE ARCHITECTURE</p><h2>AI &amp; Cloud-Native System Architecture</h2><p class="section-lede">Design scalable AI systems using distributed systems principles, cloud-native patterns and resilient architectures.</p>
    <article class="content-card"><span class="domain-label">CAREER ROADMAP / AI SOLUTION ARCHITECTURE</span><h3><a href="{{ '/blogs/ai-solution-architect-roadmap/' | relative_url }}">AI Solution Architect Roadmap: From Foundations to Enterprise AI</a></h3><p>A practical six-month roadmap covering software and cloud foundations, AI/ML, LLMs, RAG, agentic systems, AI operations, security and enterprise solution architecture.</p><a class="text-link" href="{{ '/blogs/ai-solution-architect-roadmap/' | relative_url }}">Explore the roadmap →</a></article><article class="content-card"><span class="domain-label">AI SYSTEM ARCHITECTURE / AGENT RUNTIME</span><h3><a href="{{ '/blogs/agent-harness-engineering/' | relative_url }}">Agent Harness Engineering: What, Why, How and When?</a></h3><p>Understand the architecture behind agent execution, state, orchestration, resilience and verification.</p><a class="text-link" href="{{ '/blogs/agent-harness-engineering/' | relative_url }}">Read the article →</a></article><article class="content-card"><span class="domain-label">ENTERPRISE BANKING / SYSTEM DESIGN</span><h3><a href="{{ '/blogs/designing-highly-scalable-enterprise-banking-application/' | relative_url }}">How Would You Design a Highly Scalable Enterprise Banking Application?</a></h3><p>Design a high-volume banking platform with domain services, ledger integrity, event-driven integration, horizontal scale, security and operational resilience.</p><a class="text-link" href="{{ '/blogs/designing-highly-scalable-enterprise-banking-application/' | relative_url }}">Read the article →</a></article><article class="content-card"><span class="domain-label">SYSTEM DESIGN / STRANGLER FIG PATTERN</span><h3><a href="{{ '/blogs/strangler-fig-pattern-implementation-example/' | relative_url }}">Explain the Strangler Fig Pattern with a Practical Implementation Example</a></h3><p>A hands-on banking example covering routing, Spring Boot service extraction, data ownership, progressive traffic migration, AWS deployment, testing and rollback.</p><a class="text-link" href="{{ '/blogs/strangler-fig-pattern-implementation-example/' | relative_url }}">Read the article →</a></article><article class="content-card"><span class="domain-label">AWS MODERNISATION / LEGACY JAVA</span><h3><a href="{{ '/blogs/modernising-legacy-java-monolith-on-aws/' | relative_url }}">How Would You Modernise a Legacy Java Monolithic Application on AWS?</a></h3><p>A practical modernisation strategy covering assessment, Strangler Fig migration, AWS compute and data choices, transaction integrity, resilience, security and phased delivery.</p><a class="text-link" href="{{ '/blogs/modernising-legacy-java-monolith-on-aws/' | relative_url }}">Read the article →</a></article>    <article class="content-card"><span class="domain-label">SYSTEM DESIGN / DISTRIBUTED ARCHITECTURE</span><h3><a href="{{ '/blogs/when-to-choose-microservices-over-modular-monolith/' | relative_url }}">When Would You Choose Microservices Over a Modular Monolith?</a></h3><p>A practical guide to choosing between a modular monolith and microservices, covering business boundaries, scaling, team ownership, resilience, data and migration trade-offs.</p><a class="text-link" href="{{ '/blogs/when-to-choose-microservices-over-modular-monolith/' | relative_url }}">Read the article →</a></article><article class="content-card"><span class="domain-label">SYSTEM DESIGN / HIGH-VOLUME TRANSACTION PROCESSING</span><h3><a href="{{ '/blogs/design-system-supporting-millions-transactions-per-day/' | relative_url }}">How Would You Design a System Supporting Millions of Transactions Per Day?</a></h3><p>A practical guide to throughput estimation, scalable architecture, transaction integrity, data design, messaging, resilience, security, observability and AWS trade-offs.</p><a class="text-link" href="{{ '/blogs/design-system-supporting-millions-transactions-per-day/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">SYSTEM DESIGN / DISTRIBUTED TRANSACTIONS</span><h3><a href="{{ '/blogs/saga-orchestration-vs-choreography/' | relative_url }}">Saga Pattern: Orchestration vs Choreography Explained</a></h3><p>Understand distributed transactions, local transactions, compensating actions and how to choose between workflow orchestration and event-driven choreography, with an enterprise banking example.</p><a class="text-link" href="{{ '/blogs/saga-orchestration-vs-choreography/' | relative_url }}">Read the article →</a></article><article class="content-card"><span class="domain-label">SYSTEM DESIGN / EVENT-DRIVEN ARCHITECTURE</span><h3><a href="{{ '/blogs/event-driven-architecture-in-practice/' | relative_url }}">Event-Driven Architecture in Practice: How to Design and Implement Reliable Event-Driven Systems</a></h3><p>A practical implementation guide covering event modelling, broker selection, transactional outbox, idempotent consumers, retries, ordering, security and observability, with a digital-banking example.</p><a class="text-link" href="{{ '/blogs/event-driven-architecture-in-practice/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">SYSTEM DESIGN / DISTRIBUTED SYSTEMS</span><h3><a href="{{ '/blogs/cap-theorem-consistency-availability-partition-tolerance/' | relative_url }}">CAP Theorem Explained: Consistency, Availability and Partition Tolerance</a></h3><p>Understand the consistency, availability and partition-tolerance trade-offs in distributed systems, with practical examples from digital banking architecture.</p><a class="text-link" href="{{ '/blogs/cap-theorem-consistency-availability-partition-tolerance/' | relative_url }}">Read the article →</a></article>
  </section>
  <section class="section" id="enterprise-ai-architecture"><p class="eyebrow">04 / ENTERPRISE AI ARCHITECTURE</p><h2>Enterprise AI Architecture</h2><p class="section-lede">Design secure, governed and scalable AI capabilities across the enterprise.</p><article class="content-card"><span class="domain-label">ENTERPRISE AI / CONTROL &amp; GOVERNANCE</span><h3><a href="{{ '/blogs/agent-harness-engineering/' | relative_url }}">Agent Harness Engineering: What, Why, How and When?</a></h3><p>Explore enterprise identity, permissions, human oversight, auditability and operational controls for AI agents.</p><a class="text-link" href="{{ '/blogs/agent-harness-engineering/' | relative_url }}">Read the article →</a></article><article class="content-card"><span class="domain-label">ENTERPRISE AI / SECURE INTEGRATION</span><h3><a href="{{ '/blogs/secure-generative-and-agentic-ai-enterprise-applications/' | relative_url }}">How to Integrate Generative AI and Agentic AI into Enterprise Applications Securely</a></h3><p>A practical reference architecture covering identity, data protection, prompt-injection defence, controlled tools, human approval, governance and operational monitoring.</p><a class="text-link" href="{{ '/blogs/secure-generative-and-agentic-ai-enterprise-applications/' | relative_url }}">Read the article →</a></article></section>
  <section class="section" id="forward-deployed-engineering"><p class="eyebrow">05 / FORWARD DEPLOYED ENGINEERING</p><h2>Forward Deployed Engineering (FDE)</h2><p class="section-lede">Work at the intersection of business, technology and delivery: discover problems, prototype quickly, integrate with enterprise environments and take solutions into production.</p><article class="content-card"><span class="domain-label">FOUNDATIONS / FORWARD DEPLOYED ENGINEERING</span><h3><a href="{{ '/blogs/what-is-forward-deployed-engineering/' | relative_url }}">What Is Forward Deployed Engineering?</a></h3><p>Explore why organisations use FDE, where it fits, what an FDE does and how to build the skills to become one.</p><a class="text-link" href="{{ '/blogs/what-is-forward-deployed-engineering/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">CAREER ROADMAP / FORWARD DEPLOYED ENGINEERING</span><h3><a href="{{ '/blogs/forward-deployed-engineer-roadmap/' | relative_url }}">The Forward Deployed Engineer Roadmap</a></h3><p>A five-phase, 16-week learning path covering software foundations, applied AI, production engineering, cloud integration and delivery.</p><a class="text-link" href="{{ '/blogs/forward-deployed-engineer-roadmap/' | relative_url }}">Explore the roadmap →</a></article></section>
  <section class="section" id="leadership-and-mindset">
    <p class="eyebrow">06 / LEADERSHIP &amp; MINDSET</p><h2>Leadership &amp; Mindset</h2><p class="section-lede">Grow the judgement, communication, influence and resilience needed to lead teams, shape architecture and navigate change.</p>
    <article class="content-card"><span class="domain-label">REFLECTION / RESILIENCE &amp; INDIVIDUALITY</span><h3><a href="{{ '/blogs/the-old-tree-and-the-young-flower/' | relative_url }}">The Old Tree and the Young Flower: Your Strength Is Not Your Only Value</a></h3><p>A reflection on resilience, self-worth, individuality and recognising the different ways people create meaningful impact.</p><a class="text-link" href="{{ '/blogs/the-old-tree-and-the-young-flower/' | relative_url }}">Read thought →</a></article>
    <article class="content-card"><span class="domain-label">REFLECTION / CHANGE &amp; PERSONAL GROWTH</span><h3><a href="{{ '/blogs/same-tree-different-seasons/' | relative_url }}">Same Tree, Different Seasons: Growing Through Change</a></h3><p>A reflection on adaptability, resilience and staying rooted in your values through life's changing seasons.</p><a class="text-link" href="{{ '/blogs/same-tree-different-seasons/' | relative_url }}">Read thought →</a></article>
    <article class="content-card"><span class="domain-label">LEADERSHIP &amp; MINDSET / CUSTOMER-CENTRIC THINKING</span><h3><a href="{{ '/blogs/customer-obsession/' | relative_url }}">Customer-Centric Thinking: The Foundation of Great Leadership and Architecture</a></h3><p>Understand people, work backwards from meaningful outcomes, earn trust and create lasting value.</p><a class="text-link" href="{{ '/blogs/customer-obsession/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">REFLECTION / VISION &amp; SELF-LEADERSHIP</span><h3><a href="{{ '/blogs/keep-your-eyes-on-the-horizon/' | relative_url }}">Keep Your Eyes on the Horizon: The Leadership Power of Unbreakable Focus</a></h3><p>A reflection on long-term vision, intentional priorities, resilience through change and the discipline to stay focused on what matters.</p><a class="text-link" href="{{ '/blogs/keep-your-eyes-on-the-horizon/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">REFLECTION / TIME &amp; SELF-LEADERSHIP</span><h3><a href="{{ '/blogs/the-value-of-time/' | relative_url }}">The Value of Time: Invest Today in the Life You Want Tomorrow</a></h3><p>A reflection on using time intentionally, learning from yesterday, making today count and planting the seeds for tomorrow.</p><a class="text-link" href="{{ '/blogs/the-value-of-time/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">REFLECTION / COURAGE &amp; PERSONAL GROWTH</span><h3><a href="{{ '/blogs/courage-to-grow-despite-fear/' | relative_url }}">Courage Is Choosing to Grow Despite Fear</a></h3><p>A reflection on finding courage in uncertainty, stepping outside your comfort zone and becoming stronger, wiser and braver through everyday choices.</p><a class="text-link" href="{{ '/blogs/courage-to-grow-despite-fear/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">REFLECTION / PERSONAL GROWTH</span><h3><a href="{{ '/blogs/life-is-a-staircase/' | relative_url }}">Life Is a Staircase: Experience, Experiment and Expectation</a></h3><p>A gentle reminder that yesterday's lessons, today's small experiments and tomorrow's hopes are connected — and progress happens one step at a time.</p><a class="text-link" href="{{ '/blogs/life-is-a-staircase/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">REFLECTION / SELF-LEADERSHIP</span><h3><a href="{{ '/blogs/when-life-changes-the-plan/' | relative_url }}">When Life Changes the Plan: Learning to Let Go and Move Forward</a></h3><p>A human reflection on unexpected change, the things we cannot control, and the quiet work of leading ourselves through uncertainty.</p><a class="text-link" href="{{ '/blogs/when-life-changes-the-plan/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">REFLECTION / MINDSET &amp; PERSONAL GROWTH</span><h3><a href="{{ '/blogs/three-mindsets-rock-river-fire/' | relative_url }}">Three Mindsets That Shape Your Journey: Rock, River and Fire</a></h3><p>Explore the stability to stand firm, the adaptability to keep moving and the courage to create meaningful transformation.</p><a class="text-link" href="{{ '/blogs/three-mindsets-rock-river-fire/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">REFLECTION / RESILIENCE</span><h3><a href="{{ '/blogs/the-broken-pencil/' | relative_url }}">The Broken Pencil: Let Life Sharpen You</a></h3><p>Sometimes, what feels like breaking you is actually shaping you. A reflection on resilience, difficult experiences and personal growth.</p><a class="text-link" href="{{ '/blogs/the-broken-pencil/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">REFLECTION / SELF-LEADERSHIP</span><h3><a href="{{ '/blogs/be-valuable-not-available/' | relative_url }}">Be Valuable, Not Available: The Art of Protecting Your Time, Energy and Priorities</a></h3><p>A reflection on knowing your worth, setting healthy boundaries, protecting your time and leading with intention.</p><a class="text-link" href="{{ '/blogs/be-valuable-not-available/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">REFLECTION / SELF-LEADERSHIP</span><h3><a href="{{ '/blogs/discipline-the-quiet-advantage/' | relative_url }}">Discipline: The Quiet Advantage That Sets Us Apart</a></h3><p>A reflection on consistency, self-leadership and the quiet power of discipline in personal growth and leadership.</p><a class="text-link" href="{{ '/blogs/discipline-the-quiet-advantage/' | relative_url }}">Read the article →</a></article>
    <article class="content-card"><span class="domain-label">REFLECTION / RESILIENCE</span><h3><a href="{{ '/blogs/its-okay-to-rest-during-the-storms-of-life/' | relative_url }}">It’s Okay to Rest During the Storms of Life</a></h3><p>A reminder that pausing during difficult seasons is not giving up. Rest, protect your energy and trust that you can begin again.</p><a class="text-link" href="{{ '/blogs/its-okay-to-rest-during-the-storms-of-life/' | relative_url }}">Read the article →</a></article>
  </section>

  <section class="section article-library" id="all-articles">
    <p class="eyebrow">THE ARTICLE LIBRARY</p>
    <h2>Explore all articles<span>.</span></h2>
    <p class="section-lede">Search the collection or narrow it down to a knowledge pillar.</p>
    <div class="article-controls">
      <label class="article-search"><span class="visually-hidden">Search articles</span><input id="article-search" type="search" placeholder="Search articles by title or keyword..." autocomplete="off"></label>
      <label class="article-filter-label">Pillar
        <select id="article-pillar">
          <option value="all">All pillars</option>
          <option value="artificial-intelligence">Artificial Intelligence</option>
          <option value="ai-engineering">AI Engineering</option>
          <option value="ai-system-design">AI &amp; Cloud-Native System Architecture</option>
          <option value="enterprise-ai-architecture">Enterprise AI Architecture</option>
          <option value="forward-deployed-engineering">Forward Deployed Engineering</option>
          <option value="leadership-and-mindset">Leadership &amp; Mindset</option>
        </select>
      </label>
      <label class="article-filter-label">Sort
        <select id="article-sort">
          <option value="az">Title: A–Z</option>
          <option value="za">Title: Z–A</option>
        </select>
      </label>
    </div>
    <p class="article-result-count" id="article-result-count" aria-live="polite"></p>
    <div class="article-results-grid" id="article-results">
      {% assign blog_pages = site.pages | where_exp: "item", "item.url contains '/blogs/'" | sort: "title" %}
      {% for post in blog_pages %}
        {% if post.url != '/blogs/' and post.title %}
          {% assign pillar = post.primary_pillar | default: "artificial-intelligence" %}
          {% assign pillar_values = post.pillars | join: "|" %}
          {% if pillar_values == empty %}
            {% assign pillar_values = pillar %}
            {% if post.content contains "02 / AI ENGINEERING" %}{% assign pillar = "ai-engineering" %}
            {% elsif post.content contains "03 / AI SYSTEM DESIGN" or post.content contains "SYSTEM DESIGN &amp; CLOUD" %}{% assign pillar = "ai-system-design" %}
            {% elsif post.content contains "04 / ENTERPRISE" %}{% assign pillar = "enterprise-ai-architecture" %}
            {% elsif post.content contains "05 / FORWARD DEPLOYED" %}{% assign pillar = "forward-deployed-engineering" %}
            {% elsif post.content contains "06 / LEADERSHIP" or post.content contains "LEADERSHIP &amp; MINDSET" %}{% assign pillar = "leadership-and-mindset" %}
            {% endif %}
            {% assign pillar_values = pillar %}
          {% endif %}
          <a class="article-result-card" href="{{ post.url | relative_url }}" data-title="{{ post.title | escape }}" data-search="{{ post.title | append: ' ' | append: post.description | append: ' ' | append: post.content | strip_html | strip_newlines | escape }}" data-pillar="{{ pillar_values }}">
            <span class="domain-label">{{ pillar | replace: '-', ' ' | upcase }}</span>
            <h3>{{ post.title | escape }}</h3>
            {% if post.description %}<p>{{ post.description | strip_html | escape }}</p>{% endif %}
            <span class="text-link">Read article →</span>
          </a>
        {% endif %}
      {% endfor %}
    </div>
    <nav class="article-pagination" id="article-pagination" aria-label="Article pages" hidden>
      <button type="button" id="article-prev" class="pagination-button">← Previous</button>
      <div id="article-page-numbers" class="pagination-numbers" aria-label="Page numbers"></div>
      <button type="button" id="article-next" class="pagination-button">Next →</button>
    </nav>
  </section>
  <script src="{{ '/assets/js/blog-pagination.js' | relative_url }}" defer></script>
</section>

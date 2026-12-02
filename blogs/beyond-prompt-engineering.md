---
layout: default
title: "What Is AI Engineering?"
description: "A practical look at what it takes to turn an impressive AI response into a useful, dependable application."
permalink: /blogs/beyond-prompt-engineering/
---

<article class="page-shell">
  <p class="eyebrow">02 / AI ENGINEERING</p>
  <h1 class="page-title">What Is AI Engineering?<span>.</span></h1>
  <p class="page-lede">Writing a good prompt is a useful starting point. Building something people can rely on takes a much broader kind of engineering.</p>

  <p>It is easy to be impressed by what an AI model can do. Ask a question and it can explain a difficult idea, summarise a long document, help write code or suggest a way forward. A few thoughtful instructions can make the response even better.</p>

  <p>But try taking that same interaction into a real business process. What happens when the answer needs to come from an approved source? What if the model gets something wrong? What if it needs to call another system, handle a failed service, protect confidential information or explain why it gave a particular answer?</p>

  <p>Those are not prompt-writing questions. They are engineering questions.</p>

  <p>That distinction is becoming important as organisations move from experimenting with AI to putting it into products, platforms and everyday workflows. The interesting work is no longer only about getting a model to respond. It is about making the whole solution useful, safe and dependable.</p>

  <h2>1. What do we mean by AI Engineering?</h2>

  <p>AI Engineering is the work of designing, building, integrating, testing, deploying and improving applications that use AI. It brings together software engineering, data, machine learning, architecture, security and operations.</p>

  <p>Think of it this way: a language model is one component. An AI application is the system built around that component.</p>

  <p>Depending on the use case, that system may include:</p>

  <ul>
    <li><strong>A model</strong> that understands or generates content.</li>
    <li><strong>Prompts and context</strong> that help the model understand the task and the information it should use.</li>
    <li><strong>Data and retrieval</strong> to find relevant information from documents, knowledge bases or other sources.</li>
    <li><strong>Orchestration</strong> to manage the steps, tools and decisions involved in a workflow.</li>
    <li><strong>APIs and integrations</strong> to connect the application to existing services and business systems.</li>
    <li><strong>Evaluation and testing</strong> to check whether the system is doing the right thing, not merely returning a response.</li>
    <li><strong>Security and operations</strong> to protect information and keep the application observable, reliable and cost-aware.</li>
  </ul>

  <p>Not every application needs every component. A small summarisation feature may be relatively simple. An AI assistant that works across enterprise systems will need considerably more thought. The engineering starts with understanding the problem and choosing only what the solution needs.</p>

  <h2>2. Why do we need it?</h2>

  <p>A prototype can look convincing in a short demonstration. Production is less forgiving.</p>

  <p>A model may give a confident answer that is incomplete or incorrect. It may interpret the same question differently depending on the context. A connected tool may be unavailable. A user may try to access information they are not entitled to see. And as usage grows, response time and model costs can become real concerns.</p>

  <p>AI Engineering addresses these issues as part of the design, rather than treating them as problems to solve after launch.</p>

  <p>It helps teams ask practical questions early:</p>

  <ul>
    <li>How will we know whether an answer is good enough?</li>
    <li>What information is the model allowed to use?</li>
    <li>What should happen when the model is unsure or a service fails?</li>
    <li>Which actions need a person's approval?</li>
    <li>How will we monitor quality, security, latency and cost over time?</li>
  </ul>

  <p>The aim is not to remove every uncertainty from AI. That would be unrealistic. The aim is to understand where uncertainty exists and design the right checks and boundaries around it.</p>

  <h2>3. Where is AI Engineering useful?</h2>

  <p>It can be applied wherever people need help working with information, recognising patterns, understanding language or coordinating tasks. That includes customer service, healthcare administration, retail, manufacturing, insurance, software development and many other areas.</p>

  <p>Banking offers a useful example because it combines rich information, complex processes and a strong need for control.</p>

  <p>Imagine a colleague helping a customer choose a savings account. The customer describes what they need in everyday language. An AI-enabled application could interpret the request, find relevant product details from approved sources and explain the options in a clear way. It might also help the colleague navigate the next steps in the application.</p>

  <p>Behind that apparently simple interaction, the solution needs to retrieve current product information, respect the colleague's access rights, protect customer data and connect to the bank's existing services. If a regulated check or formal decision is required, that must remain within the bank's authorised process.</p>

  <p>The same pattern applies elsewhere: AI can make an existing process easier to navigate, but it should not quietly bypass the controls that make the process trustworthy.</p>

  <h2>4. When should we use AI — and when should we not?</h2>

  <p>AI is not the answer to every problem. Sometimes the best engineering decision is not to use it.</p>

  <p>If we need to calculate an EMI, validate a date of birth or apply a clearly defined eligibility rule, traditional code is usually the better choice. It is predictable, easy to test and straightforward to explain.</p>

  <p>AI becomes more useful when the task involves interpreting language, extracting meaning from unstructured documents, searching across large collections of information or responding to requests that arrive in many different forms.</p>

  <p>For example:</p>

  <ul>
    <li><strong>Calculate a loan repayment:</strong> use deterministic code.</li>
    <li><strong>Check whether a date is valid:</strong> use a business rule.</li>
    <li><strong>Find the relevant clauses in a long policy document:</strong> consider search and RAG.</li>
    <li><strong>Understand a customer's free-text request:</strong> an AI model may help interpret intent.</li>
    <li><strong>Complete a multi-step task across approved services:</strong> consider workflow orchestration or an agent, with clear permissions and controls.</li>
  </ul>

  <p>A useful design principle is to keep predictable decisions in predictable code. Bring in AI where interpretation or generation adds real value, and combine the two when the problem calls for it.</p>

  <h2>5. Who makes AI Engineering happen?</h2>

  <p>There is no single job title that owns all of this. AI Engineering is a team effort, and the mix of skills depends on the size and complexity of the solution.</p>

  <ul>
    <li><strong>AI and software engineers</strong> build the application, work with models and connect the pieces.</li>
    <li><strong>Data and ML engineers</strong> look after data pipelines, model development and the quality of the information being used.</li>
    <li><strong>Solution and AI architects</strong> shape the end-to-end design, integration choices, quality attributes and technology boundaries.</li>
    <li><strong>Security, risk and compliance specialists</strong> help ensure that the solution protects data and operates within the right policies.</li>
    <li><strong>QA and evaluation engineers</strong> test application behaviour, model quality, edge cases and safety.</li>
    <li><strong>Product owners and domain experts</strong> keep the team focused on the problem users actually need solved.</li>
  </ul>

  <p>For architects in particular, the conversation changes once AI enters the design. Choosing a model is only one decision. We also need to think about data boundaries, identity, retrieval, orchestration, failure handling, audit trails, evaluation and the experience when the AI cannot help.</p>

  <p>That is where architecture connects the technical choices to the business outcome.</p>

  <h2>6. What does an AI Engineer actually do?</h2>

  <p>An AI Engineer turns AI capabilities into software that solves a real problem. The role sits at the intersection of application development, data, model integration and production engineering. It is not simply about writing prompts or training a model.</p>

  <p>The exact responsibilities vary by organisation, but an AI Engineer may:</p>

  <ul>
    <li><strong>Understand the use case:</strong> work with product owners and domain experts to clarify the user need, expected outcome and constraints.</li>
    <li><strong>Choose and integrate models:</strong> evaluate suitable foundation models, connect to model APIs or deployed models, and manage prompts, context and model parameters.</li>
    <li><strong>Build the application:</strong> develop services, APIs and user-facing capabilities that bring the model into an existing product or workflow.</li>
    <li><strong>Work with enterprise data:</strong> build retrieval pipelines, use embeddings and vector search where appropriate, and make sure answers are grounded in authorised information.</li>
    <li><strong>Implement tools and workflows:</strong> connect approved tools and services, manage orchestration and define when a person must review or approve an action.</li>
    <li><strong>Evaluate and improve quality:</strong> create test datasets, assess relevance and factual grounding, test edge cases and reduce issues such as hallucinations.</li>
    <li><strong>Build for production:</strong> address security, privacy, resilience, latency, cost, monitoring, logging and ongoing maintenance.</li>
  </ul>

  <p>In practice, an AI Engineer spends time writing and reviewing code, experimenting with models, debugging retrieval or integration issues, analysing evaluation results and working with other disciplines. The role requires curiosity and experimentation, but also the discipline to make sensible engineering trade-offs.</p>

  <p>It is also worth distinguishing the role from related disciplines. A Machine Learning Engineer may focus more deeply on training, fine-tuning and serving models. A Data Engineer builds and maintains data pipelines. An AI Engineer often concentrates on using existing models and combining them with data, software and business workflows to deliver a complete application. There is overlap, and the boundaries differ between organisations.</p>

  <h2>7. How do we build an AI application?</h2>

  <p>Let's take a small example: an internal banking knowledge assistant that helps employees find answers in approved account-opening policies.</p>

  <h3>Start with the question, not the model</h3>
  <p>First, understand who will use the assistant and what they need to do. Decide which documents are trusted, what a useful answer looks like and which questions should be handed to a person. This gives the team a way to judge whether the solution is working.</p>

  <h3>Prepare the information</h3>
  <p>The policy documents need to be collected, checked and prepared for search. They may be split into meaningful sections and indexed so that relevant passages can be found when a question arrives. This is often part of a Retrieval-Augmented Generation (RAG) design.</p>

  <h3>Connect the model to the right context</h3>
  <p>When an employee asks a question, the application searches the approved knowledge base and provides useful passages to the model. The model then drafts an answer using that context. The application should make it possible to trace the answer back to its source, rather than asking employees to trust an unsupported response.</p>

  <h3>Put boundaries around the workflow</h3>
  <p>The application needs authentication and access checks. It should only retrieve information the employee is allowed to see. If the assistant later connects to other systems or tools, each action should have a clear purpose and narrowly defined permissions.</p>

  <h3>Test the behaviour, not just the connection</h3>
  <p>A successful API call does not prove that the assistant is useful. Test questions with known answers. Check whether the right passages were retrieved, whether the response is supported by those passages and whether the assistant admits when it cannot find enough information. Include ambiguous questions, outdated documents and attempts to access restricted information.</p>

  <h3>Monitor it after release</h3>
  <p>Once people start using the assistant, monitor response quality, retrieval performance, latency, errors and cost. Review feedback and update the knowledge base as policies change. A system that was useful on launch day still needs care as the business and its information evolve.</p>

  <p>This is the part that is easy to miss when we focus only on prompts: the model is one step in a longer journey, from understanding a need to operating a solution responsibly.</p>

  <h2>Putting the pieces together</h2>

  <p>At a high level, our knowledge assistant might look like this:</p>

  <blockquote>
    <strong>Employee → Application → Retrieval from approved policies → Language model → Checked answer with source references</strong>
  </blockquote>

  <p>Identity and access management, security, evaluation, monitoring and audit logging support the flow throughout. The exact architecture will vary, but the principle stays the same: the model should work within a system designed around the needs and constraints of the organisation.</p>

  <h2>Where can you start?</h2>

  <p>You do not need to build a complex agent on day one. Start with a small problem and learn the engineering behind it.</p>

  <ol>
    <li>Understand the basics of LLMs, tokens, context windows and inference.</li>
    <li>Build a small application that calls a model and handles its response.</li>
    <li>Add retrieval so the application can use a set of trusted documents.</li>
    <li>Measure answer quality and test cases where the system should not answer.</li>
    <li>Introduce tools or agent workflows only when the use case genuinely needs them.</li>
    <li>Add security, monitoring and deployment practices as the application grows.</li>
  </ol>

  <p>Building something small, seeing where it falls short and improving it is often a better teacher than trying to learn every framework at once.</p>

  <h2>One thought to take away</h2>

  <p>Prompt engineering has an important place. A well-framed prompt can make an interaction clearer and more useful. But it is only one part of the work.</p>

  <p>The bigger challenge is building applications that use AI in the right place, draw on trustworthy information, work with existing systems and behave responsibly when things do not go as expected.</p>

  <p>That is what makes AI Engineering interesting to me. It brings together the creativity of AI with the discipline of engineering. And it shifts the question from “What can this model generate?” to “What useful problem can we solve, and how do we make the solution dependable?”</p>

  <blockquote>
    <strong>Beyond writing prompts, the real opportunity is to engineer AI systems that people can trust and use.</strong>
  </blockquote>

  <p><a class="text-link" href="{{ '/blogs/' | relative_url }}">← Back to all blogs</a></p>
</article>

# **AI System Design Problems**

# **1. Generative AI and LLM System Design**

High priority

| #  | System design problem                      | Key architecture concepts                            |
| -- | ------------------------------------------ | ---------------------------------------------------- |
| 1  | Design ChatGPT                             | LLM, prompt management, context, streaming           |
| 2  | Design an Enterprise AI Chatbot            | Authentication, LLM gateway, conversation management |
| 3  | Design a Multi-Tenant LLM Platform         | Tenant isolation, quotas, model routing              |
| 4  | Design an LLM API Gateway                  | Rate limiting, routing, retries, fallbacks           |
| 5  | Design a Model Serving Platform            | GPU orchestration, inference, autoscaling            |
| 6  | Design a Token Management System           | Token counting, context windows, cost management     |
| 7  | Design a Prompt Management Platform        | Versioning, templates, evaluation                    |
| 8  | Design a Conversation Memory System        | Short-term and long-term memory                      |
| 9  | Design a Streaming AI Response System      | SSE, WebSockets, incremental generation              |
| 10 | Design a Multi-Model AI Platform           | OpenAI/Claude/open-source model abstraction          |
| 11 | Design an AI Content Generation Platform   | Prompt orchestration, moderation, caching            |
| 12 | Design an AI Document Summarisation System | Document ingestion, chunking, LLM inference          |

# **2. Retrieval-Augmented Generation (RAG)**

Very high priority

| #  | System design problem                  | Key architecture concepts              |
| -- | -------------------------------------- | -------------------------------------- |
| 13 | Design an Enterprise RAG Platform      | Embeddings, vector DB, retrieval       |
| 14 | Design a PDF Question Answering System | Parsing, chunking, retrieval           |
| 15 | Design a Banking Knowledge Assistant   | Policies, procedures, access controls  |
| 16 | Design a Semantic Search Engine        | Embeddings, similarity search          |
| 17 | Design a Hybrid Search System          | BM25 + vector search                   |
| 18 | Design a Document Ingestion Pipeline   | OCR, metadata, indexing                |
| 19 | Design a Real-Time RAG System          | Incremental indexing, event processing |
| 20 | Design a Multi-Tenant RAG System       | Tenant isolation, metadata filters     |
| 21 | Design a Graph RAG System              | Knowledge graphs, entity relationships |
| 22 | Design a RAG Evaluation Platform       | Recall, precision, faithfulness        |
| 23 | Design a RAG Caching System            | Semantic caching, invalidation         |
| 24 | Design a Secure RAG Platform           | RBAC, ABAC, document-level security    |

# **3. Agentic AI System Design**

Very high priority

| #  | System design problem                        | Key architecture concepts                 |
| -- | -------------------------------------------- | ----------------------------------------- |
| 25 | Design an Autonomous AI Agent                | Planning, reasoning, tool execution       |
| 26 | Design a Multi-Agent System                  | Agent collaboration, delegation           |
| 27 | Design an AI Agent Orchestrator              | State machines, workflow orchestration    |
| 28 | Design a Human-in-the-Loop AI System         | Approval, escalation, audit               |
| 29 | Design a Secure AI Agent Platform            | Identity, authorization, tool permissions |
| 30 | Design an AI Agent Memory System             | Episodic, semantic, working memory        |
| 31 | Design an AI Tool Calling Framework          | Tool registry, schemas, execution         |
| 32 | Design an AI Workflow Automation Platform    | DAG, retries, compensation                |
| 33 | Design a Long-Running AI Agent               | Checkpointing, persistence, recovery      |
| 34 | Design an Agent Observability Platform       | Traces, reasoning steps, tool monitoring  |
| 35 | Design an Agent Evaluation Framework         | Task success, accuracy, safety            |
| 36 | Design a Multi-Agent Customer Service System | Routing, specialist agents, escalation    |

# **4. Banking and Financial Services AI**

Especially relevant for banking architecture interviews

| #  | System design problem                           | Key architecture concepts                  |
| -- | ----------------------------------------------- | ------------------------------------------ |
| 37 | Design an AI-Powered Customer Onboarding System | KYC, OCR, decisioning, agent orchestration |
| 38 | Design an AI KYC Verification Platform          | Identity verification, fraud detection     |
| 39 | Design an AI Fraud Detection System             | ML, streaming, anomaly detection           |
| 40 | Design an AI-Powered AML Monitoring System      | Transaction monitoring, graph analytics    |
| 41 | Design an AI Credit Decisioning Platform        | Risk models, explainability                |
| 42 | Design an AI Banking Customer Assistant         | RAG, customer context, secure APIs         |
| 43 | Design an AI Financial Advisor                  | Portfolio context, guardrails              |
| 44 | Design an AI Payments Investigation System      | Payment events, investigation agents       |
| 45 | Design an AI Dispute Resolution System          | Document analysis, workflow automation     |
| 46 | Design an AI Regulatory Compliance Assistant    | Policy RAG, auditability                   |
| 47 | Design an AI Contact Centre                     | Speech-to-text, LLM, CRM integration       |
| 48 | Design an AI Loan Processing Platform           | Document intelligence, underwriting        |
| 49 | Design an AI Personalisation Engine             | Customer segmentation, recommendations     |
| 50 | Design an AI Operational Risk Platform          | Risk detection, evidence, reporting        |

# **5. Machine Learning System Design**

| #  | System design problem                       | Key architecture concepts            |
| -- | ------------------------------------------- | ------------------------------------ |
| 51 | Design a Recommendation Engine              | Collaborative filtering, ranking     |
| 52 | Design a Real-Time Fraud Detection Engine   | Feature stores, streaming inference  |
| 53 | Design a Credit Scoring System              | Classification, model explainability |
| 54 | Design a Customer Churn Prediction System   | Feature engineering, batch scoring   |
| 55 | Design a Personalisation Platform           | Real-time user profiles              |
| 56 | Design an Anomaly Detection System          | Statistical models, ML               |
| 57 | Design a Dynamic Pricing Engine             | Optimisation, predictive models      |
| 58 | Design a Search Ranking System              | Learning to rank                     |
| 59 | Design a Feature Store                      | Online/offline features              |
| 60 | Design a Real-Time Model Inference Platform | Low latency, scaling, model serving  |

# **6. Enterprise AI Platform and MLOps**

| #  | System design problem                 | Key architecture concepts                   |
| -- | ------------------------------------- | ------------------------------------------- |
| 61 | Design an Enterprise AI Platform      | Model gateway, security, governance         |
| 62 | Design an LLMOps Platform             | Model lifecycle, evaluation, deployment     |
| 63 | Design an AI Model Registry           | Versioning, lineage, approvals              |
| 64 | Design an AI Model Monitoring System  | Drift, latency, quality                     |
| 65 | Design an AI Governance Platform      | Policies, risk classification, controls     |
| 66 | Design an AI Guardrails Platform      | Input/output validation, PII filtering      |
| 67 | Design an AI Cost Management Platform | Token usage, budgets, chargeback            |
| 68 | Design an AI Experimentation Platform | A/B testing, evaluation                     |
| 69 | Design an AI Data Governance Platform | Data lineage, consent, retention            |
| 70 | Design an AI Resilience Platform      | Failover, circuit breakers, fallback models |

# **7. Advanced AI Architecture Problems**

| #  | System design problem                       | Key architecture concepts                    |
| -- | ------------------------------------------- | -------------------------------------------- |
| 71 | Design a Multimodal AI Platform             | Text, images, audio, video                   |
| 72 | Design a Voice AI Assistant                 | ASR, LLM, TTS, streaming                     |
| 73 | Design an AI Document Intelligence Platform | OCR, extraction, classification              |
| 74 | Design an AI Knowledge Graph                | Entities, relationships, graph traversal     |
| 75 | Design a Federated AI Platform              | Distributed learning, privacy                |
| 76 | Design a Privacy-Preserving AI System       | PII, encryption, data minimisation           |
| 77 | Design an AI Decision Intelligence Platform | Rules + ML + LLM                             |
| 78 | Design an AI Digital Twin                   | Simulation, prediction, feedback             |
| 79 | Design an AI Search and Research Assistant  | Search, retrieval, synthesis                 |
| 80 | Design an AI Software Engineering Assistant | Code generation, repository context, testing |

# **8. Most important problems for Principal / Lead AI Solution Architect interviews**

I would prioritise these 15 problems. They test architecture decisions, integration, non-functional requirements, security, resilience, governance and business outcomes—not just knowledge of LLMs.

| Priority | Problem                           | What you should demonstrate                   |
| -------- | --------------------------------- | --------------------------------------------- |
| 1        | Enterprise RAG Platform           | End-to-end architecture and retrieval quality |
| 2        | Agentic AI Banking Onboarding     | Agents, workflows, human approval             |
| 3        | Enterprise LLM Gateway            | Multi-model routing, security, resilience     |
| 4        | Secure Multi-Agent Platform       | Identity, tool authorisation, isolation       |
| 5        | AI Fraud Detection                | Streaming, ML inference, low latency          |
| 6        | Banking Knowledge Assistant       | RAG, access control, citations                |
| 7        | Human-in-the-Loop Decision Engine | Explainability, audit, escalation             |
| 8        | Enterprise AI Governance Platform | Risk controls, policy enforcement             |
| 9        | AI Model Evaluation Platform      | Quality, safety, regression testing           |
| 10       | AI Cost Optimisation Platform     | Token economics, caching, model selection     |
| 11       | AI Payments Investigation         | Event-driven architecture and agent workflows |
| 12       | Multi-Tenant AI Platform          | Scalability and tenant isolation              |
| 13       | AI Document Intelligence          | OCR, extraction and validation                |
| 14       | AI Resilience Architecture        | Provider failures, fallback, circuit breakers |
| 15       | AI Customer Service Platform      | Omnichannel integration and personalisation   |

# **9. Architecture template to use for every AI system design**

For each problem, prepare the following 12 sections. This is what will make your answers suitable for senior architecture interviews.

1. **Problem statement:** Business problem and objectives.
2. **Functional requirements:** What the system must do.
3. **Non-functional requirements:** Availability, latency, scalability, security, throughput.
4. **Capacity estimation:** Users, requests/sec, tokens/sec, data volume.
5. **High-level architecture:** Components and interactions.
6. **Detailed design:** APIs, services, databases, queues and integration.
7. **AI/ML architecture:** Model selection, prompts, embeddings, RAG, agents.
8. **Data architecture:** Ingestion, storage, retrieval and lifecycle.
9. **Security:** Authentication, authorisation, encryption, PII and isolation.
10. **Resilience:** Retries, idempotency, circuit breakers, fallbacks and DR.
11. **Observability and governance:** Monitoring, evaluation, audit and explainability.
12. **Trade-offs:** Build vs buy, RAG vs fine-tuning, agents vs workflows, cloud vs on-premises.

# **10. Recommended 30-day preparation sequence**

| Week   | Focus                   | Problems to complete                                                                         |
| ------ | ----------------------- | -------------------------------------------------------------------------------------------- |
| Week 1 | LLM + RAG               | ChatGPT, Enterprise RAG, Banking Knowledge Assistant, Semantic Search, Document Intelligence |
| Week 2 | Agentic AI              | Autonomous Agent, Multi-Agent, Agent Orchestrator, Human-in-the-Loop, Secure Agent           |
| Week 3 | Banking AI              | AI Onboarding, Fraud Detection, AML, Credit Decisioning, Payments Investigation              |
| Week 4 | Enterprise Architecture | LLM Gateway, AI Governance, Model Monitoring, Cost Optimisation, AI Resilience               |

## **My recommendation**

For your transition towards Principal / Lead AI Solution Architect in banking, build a portfolio of **10 detailed AI system design blogs**.

I would start in this order:

1. Enterprise RAG Architecture
2. Agentic AI Banking Customer Onboarding
3. Enterprise LLM Gateway
4. Secure Multi-Agent Architecture
5. Human-in-the-Loop Decision Engine
6. AI Fraud Detection
7. Banking AI Knowledge Assistant
8. Enterprise AI Governance
9. AI Model Evaluation Platform
10. AI Payments Investigation

For each blog, include:

- Architecture diagram.
- Component-level design.
- API contracts and data models.
- Sequence diagrams.
- Database and technology choices.
- Scalability and capacity estimation.
- Security and regulatory controls.
- Failure scenarios and recovery.
- Architecture trade-offs.


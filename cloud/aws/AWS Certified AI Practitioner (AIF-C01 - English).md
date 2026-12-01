# AWS Certified AI Practitioner Exam version CO1

## Introduction

The AWS Certified AI Practitioner (AIF-C01) exam is designed for individuals who want to demonstrate a foundational understanding of AI concepts and AWS AI tools. This certification focuses on practical business applications of AI.

The exam also validates a candidate's ability to complete the following tasks:

Describe AI, ML, and generative AI (GenAI) concepts, methods, and strategies in general and on AWS.

Identify the appropriate use of AI/ML and GenAI technologies to solve business problems.

Determine the correct types of AI/ML technologies to apply to specific use cases.

Use AI, ML, and GenAI technologies responsibly.

## Recommended AWS knowledge

The target candidate should have the following AWS knowledge:

Familiarity with the core AWS services (for example, Amazon EC2, Amazon S3, AWS Lambda, Amazon Bedrock, and Amazon SageMaker AI) and AWS core services use cases

Familiarity with the AWS shared responsibility model for security and compliance in the AWS Cloud

Familiarity with AWS Identity and Access Management (IAM) for securing and controlling access to AWS resources

Familiarity with AWS service pricing models.

## Exam Domains

The exam has the following content domains and weightings:

### Content Domain 1: Fundamentals of AI and ML (20% of scored content)
#### 1.1: Explain basic AI concepts and terminologies.

Objectives:

Define basic AI terms (for example, AI, ML, deep learning, neural networks, computer vision, natural language processing [NLP], model, algorithm, training and inferencing, bias, fairness, fit, large language model [LLM], generative AI [GenAI], agentic AI).

Describe the similarities and differences between AI, ML, GenAI, deep learning, and agentic AI.

Describe various types of inferencing (for example, batch, real-time, asynchronous, serverless).

Describe the different types of data in AI models (for example, labeled and unlabeled, tabular, time-series, image, text, structured and unstructured).

Describe different types of AI/ML learning (for example, supervised learning, unsupervised learning, reinforcement learning methods).

#### 1.2: Identify practical use cases for AI.

Objectives:

Recognize applications where AI/ML can provide value (for example, assist human decision making, solution scalability, automation).

Determine when AI/ML solutions are not appropriate (for example, cost-benefit analyses, situations when a specific outcome is needed instead of a prediction).

Select the appropriate AI/ML techniques for specific use cases (for example, regression, classification, clustering).

Identify examples of real-world AI applications (for example, computer vision, NLP, speech recognition, recommendation systems, fraud detection, forecasting, knowledge bases, agentic AI).

Explain the capabilities of AWS managed AI/ML services (for example, Amazon SageMaker AI, Amazon Transcribe, Amazon Translate, Amazon Comprehend, Amazon Lex, Amazon Polly).

Identify when traditional ML models or foundation models (FMs) are appropriate for a specific use case (for example, based on regulatory concerns, explainability requirements, operational constraints).

#### 1.3: Describe the AI/ML development lifecycle.

Objectives:

Describe and differentiate components of an AI/ML pipeline.

Describe sources of FM models (for example, open source pre-trained models, training custom models).

Describe methods to use a model in production (for example, managed API service, self-hosted API).

Identify relevant AWS services and features for each stage of an AI/ML pipeline (for example, Amazon Bedrock, Amazon Quick, Kiro, SageMaker AI).

Describe fundamental concepts of ML operations (MLOps) (for example, experimentation, repeatable processes, scalable systems, managing technical debt, achieving production readiness, model monitoring, model re-training).

Describe model performance metrics (for example, accuracy, precision, recall, F1 score) and business metrics (for example, cost per user, development costs, customer feedback, return on investment [ROI]) to evaluate ML models.

### Content Domain 2: Fundamentals of GenAI (24% of scored content)
#### 2.1: Explain the basic concepts of generative AI (GenAI).

Objectives:

Define foundational GenAI concepts (for example, tokens, chunking, embeddings, vectors, prompt engineering, transformer-based large language models [LLMs], foundation models [FMs], multi-modal models, diffusion models).

Identify potential use cases for GenAI models (for example, image, video, and audio generation; summarization; AI assistants; translation; code generation; customer service agents; search; recommendation engines).

Describe the FM lifecycle (for example, data selection, model selection, pre-training, fine-tuning, evaluation, deployment, feedback).

Describe the token-based pricing model and its effect on cost and performance for inference.

Describe the role of context engineering in FM applications.

Define foundational agentic AI concepts (for example, multi-agent system patterns for complex AI applications, Model Context Protocol [MCP] and its role in connecting agents to external systems, multi-agent communication patterns, memory management, tool usage, and workflow orchestration).

#### 2.2: Understand the capabilities and limitations of GenAI for solving business problems.

Objectives:

Describe the advantages of GenAI (for example, adaptability, responsiveness, conversational capabilities, ability to generate content).

Identify disadvantages of GenAI solutions (for example, hallucinations, interpretability, inaccuracy, nondeterminism).

Identify factors to consider when selecting GenAI models (for example, model types, performance requirements, capabilities, constraints, compliance, cost, latency, model complexity).

Determine business value and metrics for GenAI applications (for example, cross-domain performance, ROI, efficiency, conversion rate, average revenue per user, accuracy, customer lifetime value).


#### 2.3: Describe AWS infrastructure and technologies for building GenAI applications.

Objectives:

Identify AWS services and features to develop GenAI applications (for example, Amazon Bedrock, Amazon SageMaker AI, SageMaker JumpStart, Amazon Quick, Kiro, Strands Agents, Amazon Bedrock AgentCore).

Describe the advantages of using AWS GenAI services to build applications (for example, accessibility, lower barrier to entry, efficiency, cost-effectiveness, speed to market, ability to meet business objectives).

Describe the benefits of AWS infrastructure for GenAI applications (for example, security, compliance, responsibility, safety).

Describe cost tradeoffs of AWS GenAI services (for example, responsiveness, availability, redundancy, performance, regional coverage, token-based pricing, provision throughput, custom models).


### Content Domain 3: Applications of Foundation Models (28% of scored content)

####  3.1: Describe design considerations for applications that use foundation models (FMs).

Objectives:

Identify selection criteria to choose FMs (for example, cost, modality, latency, multi-lingual, model size, model complexity, customization, input/output length, prompt caching).

Describe the effect of inference parameters on model responses (for example, temperature, input/output length).

Define Retrieval Augmented Generation (RAG) and describe its business applications (for example, Amazon Bedrock Knowledge Bases).

Identify AWS services that help store embeddings within vector databases (for example, Amazon OpenSearch Service, Amazon Aurora, Amazon Neptune, Amazon RDS for PostgreSQL).

Explain the cost tradeoffs of various approaches to FM customization (for example, pre-training, fine-tuning, in-context learning, RAG, model distillation).

Define the role of AI agents and describe AI agents' business applications.

#### 3.2: Choose effective prompt engineering techniques.

Objectives:

Define the concepts and constructs of prompt engineering (for example, context, instruction, negative prompts).

Define techniques for prompt engineering (for example, chain-of-thought, zero-shot, single-shot, few-shot, prompt templates).

Identify and describe the benefits and best practices for prompt engineering (for example, response quality improvement, experimentation, guardrails, discovery, specificity and concision, using multiple comments).

Define potential risks and limitations of prompt engineering (for example, exposure, poisoning, hijacking, jailbreaking).

Describe prompt versioning and management strategies that use Amazon Bedrock Prompt Management.

#### 3.3: Describe the training and fine-tuning process for FMs.

Objectives:

Describe the key elements of training an FM (for example, pre-training, fine-tuning, continuous pre-training, distillation).

Define methods for fine-tuning an FM (for example, instruction tuning, adapting models for specific domains, transfer learning, continuous pre-training).

Describe how to prepare data to fine-tune an FM (for example, data curation, governance, size, labeling, representativeness, reinforcement learning from human feedback [RLHF]).

####  3.4: Describe methods to evaluate FM performance.

Objectives:

Determine approaches to evaluate FM performance (for example, human-in-the-loop evaluation, benchmark datasets, Amazon Bedrock Model Evaluation).

Identify relevant metrics to assess FM performance (for example, Recall-Oriented Understudy for Gisting Evaluation [ROUGE], Bilingual Evaluation Understudy [BLEU], BERTScore, LLM-as-a-judge).

Determine whether an FM effectively meets business objectives (for example, productivity, user engagement, task engineering).

Identify approaches to evaluate the performance of applications built with FM (for example, RAG, agents, workflows).

Identify business objective alignment metrics for AI applications (for example, task completion rate, user satisfaction, cost per interaction).

### Content Domain 4: Guidelines for Responsible AI (14% of scored content)

####  4.1: Explain the development of AI systems that are responsible.

Objectives:

Identify features of responsible AI (for example, bias, fairness, inclusivity, robustness, safety, veracity).

Explain how to use tools to identify features of responsible AI (for example, Amazon Bedrock Guardrails).

Define responsible practices to select a model (for example, environmental considerations, sustainability).

Identify legal risks of working with generative AI (GenAI) (for example, intellectual property infringement claims, biased model outputs, loss of customer trust, end user risk, hallucinations).

Identify characteristics of datasets (for example, inclusivity, diversity, curated data sources, balanced datasets).

Describe effects of bias and variance (for example, effects on demographic groups, inaccuracy, overfitting, underfitting).

Describe tools to detect and monitor bias, trustworthiness, and truthfulness (for example, analyzing label quality, human audits, subgroup analysis).

#### 4.2: Recognize the importance of transparent and explainable models.

Objectives:

Describe the differences between models that are transparent and explainable and models that are not transparent and explainable.

Describe tools to identify transparent and explainable models (for example, Amazon SageMaker Model Cards, Amazon Bedrock Model Evaluations, open source models, data, licensing).

Identify tradeoffs between model safety and transparency (for example, measure interpretability and performance).

Describe principles of human-centered design for explainable AI (for example, user-feedback mechanisms, AI decision transparency).

### Content Domain 5: Security, Compliance, and Governance for AI Solutions (14% of scored content)

#### 5.1: Explain methods to secure AI systems.

Objectives:

Identify AWS services and features to secure AI systems (for example, IAM roles, policies, and permissions; encryption; Amazon Macie; AWS PrivateLink; AWS shared responsibility model; Amazon Bedrock AgentCore Identity; Policy in AgentCore; Amazon Bedrock Guardrails).

Describe the concept of source citation and documenting data origins (for example, data lineage, data cataloging, Amazon SageMaker Model Cards).

Describe best practices for secure data engineering (for example, assessing data quality, implementing privacy-enhancing technologies, data access control, data integrity).

Describe security and privacy considerations for AI systems (for example, application security, threat detection, vulnerability management, infrastructure protection, prompt injection, encryption at rest and in transit, data leakage prevention, output filtering and validation, audit trail and logging requirements for AI interactions, toxicity).

Describe hallucination detection methods and grounding techniques to improve output accuracy (for example, Retrieval Augmented Generation [RAG] grounding, output validation, confidence scoring).

#### 5.2: Recognize governance and compliance regulations for AI systems.

Objectives:

Identify AWS services and features to assist with governance and regulation compliance (for example, AWS Config, Amazon Inspector, AWS Artifact, AWS CloudTrail, AWS Trusted Advisor).

Describe data governance strategies (for example, data lifecycles, logging, residency, monitoring, observation, retention).

Describe processes to follow governance protocols (for example, policies, review cadence, review strategies, governance frameworks such as the Generative AI Security Scoping Matrix, transparency standards, team training requirements).

## Question types
The exam contains one or more of the following question types:

Multiple choice: Has one correct response and three incorrect responses (distractors).

Multiple response: Has two or more correct responses out of five or more response options. You must select all the correct responses to receive credit for the question.

Ordering: Has a list of 3–5 responses to complete a specified task. You must select the correct responses and place the responses in the correct order to receive credit for the question.

Matching: Has a list of responses to match with a list of 3–7 prompts. You must match all the pairs correctly to receive credit for the question.

Unanswered questions are scored as incorrect. There is no penalty for guessing. The exam includes 50 questions that affect your score.

Your results for the exam are reported as a scaled score of 100–1,000. The minimum passing score is 700.



References
https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html
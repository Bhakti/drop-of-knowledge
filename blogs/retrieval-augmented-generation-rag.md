---
layout: default
title: "RAG: Retrieval-Augmented Generation — Giving AI the Right Knowledge"
description: "A clear, practical guide to Retrieval-Augmented Generation: what it is, why it matters, when to use it, how it works and the architecture behind enterprise RAG."
permalink: /blogs/retrieval-augmented-generation-rag/
date: 2026-12-09
primary_pillar: artificial-intelligence
latest_pillar: "Artificial Intelligence"
pillars:
  - artificial-intelligence
---

<article class="page-shell">
  <p class="eyebrow">01 / ARTIFICIAL INTELLIGENCE · AI FOUNDATION</p>
  <h1 class="page-title">RAG: Retrieval-Augmented Generation — Giving AI the Right Knowledge<span>.</span></h1>
  <p class="page-lede">How AI can look up useful information before answering — explained through everyday examples and a practical enterprise architecture.</p>

  <figure class="article-cover" style="margin: 2rem 0; overflow: hidden; border-radius: 16px; background: #effaff;">
    <img src="{{ '/assets/images/rag-retrieval-augmented-generation.svg' | relative_url }}" alt="RAG architecture infographic showing knowledge preparation, retrieval and grounded answer generation." loading="eager" style="display: block; width: 100%; height: auto;">
    <figcaption style="margin-top: .6rem; color: #64748b; font-size: .9rem;">A simple view of how RAG prepares knowledge and uses it to answer a question.</figcaption>
  </figure>

  <p>Imagine asking an AI assistant, “What is our bank's latest process for opening a savings account for a minor?”</p>
  <p>The assistant may know a great deal about banking in general. But does it know your organisation's latest policy, the documents required, the approval steps and the exceptions? Unless that information has been provided to it, probably not.</p>
  <p>This is where <strong>Retrieval-Augmented Generation (RAG)</strong> becomes useful. Before the AI writes an answer, the application searches relevant information from trusted sources and gives the useful parts to the language model.</p>
  <p>Think of it as an assistant who does not pretend to remember every document. Instead, it knows where to look, finds the relevant pages and uses them to answer your question.</p>

  <blockquote class="article-highlight"><strong>RAG helps an AI model move from answering only with what it has learned to answering with relevant information it can retrieve when needed.</strong></blockquote>

  <h2>1. WHAT — What is RAG?</h2>
  <p>Retrieval-Augmented Generation is an approach that combines information retrieval with a Large Language Model (LLM). The application first finds information relevant to a user's question, then provides that information to the LLM as context for generating a response.</p>
  <p>In simple terms:</p>
  <p><strong>RAG = Retrieve relevant information + Give it to the LLM + Generate an answer.</strong></p>
  <p>For example, if you ask, “What documents are needed to open a minor's savings account?”, a RAG application might search an approved banking policy, find the section about minor accounts, and give that section to the LLM. The model then explains the requirements in clear language.</p>
  <p>The important point is that <strong>RAG does not retrain the LLM</strong>. It supplies additional information at the time the question is answered. The model uses the question and retrieved context together.</p>

  <h3>RAG compared with a standalone LLM</h3>
  <ul>
    <li><strong>Standalone LLM:</strong> generates an answer from its learned model knowledge and the context included in the prompt.</li>
    <li><strong>LLM with RAG:</strong> can also use relevant information retrieved from external sources, such as company documents or approved knowledge bases.</li>
  </ul>
  <p>RAG does not automatically make an answer correct. If the search finds the wrong document, the source is outdated, or the model misunderstands the retrieved text, the response can still be wrong. Good RAG systems therefore check both the information retrieved and the answer generated.</p>

  <h2>2. WHY — Why do we need RAG?</h2>
  <p>LLMs are useful, but they do not automatically know everything happening inside an organisation. They may not have access to a company's private documents, and their training does not continuously update whenever a policy changes.</p>

  <h3>Access to information that changes</h3>
  <p>Policies, product details, prices, procedures and regulations can change. With RAG, an organisation can update the knowledge sources and refresh the search index without having to retrain the LLM every time a document changes.</p>

  <h3>Use of private and business-specific knowledge</h3>
  <p>A general model may understand what KYC means, but it will not automatically know the latest internal KYC procedure of a particular bank. RAG can connect the application to approved internal knowledge, while respecting the user's access permissions.</p>

  <h3>More grounded answers</h3>
  <p>Instead of asking the model to answer from memory alone, the application can provide relevant passages and ask it to base its response on those passages. This can reduce unsupported answers and make it easier to show where an answer came from.</p>

  <h3>Less need to change the model for every knowledge update</h3>
  <p>When a policy changes, the document can be processed and indexed again. The underlying LLM can remain the same. This separation makes knowledge maintenance more practical.</p>

  <h2>3. WHEN — When should we use RAG?</h2>
  <p>RAG is a good fit when an application needs to answer questions using information that is not reliably available in the LLM itself.</p>
  <ul>
    <li><strong>Internal knowledge assistants:</strong> employees ask questions about company policies, processes and procedures.</li>
    <li><strong>Customer support:</strong> an assistant uses current product guides, service information and approved FAQs.</li>
    <li><strong>Compliance and policy search:</strong> teams find relevant sections in lengthy regulatory or internal documents.</li>
    <li><strong>Technical support:</strong> engineers search runbooks, architecture documents and troubleshooting guides.</li>
    <li><strong>Document-based research:</strong> users ask questions across a collection of reports, contracts or manuals.</li>
  </ul>
  <p><strong>When might RAG not be needed?</strong> If the task is simply to rewrite a paragraph supplied by the user, explain a general concept, or classify a short piece of text, a direct LLM call may be enough. RAG adds components to build and operate, so it should be introduced when access to external knowledge provides real value.</p>

  <h2>4. HOW — How does RAG work?</h2>
  <p>A RAG application has two main activities. First, it prepares the knowledge so that it can be searched. Later, when a person asks a question, it retrieves the useful parts and gives them to the LLM.</p>

  <h3>Part A: Prepare the knowledge (before anyone asks a question)</h3>
  <ol>
    <li><strong>Collect the source information.</strong> This could include PDF files, Word documents, web pages, product guides, approved policies, databases or internal APIs.</li>
    <li><strong>Extract and clean the content.</strong> The application reads the information, removes unnecessary formatting and, where needed, uses OCR to read scanned documents. It can also capture metadata such as document name, owner, version, date and access classification.</li>
    <li><strong>Split documents into chunks.</strong> A long document is divided into smaller, meaningful sections. These sections are called chunks. Instead of searching a whole 200-page manual for every question, the application can find the few passages that are most relevant. Chunk boundaries should preserve meaning; splitting every fixed number of characters is not always ideal.</li>
    <li><strong>Create embeddings.</strong> An embedding model converts each text chunk into a list of numbers called a vector. The vector represents aspects of the text's meaning in a form that a search system can compare.</li>
    <li><strong>Store the chunks and vectors.</strong> The application stores the vectors together with the original text and useful metadata in a vector database or search index. This creates a searchable knowledge base.</li>
  </ol>

  <h3>Part B: Answer a question (when the user needs help)</h3>
  <ol>
    <li><strong>Receive the question.</strong> A user asks something in everyday language, such as “Can a minor open a savings account, and what documents are required?”</li>
    <li><strong>Understand the query for search.</strong> The application may convert the question into an embedding using a compatible embedding model. It can also use keyword search, filters or query rewriting.</li>
    <li><strong>Retrieve relevant chunks.</strong> The search layer finds passages that are likely to answer the question. It may use semantic search, keyword search or a combination called hybrid search.</li>
    <li><strong>Improve the results (optional).</strong> A reranking model can examine the retrieved passages and reorder them so the most useful evidence appears first.</li>
    <li><strong>Build the augmented prompt.</strong> The application combines the user's question with the retrieved passages and instructions for the LLM. For example: “Answer using the supplied policy extracts. If the extracts do not contain the answer, say that the information is not available. Refer to the source.”</li>
    <li><strong>Generate the response.</strong> The LLM uses the question and the supplied context to write a clear response.</li>
    <li><strong>Check and return the answer.</strong> The application can validate citations, check whether the response is supported by the retrieved information, apply safety rules and record the relevant activity for monitoring.</li>
  </ol>

  <p>The result is an answer that can be both conversational and connected to the information the organisation has approved for use.</p>

  <h2>5. RAG ARCHITECTURE — What are the building blocks?</h2>
  <p>RAG is not just an LLM connected to a vector database. It is a set of components that work together. The architecture below separates the work of preparing knowledge from the work of answering questions.</p>

  <h3>Knowledge preparation flow</h3>
  <ol>
    <li><strong>Knowledge sources:</strong> document repositories, databases, websites, internal applications and APIs.</li>
    <li><strong>Ingestion pipeline:</strong> extracts, cleans, classifies and processes the content.</li>
    <li><strong>Chunking:</strong> divides large documents into smaller sections that can be retrieved independently.</li>
    <li><strong>Embedding model:</strong> converts each chunk into a vector representation.</li>
    <li><strong>Vector database or search index:</strong> stores vectors, text and metadata so relevant information can be found later.</li>
  </ol>

  <h3>Question answering flow</h3>
  <ol>
    <li><strong>User interface:</strong> receives the question from a person or an application.</li>
    <li><strong>Query processing:</strong> prepares the question for retrieval, sometimes generating a query embedding or applying filters.</li>
    <li><strong>Retriever:</strong> searches the index and returns relevant passages.</li>
    <li><strong>Reranker:</strong> optionally improves the order of the retrieved passages.</li>
    <li><strong>Prompt orchestration:</strong> combines the question, evidence and instructions into the context sent to the LLM.</li>
    <li><strong>LLM:</strong> generates the response.</li>
    <li><strong>Validation and response:</strong> checks the output where required, includes source references and returns the answer.</li>
  </ol>

  <p><strong>One important architecture decision:</strong> the ingestion pipeline usually runs separately from the live question-answering flow. Documents can be processed when they are added or updated, while user questions can be answered using the prepared index. This avoids rebuilding the entire knowledge base for every question.</p>

  <h3>Where do embeddings and vector databases fit?</h3>
  <p>Imagine searching for “car” in a normal keyword search. It may find documents containing the exact word “car”. But a question about “vehicle financing” may be relevant even if the document uses different words.</p>
  <p>Semantic search helps by comparing vector representations of meaning, not only matching exact words. A vector database stores and searches these representations. Many production systems also combine semantic search with keyword matching, metadata filters and other techniques.</p>

  <h2>6. A practical banking example</h2>
  <p>Let's bring the architecture to life. Imagine a bank wants to help its employees find accurate answers about customer onboarding.</p>
  <p>An employee asks: <em>“What documents are required to open a savings account for a minor?”</em></p>
  <p>The RAG application searches approved onboarding policies and retrieves the passages related to minor accounts, identity documents and any applicable conditions. It then provides those passages to the LLM, which prepares a plain-language summary and points to the source documents.</p>
  <p>For this to be safe in a real bank, the design needs more than good search:</p>
  <ul>
    <li><strong>Access control:</strong> retrieve only documents the employee is permitted to see. Apply permissions during retrieval, not only after the answer has been generated.</li>
    <li><strong>Document freshness:</strong> use current approved versions and prevent superseded policies from being treated as valid.</li>
    <li><strong>Traceability:</strong> retain suitable references to the documents and passages used for an answer.</li>
    <li><strong>Privacy:</strong> protect personal and confidential information throughout ingestion, storage, retrieval and generation.</li>
    <li><strong>Human oversight:</strong> use the assistant to support employees, not to bypass required approvals or make regulated decisions without the appropriate controls.</li>
  </ul>

  <h2>7. Beyond basic RAG</h2>
  <p>Not every question can be answered well by retrieving the closest few chunks. As requirements grow, teams can introduce additional techniques:</p>
  <ul>
    <li><strong>Hybrid search:</strong> combines keyword search with semantic search. This is useful when exact policy names, account codes or product identifiers matter.</li>
    <li><strong>Reranking:</strong> uses a model to assess which retrieved passages are most relevant to the question.</li>
    <li><strong>Query rewriting:</strong> improves a question before searching, especially when it is vague or uses different terminology from the source documents.</li>
    <li><strong>Parent-child retrieval:</strong> searches smaller chunks but can return a larger surrounding section to preserve context.</li>
    <li><strong>Graph-based retrieval:</strong> uses relationships between people, products, processes or concepts when a question requires connected information.</li>
    <li><strong>Agentic RAG:</strong> allows an agent to decide when to search, which source to use and whether another retrieval step is needed. This adds flexibility, but also requires stronger controls and evaluation.</li>
  </ul>
  <p>These are design choices, not features that every RAG solution needs. Start with the simplest approach that meets the quality, security and performance requirements.</p>

  <h2>8. How do we know whether RAG is working well?</h2>
  <p>A system can produce a polished answer and still retrieve the wrong information. That is why RAG should be evaluated in two parts: the quality of retrieval and the quality of generation.</p>
  <ul>
    <li><strong>Retrieval precision:</strong> of the passages retrieved, how many are actually relevant?</li>
    <li><strong>Retrieval recall:</strong> did the search find the important information needed to answer the question?</li>
    <li><strong>Faithfulness:</strong> is the answer supported by the retrieved context?</li>
    <li><strong>Answer relevance:</strong> does the response address what the user asked?</li>
    <li><strong>Latency and cost:</strong> how long does the full process take, and what does each query cost?</li>
  </ul>
  <p>It is also important to test difficult cases: no relevant document exists, two documents disagree, a policy is out of date, or a user tries to access information they are not allowed to see. A dependable system should handle these situations clearly rather than confidently guessing.</p>

  <h2>9. A few things to remember</h2>
  <ul>
    <li>RAG gives an LLM access to relevant external information at the time a question is answered.</li>
    <li>Documents are prepared, split into chunks, converted into embeddings and stored in a searchable index.</li>
    <li>When a question arrives, the application retrieves relevant passages and adds them to the prompt.</li>
    <li>The LLM uses that context to generate a response; RAG does not retrain the model.</li>
    <li>RAG can improve freshness, relevance and traceability, but it does not guarantee a correct answer.</li>
    <li>Good enterprise RAG depends on source quality, access control, data freshness, monitoring and continuous evaluation.</li>
  </ul>

  <blockquote class="article-highlight"><strong>The real value of RAG is not simply giving AI more data. It is helping AI find the right information, use it in context and be clear about where its answer comes from.</strong></blockquote>

  <p>That is what makes RAG such a useful pattern for practical AI applications — from an employee looking up a policy to an engineer searching technical documentation. The model brings language and reasoning capabilities; retrieval connects those capabilities to the knowledge that matters in the moment.</p>
</article>

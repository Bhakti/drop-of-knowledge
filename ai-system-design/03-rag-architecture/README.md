---
layout: default
title: "Module 03 — Retrieval-Augmented Generation Architecture"
permalink: /ai-system-design/03-rag-architecture/README.html
---

# Module 03 — Retrieval-Augmented Generation (RAG) Architecture

**Level:** Intermediate · **Effort:** 10–12 hours

## Outcomes
- Explain RAG and when it is preferable to fine-tuning.
- Design document ingestion, parsing, metadata and chunking.
- Understand embeddings, vector indexes, lexical and hybrid retrieval.
- Add reranking and context assembly.
- Enforce authorization, freshness, deletion and audit controls.
- Evaluate retrieval quality separately from generated answer quality.

## Lessons
1. [RAG fundamentals](03.1-rag-fundamentals.md)
2. [Ingestion pipeline](03.2-ingestion-pipeline.md)
3. [Chunking and metadata](03.3-chunking-metadata.md)
4. [Embeddings and vector databases](03.4-embeddings-vector-databases.md)
5. [Retrieval and reranking](03.5-retrieval-reranking.md)
6. [Context, generation and security](03.6-context-generation-security.md)
7. [Evaluation and operations](03.7-evaluation-operations.md)
8. [Lab — Banking policy assistant](lab-banking-policy-assistant.md)

## Completion checklist
- [ ] Explain the offline ingestion and online query paths.
- [ ] Justify chunking and metadata choices.
- [ ] Explain vector, lexical and hybrid search.
- [ ] Apply ACL filters before context reaches the model.
- [ ] Validate citations and handle missing/conflicting evidence.
- [ ] Evaluate retrieval and generation separately.

**Architecture principle:** RAG improves access to knowledge; it does not guarantee correctness. Source quality, freshness, authorization, retrieval and validation all matter.

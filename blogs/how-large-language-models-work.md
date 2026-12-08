---
layout: default
title: "How Do Large Language Models Work? From Words to Intelligence"
description: "A visual, step-by-step guide to how Large Language Models work — from tokenisation and embeddings to Transformer architecture, self-attention and next-token prediction."
permalink: /blogs/how-large-language-models-work/
date: 2026-12-08
primary_pillar: artificial-intelligence
latest_pillar: "Artificial Intelligence"
pillars:
  - artificial-intelligence
---

<article class="page-shell">
  <p class="eyebrow">01 / ARTIFICIAL INTELLIGENCE</p>
  <h1 class="page-title">How Do Large Language Models Work? From Words to Intelligence<span>.</span></h1>
  <p class="page-lede">Understanding the technology behind ChatGPT and modern Generative AI — explained visually, one stage at a time.</p>

  <figure class="article-cover" style="margin: 2rem 0; overflow: hidden; border-radius: 16px;">
    <img src="{{ '/assets/images/llm-how-large-language-models-work.svg' | relative_url }}" alt="Visual explanation of how a Large Language Model works: input, tokenisation, embeddings, Transformer processing, next-token prediction and generated output." loading="eager" style="display: block; width: 100%; height: auto;">
    <figcaption style="margin-top: .6rem; color: #64748b; font-size: .9rem;">The journey from a human prompt to an AI-generated response.</figcaption>
  </figure>

  <blockquote class="article-highlight"><strong>An LLM does not write a complete answer all at once. It repeatedly predicts what token should come next, using the context it has processed.</strong></blockquote>

  <p>Have you ever wondered how ChatGPT can explain a complex concept, write code, summarise a document or help design a software architecture within seconds?</p>
  <p>You type a few sentences, press Enter, and receive a response that feels remarkably human. But what actually happens behind the screen?</p>
  <p>The answer combines mathematics, neural networks, large-scale training data and an architecture called the <strong>Transformer</strong>. Let's unpack the process — from the moment you enter a prompt to the moment an answer appears.</p>

  <h2>1. What is a Large Language Model?</h2>
  <p>A Large Language Model (LLM) is a machine-learning model trained on large collections of text and other data to recognise patterns and generate language. Models such as GPT, Claude, Gemini, Llama and DeepSeek are examples of this family.</p>
  <p>During training, the model learns statistical relationships between tokens: which words and pieces of words tend to appear together, how context changes meaning, and how language is structured. It stores what it has learned in numerical parameters called <strong>weights</strong>.</p>
  <p>A useful starting point is next-token prediction. Given a context such as <em>“The sun rises in the …”</em>, the model assigns probabilities to possible continuations. “East” is likely to receive a high score. Modern models apply this idea at enormous scale, across many layers and billions of learned parameters.</p>

  <h2>2. How does an LLM learn?</h2>
  <p>Before an LLM can answer questions, it goes through training. A simplified view of pre-training looks like this:</p>
  <ol>
    <li><strong>Collect and prepare data.</strong> Training pipelines process large datasets, remove or filter unsuitable material, and convert examples into sequences the model can learn from.</li>
    <li><strong>Predict missing continuation.</strong> The model receives a sequence of tokens and learns to predict the next token in that sequence.</li>
    <li><strong>Measure the error.</strong> A loss function measures how far the model's predictions are from the training target.</li>
    <li><strong>Update the weights.</strong> Backpropagation calculates how the weights contributed to the error. An optimiser, often a variant of gradient descent, adjusts them.</li>
    <li><strong>Repeat at scale.</strong> The model processes many batches over many training steps, gradually improving its ability to model the data.</li>
  </ol>
  <p>Training is not simply copying every sentence into a database. The process adjusts the model's parameters so that it learns reusable patterns and representations. The exact data, training recipe and safeguards vary by model provider.</p>
  <p>After pre-training, many models undergo additional stages such as supervised fine-tuning and preference or alignment training. These stages help shape how the model follows instructions, responds conversationally and handles safety-sensitive requests.</p>

  <h2>3. What happens when you ask an LLM a question?</h2>
  <p>Let's follow a prompt such as <em>“Explain how Large Language Models work.”</em></p>

  <h3>Stage 1 — Input: receive the prompt</h3>
  <p>The application receives your message and prepares the conversation context. Depending on the product, that context may include system instructions, previous messages, tool results or other supplied information. The model receives a sequence of tokens, not a human-style understanding of a chat window.</p>

  <h3>Stage 2 — Tokenisation: split text into tokens</h3>
  <p>A tokenizer converts text into smaller units called <strong>tokens</strong>. A token may be a whole word, part of a word, punctuation or a frequently occurring character sequence. The exact split depends on the tokenizer used by the model.</p>
  <p>For example, the sentence <em>“Language models are useful.”</em> might be split into tokens resembling <em>Language | models | are | useful | .</em> The tokenizer then maps each token to a numerical ID from its vocabulary.</p>
  <p>Tokens are not always the same as words. This is why a model's token count can differ from the number of words in your prompt.</p>

  <h3>Stage 3 — Embeddings: turn token IDs into vectors</h3>
  <p>The model looks up a learned vector for each token ID. These numerical vectors are called <strong>embeddings</strong>. They give the neural network a mathematical representation it can process.</p>
  <p>During learning, embeddings and other model weights develop useful relationships. Tokens used in similar contexts may acquire related representations. This is not a dictionary definition stored beside each word; it is a learned numerical representation.</p>
  <p>The model also needs information about token order. Transformers therefore use positional information — through positional embeddings, rotary position representations or other techniques, depending on the architecture — so that the sequence “the dog chased the cat” is distinguishable from “the cat chased the dog”.</p>

  <h3>Stage 4 — Transformer: process context and relationships</h3>
  <p>The Transformer is the central architecture behind most modern LLMs. It processes token representations through repeated layers. Two core building blocks are attention and feed-forward networks.</p>

  <h4>Self-attention: what should the model pay attention to?</h4>
  <p>Self-attention lets each token representation incorporate information from other relevant positions in the sequence. The mechanism creates <strong>queries, keys and values</strong> from the input representations. Similarity scores between queries and keys are used to calculate how strongly information from different positions contributes to each output.</p>
  <p>Consider: <em>“The animal didn't cross the road because it was tired.”</em> To interpret the sentence, the model needs to connect “it” with the relevant context. Attention provides a mechanism for learning such contextual relationships.</p>
  <p>In decoder-only language models, attention is typically causal: a token can use earlier context but cannot look ahead at future tokens that have not yet been generated.</p>

  <h4>Feed-forward networks: transform the information</h4>
  <p>After attention, the representations pass through feed-forward neural network layers, along with supporting components such as residual connections and normalisation. These layers transform the information and help the network learn complex patterns.</p>
  <p>Stacking many Transformer layers allows the model to build increasingly rich contextual representations. The details differ across model families, but attention and feed-forward processing are central to the standard Transformer design.</p>

  <h3>Stage 5 — Next-token prediction: choose a continuation</h3>
  <p>At the output, the model produces a score (a <strong>logit</strong>) for each token in its vocabulary. A softmax operation can convert these scores into a probability distribution.</p>
  <p>Imagine an illustrative distribution in which “language” receives 45%, “AI” receives 25%, “technology” receives 20% and all other candidates together receive 10%. These numbers are only an example; they are not measurements from a real model.</p>
  <p>A decoding strategy selects the next token. Greedy decoding chooses the highest-scoring token, while sampling methods can introduce controlled variation. Temperature and other decoding settings influence how token choices are made.</p>
  <p>The selected token is added to the sequence. The model then predicts another token using the updated context. This repeats until a stopping condition is reached. That is how a response is generated piece by piece.</p>

  <h3>Stage 6 — Output: turn tokens back into text</h3>
  <p>The generated token IDs are converted back into readable text by the tokenizer. The application displays the response, often as it is generated. What looks like one complete answer is the result of many sequential predictions.</p>

  <h2>4. The complete LLM flow at a glance</h2>
  <p><strong>Prompt → Tokeniser → Token IDs → Embeddings + positional information → Transformer layers (self-attention + feed-forward networks) → Logits and token selection → Repeat next-token prediction → Generated response.</strong></p>
  <p>Two activities are worth separating:</p>
  <ul>
    <li><strong>Training:</strong> learning and adjusting model parameters from training examples.</li>
    <li><strong>Inference:</strong> using the trained model to process a new prompt and generate an answer.</li>
  </ul>
  <p>When you ask ChatGPT a question, the model is generally performing inference. It is not automatically retraining its underlying weights on that individual question.</p>

  <h2>5. Why can LLMs perform so many different tasks?</h2>
  <p>Because language appears across many domains, a model trained on diverse examples can learn patterns that transfer between tasks. With suitable instructions and context, the same model can summarise, classify, translate, explain, draft content, generate code and assist with problem-solving.</p>
  <p>These capabilities are powerful, but they should not be confused with human consciousness or guaranteed factual understanding. A fluent answer can still be wrong. The model generates outputs based on learned patterns and the context it receives.</p>

  <h2>6. LLMs versus traditional search engines</h2>
  <p>A traditional search engine primarily retrieves and ranks documents from an index. An LLM generates a response from its learned parameters and the context supplied at inference time.</p>
  <ul>
    <li><strong>Search:</strong> finds and points to potentially relevant sources.</li>
    <li><strong>LLM:</strong> generates and transforms language into an answer.</li>
    <li><strong>Combined systems:</strong> retrieve relevant information and provide it to an LLM so the answer can be grounded in external sources.</li>
  </ul>
  <p>This combined approach leads to an important concept: <strong>Retrieval-Augmented Generation (RAG)</strong>. A RAG application searches a knowledge source, retrieves relevant passages and supplies them as context to the LLM. The model can then formulate an answer based on that retrieved material. RAG does not guarantee correctness, so retrieval quality and answer evaluation still matter.</p>

  <h2>7. What are the limitations of LLMs?</h2>
  <ul>
    <li><strong>Hallucinations:</strong> a model can produce confident-sounding but incorrect or fabricated information.</li>
    <li><strong>Knowledge freshness:</strong> the model's learned knowledge may not include recent events. External retrieval or tools may be needed for current information.</li>
    <li><strong>Context limits:</strong> every model has a finite context window, limiting how much information it can process at once.</li>
    <li><strong>Bias:</strong> patterns and biases in training data can influence outputs.</li>
    <li><strong>Security and privacy:</strong> applications must address sensitive-data handling, prompt injection, access control, data retention and misuse.</li>
    <li><strong>Reliability:</strong> outputs can vary, and complex reasoning or calculations should be independently checked where accuracy matters.</li>
  </ul>
  <p>That is why a production AI solution needs more than a capable model. It also needs good data practices, evaluation, security controls, monitoring, governance and human oversight appropriate to the risk.</p>

  <h2>8. Where do LLMs fit into enterprise applications?</h2>
  <p>In an enterprise, an LLM is best viewed as one capability within a larger solution — not as a replacement for every application or business system.</p>
  <p>For example, a bank might use LLM-powered applications for:</p>
  <ul>
    <li>Customer-service assistants that explain products and guide customers through information.</li>
    <li>Internal knowledge assistants that retrieve policies, procedures and operational guidance.</li>
    <li>Developer assistants that explain code, draft tests and accelerate software delivery.</li>
    <li>Document intelligence that summarises and extracts information for review.</li>
    <li>Relationship-manager assistants that help prepare customer insights.</li>
    <li>Onboarding assistants that explain application steps and help customers understand what information is required.</li>
  </ul>
  <p>In banking, critical activities such as credit approval, customer eligibility, payments and regulatory decisions need authorised systems, validated business rules, auditability and appropriate human oversight. An LLM can assist with language-intensive work, but should not bypass the controls governing these decisions.</p>

  <h2>9. What should you learn next?</h2>
  <p>Understanding LLM fundamentals creates a strong foundation for the wider Generative AI ecosystem. A practical learning sequence is:</p>
  <ol>
    <li><strong>Generative AI foundations:</strong> AI, machine learning, deep learning and generative models.</li>
    <li><strong>LLM architecture:</strong> tokenisation, embeddings, Transformers, attention and inference.</li>
    <li><strong>Prompt engineering:</strong> instructions, context, examples and structured outputs.</li>
    <li><strong>RAG:</strong> retrieval pipelines, chunking, ranking and grounded generation.</li>
    <li><strong>Vector search:</strong> embeddings, similarity search and vector databases.</li>
    <li><strong>Agentic AI:</strong> tool use, orchestration, state, verification and human approval.</li>
    <li><strong>Enterprise AI architecture:</strong> identity, security, governance, observability, resilience and responsible deployment.</li>
  </ol>

  <h2>A thought to carry forward</h2>
  <p>The next time you ask an AI assistant a question, remember the journey behind the screen. Your text becomes tokens. Tokens become numerical representations. Transformer layers process context and relationships. The model predicts one token after another until a response takes shape.</p>
  <blockquote><strong>The real opportunity is not simply to generate words. It is to understand the technology well enough to build useful, trustworthy and responsible solutions with it.</strong></blockquote>
  <p>From understanding AI to engineering it responsibly — every great innovation begins with curiosity.</p>
  <p><a class="text-link" href="{{ '/blogs/' | relative_url }}">← Back to all blogs</a></p>
</article>

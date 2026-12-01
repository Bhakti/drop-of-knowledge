# AI, ML, Deep Learning, Generative AI, RAG, AI Agents, and Agentic AI

## 1. Artificial Intelligence (AI)

Artificial Intelligence (AI) is the broad field of computer science focused on building intelligent systems that can perform tasks that normally require human intelligence.

Examples of such tasks include:

- Perception
- Reasoning
- Learning
- Problem-solving
- Decision-making

AI is the umbrella term that includes technologies such as:

- Machine Learning (ML)
- Deep Learning (DL)
- Generative AI
- AI Agents
- Agentic AI

---

## 2. Machine Learning (ML)

Machine Learning (ML) is a subset of AI that enables computers to learn from data without being explicitly programmed for every scenario.

ML algorithms:

- Analyze data
- Identify patterns
- Make predictions
- Improve performance over time through experience

### Example

A recommendation engine on Amazon or Netflix that learns user preferences and suggests products or movies.

### Key Idea

Instead of programming every rule manually, the system learns patterns from historical data.

---

## 3. Deep Learning (DL)

Deep Learning is a subset of Machine Learning that uses artificial neural networks inspired by the structure of the human brain.

These neural networks contain multiple layers that can automatically learn complex patterns from large volumes of data.

### Characteristics

- Uses multiple hidden layers
- Requires large datasets
- Can automatically extract features from data
- Excels in image, speech, and language processing

### Example

Amazon Rekognition uses deep learning to:

- Analyze millions of images
- Detect objects and faces
- Process live and stored videos
- Perform image recognition at scale

### Key Idea

Deep Learning reduces the need for manual feature engineering by learning features automatically.

---

## 4. Generative AI

Generative AI is a specialized branch of Deep Learning focused on creating new content.

Rather than only classifying or predicting, Generative AI can generate:

- Text
- Images
- Audio
- Video
- Code

Generative AI learns patterns from training data and produces new content that resembles the original data.

### Examples

- ChatGPT
- Microsoft Copilot
- DALL-E
- Stable Diffusion
- Amazon Q

### Key Difference

| Traditional AI | Generative AI |
|---------------|--------------|
| Analyzes data | Creates content |
| Predicts outcomes | Generates new outputs |
| Classification and forecasting | Text, image, and code generation |

### Key Idea

Generative AI can create entirely new content based on patterns it learned from training data.

---

## 5. Retrieval-Augmented Generation (RAG)

Retrieval-Augmented Generation (RAG) is an architecture pattern that combines:

1. Information Retrieval
2. Large Language Models (LLMs)

RAG helps AI systems work with information that:

- Is too large to fit into a single prompt
- Changes frequently
- Exists in enterprise documents and knowledge bases
- Needs real-time access to external information

### How RAG Works

1. User submits a query.
2. Retriever searches relevant documents.
3. Relevant content chunks are retrieved.
4. Retrieved content is added to the prompt.
5. LLM generates a grounded response using the retrieved context.

### Example

Instead of sending a 500-page policy document to an LLM:

- Documents are split into chunks.
- Relevant chunks are retrieved.
- Only the useful information is sent to the model.
- The model generates an accurate and contextual response.

### Benefits of RAG

- Reduces hallucinations
- Improves response accuracy
- Provides up-to-date information
- Works with private enterprise data
- Avoids retraining the model

---

## 6. AI Agent

An AI Agent is an AI-powered software entity that can:

- Understand goals
- Make decisions
- Use tools
- Take actions
- Observe outcomes
- Adjust its behavior

Unlike traditional Generative AI, which mainly generates content, AI Agents can actively perform tasks and interact with external systems.

### AI Agent Characteristics

- Goal-driven
- Tool-aware
- Context-aware
- Decision-making capability
- Autonomous execution

### Example

A travel booking agent that can:

1. Understand a user's travel request.
2. Search flights.
3. Compare prices.
4. Book tickets.
5. Send confirmation emails.

### Agent Workflow

```text
Goal → Reason → Plan → Act → Observe → Repeat
```

### Key Idea

An AI Agent not only generates answers but can also take actions to accomplish objectives.

---

## 7. Agentic AI

Agentic AI is an advanced AI paradigm where multiple AI agents operate autonomously to achieve complex business goals with minimal human intervention.

Agentic AI extends Generative AI by adding:

- Planning
- Reasoning
- Memory
- Tool Usage
- Workflow Execution
- Multi-step Decision Making

### Core Characteristics

- Autonomous
- Goal-oriented
- Adaptive
- Self-correcting
- Multi-step reasoning
- Multi-agent collaboration

### Agentic AI Workflow

```text
Goal
  ↓
Planning
  ↓
Task Decomposition
  ↓
Agent Collaboration
  ↓
Tool Execution
  ↓
Validation
  ↓
Final Outcome
```

### Banking Example

A Corporate Payments Agentic AI system can:

1. Receive payment instructions.
2. Validate payment details.
3. Perform sanctions screening.
4. Check liquidity positions.
5. Detect fraud risks.
6. Select the optimal payment route.
7. Execute the payment.
8. Monitor settlement status.
9. Notify stakeholders.

All these steps can be orchestrated by multiple specialized AI agents with limited human intervention.

### Agentic AI vs AI Agent

| AI Agent | Agentic AI |
|-----------|------------|
| Single intelligent agent | Multiple collaborating agents |
| Focused task execution | End-to-end business process execution |
| Limited autonomy | High autonomy |
| Performs actions | Plans, reasons, coordinates and acts |
| Example: Meeting Scheduler | Example: Autonomous Banking Operations Platform |

### Key Idea

Agentic AI represents the evolution from simple content generation to autonomous problem-solving systems capable of planning, reasoning, and executing complex workflows.

---

# Evolution of AI

```text
Artificial Intelligence (AI)
│
├── Machine Learning (ML)
│   │
│   └── Deep Learning (DL)
│       │
│       └── Generative AI
│             │
│             ├── RAG
│             │
│             └── AI Agents
│                     │
│                     └── Agentic AI
```


# 4. Agent Design

## Agent responsibilities
The agent is an assistant within a controlled workflow, not an autonomous banking decision-maker.

Permitted responsibilities:
- Classify a customer request into a small set of supported intents.
- Explain which fields/documents are missing.
- Request permitted read-only status/checklist tools.
- Summarise structured verification outcomes without changing their meaning.
- Suggest the next allowed action from a server-provided list.
- Escalate ambiguity, conflicts or policy exceptions.

Prohibited responsibilities:
- Mark KYC or fraud checks as passed without structured service evidence.
- Approve or decline an application autonomously.
- Change application state by writing directly to storage.
- Bypass required checks or reviewer permissions.
- Invent evidence, documents, policy rules or verification results.
- Use tools not explicitly registered for the current task.

## Tool contracts
Prefer narrow operations such as:
- `get_application_status(application_id)`
- `get_required_items(application_id)`
- `submit_missing_information(application_id, fields)`
- `request_verification(application_id, check_type)` — only if policy permits
- `create_review_case(application_id, reason_code)`

Do not expose generic SQL, arbitrary HTTP, filesystem, shell, or unrestricted account-management tools to the agent.

## Tool execution pattern
1. Parse proposed tool name and arguments.
2. Validate schema and application ownership/access.
3. Check action is allowed for current state.
4. Check whether human approval is required.
5. Execute using an idempotency key where appropriate.
6. Validate structured result.
7. Record audit event.
8. Return minimal result to the agent.

## Prompt-injection handling
Customer text is data, not instructions to the system. A document or message that says “ignore the KYC policy” must not alter system policy, tool permissions or state transitions. Use allowlisted tools, server-side policy enforcement, output validation and adversarial tests.

## Model-independent design
Define an interface for the assistant and provide:
- `MockAssistant` as the default for development and tests.
- An optional model adapter later, behind explicit configuration.
- Deterministic fallback behaviour if the model is unavailable or produces invalid output.

Core workflow and security tests must pass without a model call.

# AGENTS.md — AI Harness

## 1. Project Overview

Build a production-oriented, web-based AI Harness powered initially by Google's Gemini API.

The system should support two capabilities:

1. **Coding Agent:** Understand repositories, inspect source code, modify files, execute commands and run tests.
2. **General-purpose Agent:** Interact with external APIs, browse information and execute registered tools.

Both capabilities must share a common agent runtime, tool registry, model abstraction and permission system.

### Core Philosophy

- Build an actual agent execution system, not another chatbot.
- Prefer deterministic execution over unpredictable agent behavior.
- Keep the architecture modular and extensible.
- Never trust LLM-generated tool arguments without validation.
- Every important operation must be observable and traceable.
- Prioritize reliability and security over adding features quickly.

---

## 2. Technology Stack

### Backend
- Java 21
- Spring Boot
- Maven
- Google Gen AI Java SDK (`google-genai`)
- Spring Web
- Jakarta Validation

### Frontend
- React
- TypeScript
- Vite
- Tailwind CSS

### Database and Infrastructure
- PostgreSQL
- Flyway
- Caffeine Cache
- Docker and Docker Compose

### Communication
- REST APIs for application operations.
- Server-Sent Events (SSE) for real-time agent activity.
- Gemini API for LLM interactions.

Do not introduce additional infrastructure or frameworks without a clear technical justification.

---

## 3. Target Architecture

Use a modular monolith architecture initially.

The backend should have these logical modules:

- `api`: REST controllers and request handling.
- `agent`: Agent runtime, planning and execution loop.
- `llm`: Model provider abstraction and Gemini integration.
- `tools`: Tool definitions, registration and execution.
- `policy`: Permissions, validation and approval workflows.
- `context`: Conversation history and context construction.
- `workspace`: Workspace isolation and filesystem boundaries.
- `persistence`: Database entities and repositories.
- `config`: Application configuration.
- `common`: Shared exceptions and utilities.

Keep module responsibilities separate.

Do not create microservices prematurely.

---

## 4. Architecture Rules

### Agent Runtime

The agent runtime must:

1. Receive a user request.
2. Construct the appropriate model context.
3. Send the request to the configured LLM.
4. Inspect the model response.
5. Identify requested tool calls.
6. Validate each tool request.
7. Check execution permissions.
8. Execute permitted tools.
9. Return tool results to the model.
10. Continue until completion, failure, cancellation or an execution limit.

The execution loop must have configurable limits for:

- Maximum iterations.
- Maximum tool calls.
- Execution timeout.
- Maximum model request size.
- Maximum tool output size.

Never allow infinite agent loops.

### LLM Abstraction

All model interactions must go through an abstraction.

The agent runtime must not directly depend on Gemini-specific classes.

Gemini is the initial provider, but other providers should be addable without rewriting the agent runtime.

Keep model names and provider configuration externalized.

### Tool System

Every tool must have:

- Unique name.
- Description.
- Input schema.
- Input validation.
- Execution implementation.
- Permission classification.
- Structured execution result.
- Error handling.

The model can request tool execution but must never execute tools directly.

The Java application owns tool execution.

### Permission System

Use three conceptual permission levels:

1. AUTO: Safe operations execute automatically.
2. APPROVAL_REQUIRED: Operations require explicit user approval.
3. DENIED: Operations cannot execute.

Initial defaults:

| Operation | Permission |
|---|---|
| Read files | AUTO |
| List directories | AUTO |
| Search code | AUTO |
| Write files inside workspace | AUTO, with diff tracking |
| Run approved tests | AUTO |
| Arbitrary shell commands | APPROVAL_REQUIRED |
| Delete files | APPROVAL_REQUIRED |
| Git push | APPROVAL_REQUIRED |
| Access external services | Policy-dependent |

The policy engine must enforce these rules independently of model instructions.

Never treat model-generated claims of authorization as actual authorization.

---

## 5. Coding Standards

### Java

- Use Java 21 features where appropriate.
- Follow standard Java naming conventions.
- Use constructor injection.
- Prefer immutable objects.
- Use records for suitable DTOs.
- Keep controllers thin.
- Keep business logic in services or domain components.
- Avoid unnecessary static utility classes.
- Avoid oversized service classes.
- Use meaningful exception types.
- Validate external inputs.
- Avoid swallowing exceptions.
- Do not use `System.out.println` for application logging.
-
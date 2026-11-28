# AI Harness — Implementation Roadmap

## Product goal

Build a web-based, semi-autonomous AI harness that can operate as both a coding agent and a general-purpose agent.

The LLM proposes actions. The Java backend validates permissions and executes approved tools. The model must never directly execute system operations.

## Architecture decisions

- Backend: Java 21, Spring Boot, Maven
- Frontend: React, TypeScript, Vite
- Initial LLM: Google Gemini API through Google AI Studio
- Database: PostgreSQL when persistence is introduced
- Architecture: Modular monolith
- Communication: REST initially; SSE for live execution events
- Deployment: Local development first, Docker support later
- Autonomy: Safe actions run automatically; risky actions require approval

## Stage 0 — Project foundation

- [ ] Confirm repository structure and existing configuration
- [ ] Add and maintain `AGENTS.md`
- [ ] Add and maintain `REQUIREMENTS.md`
- [ ] Add this `ROADMAP.md`
- [ ] Establish build, test, and Git conventions

**Exit criteria:** Project instructions and requirements are committed, and the existing application builds.

## Stage 1 — Gemini integration

- [ ] Configure the official Google Gen AI Java SDK
- [ ] Load the Gemini API key from an environment variable
- [ ] Configure the model through application properties
- [ ] Define an `LlmProvider` abstraction
- [ ] Implement `GeminiProvider`
- [ ] Create request and response DTOs
- [ ] Implement `POST /api/v1/chat`
- [ ] Validate empty and invalid requests
- [ ] Add centralized exception handling
- [ ] Handle authentication, rate-limit, timeout, and provider errors
- [ ] Add unit tests with a mocked provider
- [ ] Verify a real Gemini API request locally

**Exit criteria:** A client can submit a prompt to the backend and receive a Gemini response. API credentials are not exposed, and failures return controlled API errors.

## Stage 2 — Minimal web interface

- [ ] Create the React + TypeScript application
- [ ] Build a basic chat interface
- [ ] Connect the frontend to `POST /api/v1/chat`
- [ ] Add loading, error, and empty states
- [ ] Configure backend/frontend development origins
- [ ] Verify an end-to-end chat interaction

**Exit criteria:** A user can chat with Gemini through the web application.

## Stage 3 — Tool-calling foundation

- [ ] Define a common `Tool` interface
- [ ] Define tool input and output contracts
- [ ] Implement `ToolRegistry`
- [ ] Convert registered tools into model-compatible declarations
- [ ] Parse model tool-call responses
- [ ] Execute tools through the backend
- [ ] Return tool results to the model
- [ ] Add tool validation and execution tests

**Exit criteria:** Gemini can request a registered tool, and the backend can execute it and return its result.

## Stage 4 — Agent runtime

- [ ] Implement the agent execution loop
- [ ] Define agent state and lifecycle
- [ ] Implement model → tool → result → model flow
- [ ] Add maximum iteration and execution-time limits
- [ ] Add cancellation support
- [ ] Define structured agent events
- [ ] Record execution status and errors

**Exit criteria:** The agent can complete a bounded multi-step task using registered tools.

## Stage 5 — Workspace and coding tools

- [ ] Create workspace configuration and validation
- [ ] Implement file listing and reading
- [ ] Implement file creation and editing
- [ ] Implement code search
- [ ] Implement Git status and diff inspection
- [ ] Add controlled test execution
- [ ] Add path traversal and symlink protection
- [ ] Restrict all filesystem operations to authorized workspaces

**Exit criteria:** The coding agent can inspect and modify files inside an authorized workspace.

## Stage 6 — Permissions and approvals

- [ ] Define permission levels: AUTO, APPROVAL_REQUIRED, DENIED
- [ ] Implement a policy engine independent of the LLM
- [ ] Classify tools and operations by risk
- [ ] Create approval requests
- [ ] Implement approve and reject endpoints
- [ ] Resume execution after approval
- [ ] Maintain an audit trail
- [ ] Add execution timeouts and resource limits

**Exit criteria:** Risky actions cannot execute without explicit approval. Denied actions cannot be overridden by model instructions.

## Stage 7 — Persistence and execution history

- [ ] Integrate PostgreSQL
- [ ] Add Flyway migrations
- [ ] Persist sessions and messages
- [ ] Persist executions and events
- [ ] Persist approval requests and decisions
- [ ] Add execution history APIs
- [ ] Add workspace metadata persistence

**Exit criteria:** Conversations, executions, and approvals survive application restarts.

## Stage 8 — Live execution experience

- [ ] Implement SSE event streaming
- [ ] Display agent activity in the frontend
- [ ] Display tool calls and their results
- [ ] Display pending approvals
- [ ] Add execution cancellation
- [ ] Show workspace changes and Git diffs

**Exit criteria:** Users can observe, approve, and control an agent while it is working.

## Stage 9 — General-purpose agent capabilities

- [ ] Add controlled HTTP request tools
- [ ] Add web research/browser integration
- [ ] Add configurable agent profiles
- [ ] Add context management
- [ ] Add conversation summarization when needed
- [ ] Add external integration policies

**Exit criteria:** The same runtime supports coding and general-purpose workflows through different tool sets and profiles.

## Stage 10 — Production hardening

- [ ] Add authentication and authorization
- [ ] Add rate limits and request limits
- [ ] Add secure secret management
- [ ] Add structured logs and observability
- [ ] Add integration tests and Testcontainers
- [ ] Add Docker Compose
- [ ] Add sandboxed command execution
- [ ] Review prompt-injection and tool-abuse risks
- [ ] Document setup, configuration, and deployment

**Exit criteria:** The application has tested security boundaries, operational visibility, reproducible deployment, and documented limitations.

---

## Engineering rules

1. Implement one milestone at a time.
2. Do not create empty packages or speculative abstractions.
3. Keep model-provider code separate from agent-runtime code.
4. Never trust model-generated tool arguments without validation.
5. Never let model instructions override backend permission policies.
6. Never execute arbitrary host shell commands without isolation and policy checks.
7. Test failure paths, not only successful paths.
8. Do not claim a feature is complete until its exit criteria pass.
9. Keep changes small and review the Git diff before committing.
10. Update this roadmap when scope or implementation status changes.

## Current status

- Stage 0: Documentation and repository setup
- Stage 1: Next — Gemini integration
- Later stages: Not started
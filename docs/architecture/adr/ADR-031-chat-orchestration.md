# ADR-031: Chat orchestration

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed (D-19) |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

The assistant needs retrieval, read-only tools (FR-42) and guardrails in a fixed order (DFD L2 assistant, steps 6.1 – 6.9). The orchestrator decides what the model may call, so it is where excessive agency (OWASP LLM06) is controlled.

## Options considered

1. Orchestration inside the chat service, with a fixed tool allow-list and schema checks
2. Amazon Bedrock Agents with action groups
3. A general agent framework with dynamic tool discovery

## Decision

**Option 1.** The chat service runs the loop itself. Tools are a fixed allow-list compiled into the service, each read-only, with a strict schema and no client or user parameter; the service adds the client and role from the verified token and calls the client API with the user's own token. A tool request that fails the allow-list or schema is refused and logged. Maximum tool calls per turn is fixed.

## Consequences

Every step is code the team can test, including the isolation suite. More code to write than Bedrock Agents. No dynamic tools, which is intended.

## Requirements served

FR-42, SR-34, SR-35, SR-11, NFR-01, AP-04, D-19

## Per profile

Same in every profile.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version (architecture v2) |

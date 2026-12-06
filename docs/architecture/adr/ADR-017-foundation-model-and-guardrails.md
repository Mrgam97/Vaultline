# ADR-017: Foundation model and guardrails

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

The assistant needs a managed model with input and output screening (FR-17 – FR-20).

## Options considered

1. Amazon Bedrock with Bedrock Guardrails
2. Self-hosted model

## Decision

Amazon Bedrock (Anthropic Claude model) with Bedrock Guardrails: prompt-attack filter, denied topic for cover judgements, contextual grounding check. Model and guardrail versions pinned (SR-38).

## Consequences

Managed, in-region; no self-hosting.

## Requirements served

FR-17 – FR-20, NFR-21, NFR-22, SR-08, SR-29, SR-38, INF-09

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

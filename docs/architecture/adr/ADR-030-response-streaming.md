# ADR-030: Response streaming

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed (D-19) |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

NFR-07 asks for the first words of an answer within 2 seconds. The answer must still pass the output guardrail (SR-08) before the user sees it.

## Options considered

1. Server-sent events (SSE) over HTTPS from the chat service, through the ALB and CloudFront
2. WebSockets
3. No streaming: return the full answer

## Decision

**Server-sent events** through CloudFront and the ALB, authenticated with the user's JWT on each request. The chat service streams answer text in segments only after each segment has passed the guardrail; if a later segment fails, the stream is replaced by the standard refusal and the client discards the partial answer.

## Consequences

One-way, plain HTTPS, works with WAF and CloudFront. Guardrail checks per segment add some latency and need testing against NFR-07. Timeouts on CloudFront and the ALB must be set above the longest answer.

## Requirements served

NFR-07, SR-08, SR-10, SR-35, FR-18, D-19

## Per profile

Same in every profile.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version (architecture v2) |

# ADR-029: Live updates

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Accepted (D-16): not adopted in release one |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

A live-update channel (WebSockets or similar) would push status changes such as certificate ready or claim updated to open browsers. It would add a connections store keyed by user and client, which is a new place where one client's events could reach another client's session.

## Options considered

1. API Gateway WebSocket API with a connections table
2. AWS AppSync subscriptions
3. No live-update service: status shown on page load, answers streamed in the chat response, email with a link

## Decision

**Option 3.** No live-update service or connections store in release one.

## Consequences

Fewer stores and boundaries to secure and test. Users refresh to see status changes; certificate generation meets NFR-04 within one request cycle, so the effect is small. Revisit if a requirement asks for push updates.

## Requirements served

NFR-04, NFR-30, NFR-01, AP-05, D-16

## Per profile

Same in every profile.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version (architecture v2) |

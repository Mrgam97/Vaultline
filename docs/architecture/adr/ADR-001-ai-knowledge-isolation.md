# ADR-001: AI knowledge isolation

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Superseded by ADR-032 (architecture v2) |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

The assistant must only retrieve the signed-in client's documents (FR-17, NFR-02, SR-07). At about 500 clients (AS-07) one knowledge base per client may meet account limits and cost.

## Options considered

1. One Bedrock knowledge base per client
2. One shared knowledge base with a server-side client filter
3. Per-client knowledge bases now, review at about 50 clients

## Decision

Per-client knowledge bases for release one, **plus** a server-side client filter on every retrieval as a second lock. Review the shared option before 50 clients, with secure design.

## Consequences

Strongest separation now; more resources to create per client (INF-16). The filter means a future move to a shared store keeps the same code path.

## Requirements served

FR-17, NFR-02, SR-07, SR-37, INF-09, INF-16

## Per profile

Demo loads two clients, so two knowledge bases.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |
| v2 | 6 Dec 2026 | Superseded by ADR-032 |

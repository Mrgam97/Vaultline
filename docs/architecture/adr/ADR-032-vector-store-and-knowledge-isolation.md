# ADR-032: Vector store and knowledge isolation

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed (D-17) |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |
| **Supersedes** | ADR-001 |

## Context

Retrieval must return only the caller's client's text (NFR-01, NFR-02, SR-07) with a second lock. Bedrock Knowledge Bases on Aurora PostgreSQL apply a metadata filter passed by the caller; the managed retrieval path does not apply our Row-Level Security policies. A filter alone is one lock.

## Options considered

1. One knowledge base and one shared vector table, metadata filter only
2. One knowledge base per client, each with its own vector table and its own database credentials in Secrets Manager, plus a server-set metadata filter, on Aurora pgvector
3. One knowledge base per client on OpenSearch Serverless
4. Self-managed retrieval on pgvector with RLS

## Decision

**Option 2.** Each client has its own knowledge base, vector table and database role, which can read and write only that table. The knowledge base ID is looked up on the server from the token's client (`client-config`). The chat service also sends a `client_id` metadata filter. Ingestion writes the trusted or untrusted label with every chunk (SR-37).

## Consequences

Two independent locks: a wrong knowledge base ID still cannot read another client's table, and a wrong table still fails the filter. Uses the existing Aurora cluster, avoiding the OpenSearch Serverless minimum charge in the demo profile. One knowledge base, table and secret per client to create at onboarding (FR-38) and delete at offboarding (FR-39). Option 4 stays a fallback if the managed path cannot meet NFR-08.

## Requirements served

FR-17, FR-18, FR-38, FR-39, NFR-01, NFR-02, NFR-08, SR-07, SR-37, INF-09, AP-01, D-17

## Per profile

Production: one per client. Demo: one per fictional client (two). Isolation identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version (architecture v2) |

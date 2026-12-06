# ADR-009: Request/response APIs

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Short request/response calls for policies, certificates, documents and claims (FR-03, NFR-06).

## Options considered

1. API Gateway with Lambda
2. Container service

## Decision

Amazon API Gateway with AWS Lambda and a Cognito authoriser. Kept: it works and suits short, spiky requests with no idle cost.

## Consequences

Scale to zero; connection pooling to Aurora handled with RDS Proxy if needed.

## Requirements served

FR-03, FR-04, NFR-06, SR-01, SR-02, SR-14, INF-03

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

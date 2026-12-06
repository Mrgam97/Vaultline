# ADR-014: Relational database

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Client records, policy lifecycle, certificate register and conversations need relational integrity (FR-33, FR-34).

## Options considered

1. Amazon Aurora PostgreSQL Serverless v2
2. Amazon RDS PostgreSQL
3. DynamoDB

## Decision

Aurora PostgreSQL Serverless v2 with Row-Level Security (ADR-002).

## Consequences

Scales down for demo; RLS available.

## Requirements served

FR-13, FR-33, FR-34, NFR-02, NFR-14, INF-04

## Per profile

Demo at minimum capacity.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

# ADR-015: Object storage and keys

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Documents and certificate PDFs must be separated per client and encrypted (SR-05).

## Options considered

1. S3 bucket and KMS key per client
2. One bucket with prefixes

## Decision

One S3 bucket and one KMS customer-managed key per client, versioning on.

## Consequences

Strong separation; more resources per client, created by client onboarding automation (INF-16).

## Requirements served

FR-09, FR-23, SR-05, NFR-14, INF-05, INF-12

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

# ADR-021: Audit store

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Audit must be tamper-evident and outside every application or admin's control (FR-29, SR-22).

## Options considered

1. CloudTrail plus Firehose to S3 Object Lock in a log-archive account
2. Audit table in the application database

## Decision

CloudTrail organisation trail and application audit events delivered by Firehose to an S3 bucket with Object Lock in compliance mode, in a separate log-archive account.

## Consequences

Append-only and separate in production; in demo the bucket is in the same account (R-11) with 1-day retention.

## Requirements served

FR-29, NFR-11, SR-22, INF-11

## Per profile

Demo: same account (R-11), 1-day retention.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

# ADR-019: Secrets

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

No secrets in code, tickets or logs (SR-24).

## Options considered

1. AWS Secrets Manager
2. Parameter Store

## Decision

AWS Secrets Manager with rotation where supported; KMS for encryption keys.

## Consequences

Central, audited secret access.

## Requirements served

SR-05, SR-24, NFR-24

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

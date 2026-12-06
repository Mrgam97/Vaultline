# ADR-027: Account structure

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Production and demo must never share an account; production separates workload, security and audit (SR-26).

## Options considered

1. AWS Organizations with separate accounts
2. Single account

## Decision

AWS Organizations: production as workload, security tooling and log-archive accounts; demo as one dedicated account.

## Consequences

Clear blast-radius limits; demo simplicity accepted as R-11.

## Requirements served

SR-26, INF-14, R-11

## Per profile

Demo: one account.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

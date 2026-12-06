# ADR-020: Observability

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Problems and attacks must be noticed quickly, without content in logs (NFR-20, SR-23).

## Options considered

1. Amazon CloudWatch
2. Third-party observability

## Decision

CloudWatch logs, metrics and alarms; identifiers only; correlation IDs on every request.

## Consequences

Native integration; alarms feed the security channel.

## Requirements served

NFR-20, NFR-26, SR-23, INF-13

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

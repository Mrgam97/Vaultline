# ADR-026: Staff portal access

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

The staff portal must only be reachable from trusted users and devices (FR-02, INF-02).

## Options considered

1. AWS Verified Access
2. IP allow-list

## Decision

AWS Verified Access in front of the staff portal.

## Consequences

Device and identity checked before the portal loads; kept in demo because it's a security control.

## Requirements served

FR-02, INF-02, SR-15

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

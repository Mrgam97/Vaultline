# ADR-023: Cost control and tagging

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Each profile needs a cost cap and every resource must be traceable (NFR-25, NFR-33).

## Options considered

1. AWS Budgets with provider default tags
2. Manual tracking

## Decision

AWS Budgets per profile with alerts at 50%, 80% and 100%; Terraform provider default tags (Project, Profile, Owner, DataClass, ExpiresAt for demo).

## Consequences

Costs visible per profile; leftover check uses the tags.

## Requirements served

NFR-25, NFR-32, NFR-33, AS-26

## Per profile

Demo budget AS-26.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

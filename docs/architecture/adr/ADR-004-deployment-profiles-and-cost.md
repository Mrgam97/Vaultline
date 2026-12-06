# ADR-004: Deployment profiles and cost

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

The project is designed for production and deployed on demand for demonstration (D-10). Each profile needs a known cost and a way to tear it down.

## Options considered

1. Separate code per environment
2. One set of modules with a settings file per profile

## Decision

One set of Terraform modules with a `tfvars` file per profile (production, demo), plus a static showcase and a local profile. See `../2026-12-06_vaultline-deployment-profiles_v1.md`. Costs to be produced with the AWS Pricing Calculator.

## Consequences

No environment-specific code; security identical everywhere; demo cost limited to the hours it runs.

## Requirements served

D-10, INF-14, INF-21, INF-22, NFR-25, NFR-32, NFR-33, SR-33

## Per profile

Defines the profiles.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

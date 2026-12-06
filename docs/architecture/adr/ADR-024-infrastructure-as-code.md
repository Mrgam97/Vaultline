# ADR-024: Infrastructure as code

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Accepted (D-13) |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

One set of modules must build every profile (D-10).

## Options considered

1. Terraform
2. AWS CDK

## Decision

**Terraform**, one set of modules, one `tfvars` file per profile; non-secret `tfvars` files committed; state in an encrypted remote backend.

## Consequences

Replaces the earlier CDK references (KAN-34 to be reworded).

## Requirements served

D-10, D-13, INF-14, INF-21, NFR-27

## Per profile

Defines the profiles.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

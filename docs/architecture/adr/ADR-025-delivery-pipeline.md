# ADR-025: Delivery pipeline

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Changes reach environments only through a pipeline with security gates (NFR-27, SR-24, SR-25).

## Options considered

1. GitHub Actions with OIDC to AWS
2. Long-lived access keys

## Decision

GitHub Actions with OIDC (no stored keys), scans (code, dependencies, secrets, Terraform, container images), the isolation suite and the SR-33 policy check as gates.

## Consequences

No long-lived credentials; deploy and destroy of the demo still need the user's go.

## Requirements served

NFR-27, SR-24, SR-25, SR-32, SR-33, INF-15

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

# ADR-010: Chat service platform

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Superseded by ADR-028 (architecture v2) |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

The chat service holds streamed answers open, runs a multi-step tool loop and keeps warm connections (FR-17 – FR-20, FR-42, NFR-07).

## Options considered

1. Amazon ECS on Fargate
2. Amazon EKS
3. Lambda with response streaming

## Decision

**Amazon ECS on Fargate**, behind an Application Load Balancer with AWS WAF, images in Amazon ECR with scanning. EKS not used (never both).

## Consequences

Long-running service without managing a Kubernetes control plane; one task in demo.

## Requirements served

FR-17 – FR-20, FR-40, FR-42, NFR-07, INF-23, D-11, D-14

## Per profile

Demo runs one task of the smallest size.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |
| v2 | 6 Dec 2026 | Superseded by ADR-028 |

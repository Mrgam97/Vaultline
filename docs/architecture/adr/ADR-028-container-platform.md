# ADR-028: Container platform for the chat service

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Accepted (D-14) |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |
| **Supersedes** | ADR-010 |

## Context

The chat service holds streamed answers open for up to the NFR-07 target, runs a multi-step tool loop and keeps warm connections to Bedrock and Aurora. D-11 asks for one platform per kind of workload; request/response work stays on Lambda (ADR-009). ADR-010 chose ECS on Fargate; this ADR restates that choice for architecture v2 and adds the network placement.

## Options considered

1. Amazon ECS on Fargate
2. Amazon EKS
3. Lambda with response streaming

## Decision

**Amazon ECS on Fargate** in private subnets inside the AI zone (TB-06), behind an Application Load Balancer in public subnets with AWS WAF. Images in Amazon ECR with scanning on push. Tasks have no public IPs and reach AWS services through VPC endpoints. One task role per service, allowed only the pinned model and guardrail (SR-38), the client knowledge bases through the server-side lookup, and the chat history tables. EKS is not used (never both).

## Consequences

No Kubernetes control plane to run or secure. Long-lived tasks suit streaming and the tool loop. Fargate removes host patching. Cost is a running task per availability zone in production.

## Requirements served

FR-17 – FR-20, FR-40, FR-42, NFR-07, NFR-10, INF-23, SR-06, SR-34 – SR-36, D-11, D-14

## Per profile

Production: two or more tasks across availability zones, autoscaled. Demo: one task of the smallest size. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version (architecture v2) |

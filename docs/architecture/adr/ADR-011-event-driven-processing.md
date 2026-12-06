# ADR-011: Event-driven processing

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Document intake, certificate generation and notifications run in response to events (FR-10, FR-21, FR-23).

## Options considered

1. AWS Lambda with Amazon EventBridge
2. Container workers

## Decision

AWS Lambda functions triggered by S3 and EventBridge events. Kept: it works and has no idle cost.

## Consequences

Simple, scale to zero.

## Requirements served

FR-10 – FR-14, FR-21, FR-23, INF-06

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

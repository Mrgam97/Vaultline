# ADR-008: Web front ends

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Separate client and staff portals (D-03, INF-02).

## Options considered

1. AWS Amplify Hosting, two apps
2. S3 static hosting behind CloudFront

## Decision

Two AWS Amplify Hosting apps; the staff app reachable only through AWS Verified Access (ADR-026).

## Consequences

Simple deployment of two separate front ends.

## Requirements served

FR-08 – FR-16, FR-27, NFR-15, NFR-16, NFR-19, INF-02

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

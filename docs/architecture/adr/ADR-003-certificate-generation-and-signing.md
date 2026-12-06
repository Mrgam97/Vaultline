# ADR-003: Certificate generation and signing

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed (blocked by AS-14) |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Certificates must match the verified policy record and carry a licensed producer's authorisation (FR-11, FR-35, NFR-09).

## Options considered

1. Generate PDFs server-side from the verified record on an ACORD 25-style template
2. Broker fills each certificate by hand

## Decision

Server-side generation from the verified record by fixed rules (INF-20), unique reference and integrity protection (SR-13). Signing approach waits for the user's decision on AS-14.

## Consequences

Fast and consistent; legal authority must be confirmed before auto-issue is switched on (RG-04).

## Requirements served

FR-10 – FR-14, FR-35, FR-41, NFR-04, NFR-09, SR-12, SR-13, INF-06, INF-20

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

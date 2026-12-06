# ADR-005: Staff cross-client access path

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Staff legitimately work across clients, which must not weaken client separation (NFR-29, SR-17 – SR-19).

## Options considered

1. Staff use the client API with elevated roles
2. A separate staff access service with approvals

## Decision

A separate staff access service: Lambda functions with AWS Step Functions for four-eyes approvals and just-in-time access; every read is audited with a reason.

## Consequences

Clear separation between client and staff paths; approval steps add a little delay for staff.

## Requirements served

NFR-29, FR-36, SR-17, SR-18, SR-19, INF-19

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

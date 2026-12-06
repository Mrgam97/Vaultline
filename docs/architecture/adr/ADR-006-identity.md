# ADR-006: Identity

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Two identity populations (clients and staff) with MFA and a client identifier in the token (INF-01).

## Options considered

1. Amazon Cognito, two user pools
2. One pool with groups
3. External identity provider

## Decision

Amazon Cognito with separate client and staff user pools; phishing-resistant MFA for staff and Client Admins (SR-15); client and role carried as token claims.

## Consequences

Managed service; separate pools keep staff and client sign-in apart.

## Requirements served

FR-01, FR-02, FR-05, NFR-23, SR-15, SR-16, SR-20, INF-01

## Per profile

Local profile signs in against the demo account's pools.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

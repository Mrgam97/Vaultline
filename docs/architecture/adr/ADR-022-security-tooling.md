# ADR-022: Security tooling

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Detection and configuration checks across accounts (NFR-20, SR-26).

## Options considered

1. GuardDuty, Security Hub and AWS Config
2. Third-party tooling

## Decision

Amazon GuardDuty, AWS Security Hub and AWS Config rules, delegated to a security tooling account.

## Consequences

Managed detection; Config rules check tags and encryption.

## Requirements served

NFR-20, NFR-33, SR-26

## Per profile

Demo: enabled in the single demo account.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

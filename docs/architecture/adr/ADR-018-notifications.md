# ADR-018: Notifications

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Reminders and outcomes are sent by email, link only (FR-21, NFR-30).

## Options considered

1. EventBridge Scheduler, Lambda and Amazon SES
2. Third-party email service

## Decision

EventBridge Scheduler triggers Lambda, which sends link-only emails through Amazon SES from an authenticated domain.

## Consequences

No policy details leave the system by email.

## Requirements served

FR-21, FR-22, NFR-30, SR-30, INF-08

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

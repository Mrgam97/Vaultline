# ADR-012: Asynchronous work

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Approvals, hand-offs and reminders are queued (FR-12, FR-21, FR-28).

## Options considered

1. Amazon SQS FIFO with a message group per client
2. Database polling

## Decision

Amazon SQS FIFO queues; message group set to the client so no queue mixes clients' order or visibility.

## Consequences

Ordered per client; consumers check the client again before acting (SR-04).

## Requirements served

FR-12, FR-21, FR-28, SR-04, INF-07

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

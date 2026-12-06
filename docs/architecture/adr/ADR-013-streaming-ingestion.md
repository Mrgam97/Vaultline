# ADR-013: Streaming ingestion

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

D-11 asks for a stream where high-volume ingestion exists. Release one has no high-volume ingestion; audit events are modest; insurer feeds (INF-17) are Later.

## Options considered

1. Amazon Kinesis Data Firehose for audit delivery only
2. Kinesis Data Streams or Amazon MSK

## Decision

Firehose for audit delivery only. **No Kinesis Data Streams or Kafka in release one**; revisit when INF-17 arrives.

## Consequences

No service without a requirement (D-11).

## Requirements served

FR-29, NFR-11, INF-11, INF-17

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

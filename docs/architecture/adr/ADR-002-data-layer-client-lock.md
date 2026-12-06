# ADR-002: Data-layer client lock

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Application checks alone would leave one bug between a client and another client's rows (SD-01, NFR-02).

## Options considered

1. PostgreSQL Row-Level Security keyed on a session client value
2. Separate schema per client
3. Separate database per client

## Decision

Aurora PostgreSQL Row-Level Security on every table holding client data; the client value is set from the verified token on each connection; application roles cannot bypass it.

## Consequences

One database to run; isolation proven by the bypass test in SR-03.

## Requirements served

NFR-02, SR-03, SR-04, INF-04

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

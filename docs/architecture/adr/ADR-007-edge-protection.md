# ADR-007: Edge protection

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Public entry points need TLS, filtering and rate limiting (NFR-03, NFR-06).

## Options considered

1. CloudFront with AWS WAF and Shield Standard
2. Direct public endpoints

## Decision

CloudFront in front of the portals and the chat endpoint, with AWS WAF managed rules and rate limits; Shield Standard.

## Consequences

One place for edge controls and caching of static assets.

## Requirements served

NFR-03, NFR-06, SR-31, INF-02

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

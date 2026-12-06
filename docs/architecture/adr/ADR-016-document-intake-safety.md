# ADR-016: Document intake safety

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

Uploaded files must be scanned and sanitised before use (SR-21, SR-37).

## Options considered

1. GuardDuty Malware Protection for S3, a sanitiser function and Amazon Textract
2. Third-party scanning

## Decision

GuardDuty Malware Protection for S3 on upload buckets, a sanitiser Lambda that strips active content and neutralises formulas, then Amazon Textract for scanned documents.

## Consequences

Managed scanning; only clean files reach storage and the knowledge base.

## Requirements served

FR-23, FR-24, SR-21, SR-37, INF-05, INF-10

## Per profile

Same module in every profile; demo uses smaller sizes only. Security settings identical (SR-33).

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

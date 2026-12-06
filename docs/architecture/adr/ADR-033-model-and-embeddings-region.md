# ADR-033: Model and embeddings region

> **Fictional company for training purposes.**

| | |
|---|---|
| **Status** | Proposed (D-18); depends on Q-03 and Q-04 |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |

## Context

All data and processing must stay in the United States (NFR-12, AS-13 open). In us-east-1, Titan Text Embeddings V2 runs in-region. Some Claude model versions run in-region in us-east-1; newer versions are offered through a US geographic cross-Region inference profile, which can route requests to us-east-1, us-east-2 or us-west-2. The security baseline for the threat model says no cross-region inference.

## Options considered

1. In-region only: choose a Claude version that runs in us-east-1
2. US geographic inference profile (US regions only)
3. Global inference profile

## Decision

**Embeddings: Titan Text Embeddings V2, in-region.** **Model: option 1 where the chosen version supports it; otherwise option 2.** Option 3 is never used. The model ID or inference profile ARN is pinned (SR-38) and an IAM condition limits the task role to it. Final choice waits for Q-03 (model version) and Q-04 (whether option 2 meets the residency rule), which the user decides in the threat model.

## Consequences

Option 1 keeps processing in one region but may limit the model version. Option 2 stays in the US and meets NFR-12 as written, but conflicts with the stricter baseline and spreads processing across three US regions. Either way, no data leaves the US.

## Requirements served

NFR-12, SR-29, SR-38, INF-09, AP-07, D-18

## Per profile

Same in every profile.

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version (architecture v2) |

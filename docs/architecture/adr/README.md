# Architecture Decision Records

> **Fictional company for training purposes.** Designed for production, built by me, deployed on demand for demonstration.

| ADR | Title | Status |
|---|---|---|
| [ADR-001](ADR-001-ai-knowledge-isolation.md) | AI knowledge isolation | Superseded by ADR-032 |
| [ADR-002](ADR-002-data-layer-client-lock.md) | Data-layer client lock | Proposed |
| [ADR-003](ADR-003-certificate-generation-and-signing.md) | Certificate generation and signing | Proposed (blocked by AS-14) |
| [ADR-004](ADR-004-deployment-profiles-and-cost.md) | Deployment profiles and cost | Proposed |
| [ADR-005](ADR-005-staff-cross-client-access-path.md) | Staff cross-client access path | Proposed |
| [ADR-006](ADR-006-identity.md) | Identity | Proposed |
| [ADR-007](ADR-007-edge-protection.md) | Edge protection | Proposed |
| [ADR-008](ADR-008-web-front-ends.md) | Web front ends | Proposed |
| [ADR-009](ADR-009-request-response-apis.md) | Request/response APIs | Proposed |
| [ADR-010](ADR-010-chat-service-platform.md) | Chat service platform | Superseded by ADR-028 |
| [ADR-011](ADR-011-event-driven-processing.md) | Event-driven processing | Proposed |
| [ADR-012](ADR-012-asynchronous-work.md) | Asynchronous work | Proposed |
| [ADR-013](ADR-013-streaming-ingestion.md) | Streaming ingestion | Proposed |
| [ADR-014](ADR-014-relational-database.md) | Relational database | Proposed |
| [ADR-015](ADR-015-object-storage-and-keys.md) | Object storage and keys | Proposed |
| [ADR-016](ADR-016-document-intake-safety.md) | Document intake safety | Proposed |
| [ADR-017](ADR-017-foundation-model-and-guardrails.md) | Foundation model and guardrails | Proposed |
| [ADR-018](ADR-018-notifications.md) | Notifications | Proposed |
| [ADR-019](ADR-019-secrets.md) | Secrets | Proposed |
| [ADR-020](ADR-020-observability.md) | Observability | Proposed |
| [ADR-021](ADR-021-audit-store.md) | Audit store | Proposed |
| [ADR-022](ADR-022-security-tooling.md) | Security tooling | Proposed |
| [ADR-023](ADR-023-cost-control-and-tagging.md) | Cost control and tagging | Proposed |
| [ADR-024](ADR-024-infrastructure-as-code.md) | Infrastructure as code | Accepted (D-13) |
| [ADR-025](ADR-025-delivery-pipeline.md) | Delivery pipeline | Proposed |
| [ADR-026](ADR-026-staff-portal-access.md) | Staff portal access | Proposed |
| [ADR-027](ADR-027-account-structure.md) | Account structure | Proposed |
| [ADR-028](ADR-028-container-platform.md) | Container platform for the chat service | Accepted (D-14) |
| [ADR-029](ADR-029-live-updates.md) | Live updates | Accepted (D-16): not adopted |
| [ADR-030](ADR-030-response-streaming.md) | Response streaming | Proposed (D-19) |
| [ADR-031](ADR-031-chat-orchestration.md) | Chat orchestration | Proposed (D-19) |
| [ADR-032](ADR-032-vector-store-and-knowledge-isolation.md) | Vector store and knowledge isolation | Proposed (D-17) |
| [ADR-033](ADR-033-model-and-embeddings-region.md) | Model and embeddings region | Proposed (D-18) |

Proposed ADRs become Accepted when the user agrees them. Accepted: ADR-024 (D-13), ADR-028 (D-14), ADR-029 (D-16). Superseded: ADR-001 (by ADR-032), ADR-010 (by ADR-028).

# Vaultline – Architecture v2

> **Fictional company for training purposes.** All data is simulated.
>
> **Designed for production, built by me, deployed on demand for demonstration.** The diagrams show the production design; it is documented, not run.

| | |
|---|---|
| **Owner** | Enterprise architect |
| **Date** | 6 December 2026 |
| **Status** | Draft for review (not signed off) |
| **Version** | v2 (supersedes architecture v0.4, DFDs v0.2, HLD v0.4 and deployment profiles v1) |
| **Inputs** | Requirements v4 and v5, secure design review v1.1, architecture v0.4, ADR-001 to ADR-027 |
| **Constraints** | AWS (D-07). Every artefact is judged first against the company-ending failure: one client seeing another client's data (D-05) |
| **Tailoring** | Small product: DFD Level 0, Level 1, two Level 2 diagrams (AI assistant, document ingestion), one runtime HLD, data entity catalogue, crossings table, component catalogue, profiles table, ADRs, traceability |

## 1. Change history

| Version | Date | Change | Decisions and ADRs |
|---|---|---|---|
| v0.3 | 6 Dec 2026 | First DFDs and HLD (not published) | ADR-001 – ADR-027 proposed |
| v0.4 | 6 Dec 2026 | Production labels, deployment profiles, AI zone, ECS on Fargate, Terraform | D-10 – D-15; ADR-010, ADR-024 accepted |
| **v2** | **6 Dec 2026** | AI model service drawn as its own external entity and trust boundary (TB-11); new Level 2 diagrams for the AI assistant and document ingestion, each step mapped to the OWASP LLM Top 10 (2025); classification on every flow; AI data entities; trust boundary crossings table; runtime HLD with network tiers, VPC endpoints and the log-archive account; profiles table setting by setting; six new ADRs | D-16 – D-19 (new); ADR-028 – ADR-033 (new); ADR-001 superseded by ADR-032; ADR-010 superseded by ADR-028 |

### New decisions in this version

Approved with the architecture v2 plan on 6 December 2026, and recorded in requirements v5.

| ID | Decision | ADR |
|---|---|---|
| D-16 | No live-update service or connections store in release one. Status changes reach the user on the next page load or through the chat stream; email carries links only | ADR-029 |
| D-17 | The knowledge base uses Bedrock Knowledge Bases on Aurora PostgreSQL (pgvector): one knowledge base per client, each with its own vector table and its own database credentials, plus a client metadata filter set by the server | ADR-032 |
| D-18 | Embeddings run in-region (us-east-1). The Claude model runs in-region if the chosen version supports it; otherwise a US-only geographic cross-Region inference profile is allowed (US regions only; never global) | ADR-033 |
| D-19 | Chat orchestration runs inside the chat service with a fixed tool allow-list (not Bedrock Agents); answers are streamed with server-sent events through the load balancer and CloudFront | ADR-030, ADR-031 |

## 2. Diagrams

All diagrams are editable draw.io files with PNG previews in `diagrams/`. Every flow carries a classification code: **P** public · **I** internal · **C** confidential · **CP** confidential, personal · **CF** confidential, financial.

| File | Shows | Answers the concern |
|---|---|---|
| `Vaultline_DFD_L0_v2` | The platform as one process P0; seven external entities; the AI model service (E5) inside its own boundary TB-11 | What enters and leaves the system, across which boundaries |
| `Vaultline_DFD_L1_v2` | Processes P1 – P8, stores D1 – D9, 24 numbered flows; TB-06 AI zone; TB-07 per-client zone; TB-11 around E5; the knowledge base (D5) and chat history (D6) as their own stores | Where client data flows and is stored, and which controls apply |
| `Vaultline_DFD_L2_assistant_v2` | Chat service P6 as steps 6.1 – 6.9 with flows a – r; each step mapped to the OWASP LLM Top 10 (2025) | How a question is answered safely |
| `Vaultline_DFD_L2_ingestion_v2` | Document intake P4 as steps 4.1 – 4.6: upload, quarantine, scan, sanitise, extract, chunk and label, embed and index | How an upload becomes searchable without carrying malware or instructions |
| `Vaultline_HLD_runtime_v2` | AWS runtime: edge and identity, VPC with public, private and isolated tiers, the AI zone, VPC endpoints, regional services, security tooling, log-archive and delivery | Network tiers, container platform, AI zone, private endpoints, account separation |

### 2.1 DFD Level 0 summary

| Flow | From → to | Data | Class | Boundary |
|---|---|---|---|---|
| 1, 2 | E1 Client users ↔ P0 | Sign-in, questions, uploads, certificate requests, claims; policies, certificates, answers | CP, CF | TB-01 |
| 3, 4 | E2 Staff ↔ P0 | Staff sign-in, verifications, approvals; client data one client at a time | CP, CF | TB-02, TB-08 |
| 5, 6 | P0 ↔ E5 AI model service | Screened prompt with one client's text; answers and embeddings | C | TB-06, TB-11 |
| 7 | P0 → E4 Email inboxes | Notification, link only | I | TB-09 |
| 8 | E7 Delivery pipeline → P0 | Signed builds and infrastructure | I | TB-10 |
| outside | E1 → E3 Certificate holder; E6 Insurer → E2 | Forwarded certificate; declarations page | C, CF | Outside the system |

### 2.2 DFD Level 2: AI assistant, step by step

| Step | What happens | Controls | OWASP LLM Top 10 (2025) |
|---|---|---|---|
| 6.1 | Check the token; bind the chat to the one client in the token | SR-01, SR-06, FR-40 | LLM02, LLM06 |
| 6.2 | Guardrail on the prompt (prompt attack, denied topic); rate and size limits | SR-08, SR-11 | LLM01, LLM10 |
| 6.3 | Retrieve from this client's knowledge base only, filter set by the server | SR-07, ADR-032 | LLM08, LLM02 |
| 6.4 | Read-only tools from the allow-list, called with the user's own token through the client API | SR-34, SR-35, FR-42 | LLM06 |
| 6.5 | Model call with a pinned version; retrieved clauses passed as data, never as instructions | SR-09, SR-38, ADR-033 | LLM03, LLM07, LLM01 (indirect) |
| 6.6 | Guardrail on the answer; contextual grounding check | SR-08, FR-18 | LLM09, LLM02 |
| 6.7 | Render as plain text with citations; never HTML, never executed | SR-10, SR-35 | LLM05 |
| 6.8 | Refusal path: standard reply; cover questions create a broker task | FR-19, D-04 | LLM09 |
| 6.9 | Mask and store the transcript; write an audit event for every step | SR-36, SR-22 | LLM02 |

### 2.3 DFD Level 2: document ingestion, step by step

| Step | What happens | Controls | OWASP LLM Top 10 (2025) |
|---|---|---|---|
| 4.1 | Upload API: type and size checks; client from token; staff loads for one client only | SR-01, SR-17 | – |
| 4.2 | Malware scan of the quarantined file; infected files held in D3x and never indexed | SR-21 | LLM04 |
| 4.3 | Sanitise: strip active content, neutralise formulas | SR-21 | LLM04 |
| 4.4 | Extract text (scanned documents) | SR-05 | – |
| 4.5 | Chunk and label each chunk trusted (broker-verified) or untrusted (client upload) | SR-37 | LLM04, LLM01 (indirect) |
| 4.6 | Embed in-region and index into this client's vector table with its own credentials | SR-07, D-17, D-18 | LLM08 |

## 3. Data entity catalogue

Owner says whose data it is for isolation. **Client key** says how each record is tied to one client. Retention marked **Question** has not been agreed and is listed in section 9.

| Entity | Owner | Classification | Client key | Store | Retention |
|---|---|---|---|---|---|
| Client (company) | Vaultline | C | `client_id` (the unit of isolation) | Aurora | Offboarding, then the retention period (FR-39, NFR-13) |
| Client user | Client | CP | `client_id` | Cognito client pool, Aurora | Until removed; audit kept |
| Staff user | Vaultline | CP | None (staff); assignments per client | Cognito staff pool, Aurora | Until leaver; audit kept |
| Broker assignment | Vaultline | I | `client_id` | Aurora | Life of assignment |
| Policy, coverage line | Client | CF | `client_id`, RLS | Aurora | 7 years after expiry (NFR-13) |
| Certificate holder | Client | CP (third party) | `client_id`, RLS | Aurora | With the certificate (NFR-13) |
| Certificate request, certificate | Client | C, CF | `client_id`, RLS; PDF in client bucket | Aurora, S3 | Immutable; 7 years after expiry (NFR-13) |
| Document | Client | C (may hold personal data) | Client bucket and KMS key | S3 | 7 years after policy expiry (NFR-13, AS-10) |
| Claim | Client | CP, CF | `client_id`, RLS | Aurora | 7 years after expiry (NFR-13) |
| Renewal questionnaire | Client | CF | `client_id`, RLS | Aurora | 7 years after expiry (NFR-13) |
| Audit event | Vaultline | I, tamper-evident | Records `client_id` and user | Log-archive S3 Object Lock | 7 years (NFR-13) |
| **AI conversation** | Client | C | `client_id`, RLS; one client per conversation (FR-40) | Aurora (D6) | 1 year (NFR-13); **conflicts with AS-10 (2 years), Q-01** |
| **AI message** (masked) | Client | C | Conversation's `client_id`, RLS | Aurora (D6) | As conversation; **Q-01** |
| **Tool-call record** | Client | CF | Conversation's `client_id`, RLS | Aurora (D6) | Not covered by NFR-13; **Question (Q-01)** |
| **Retrieval chunk and embedding** | Client | C | Per-client vector table and credentials, plus `client_id` metadata (D-17) | Aurora pgvector (D5) | Life of the source document; deleted with it |
| **Knowledge base index entry** | Client | C | One knowledge base per client | Bedrock Knowledge Bases | Life of the client; deleted at offboarding |
| **Guardrail event** | Vaultline | I (IDs and categories only, no text) | Records `client_id` | CloudWatch, log-archive | **Question (Q-02)** |
| **Model invocation record** | Vaultline | I (IDs, model version, tokens, latency; no prompt text) | Records `client_id` | CloudWatch, log-archive | **Question (Q-02)** |

No connection entity exists: there is no live-update service or connections store (D-16).

## 4. Trust boundary crossings

TB-01 to TB-10 are as in the secure design review v1.1. **TB-11 is new:** the boundary between Vaultline's accounts and the AI model service (Amazon Bedrock model, Guardrails and embeddings), run by AWS under the supplier terms (SR-29).

| Crossing | From → to | What crosses | Class | Controls at the crossing | Second lock | Requirements |
|---|---|---|---|---|---|---|
| X-01 Model call | Chat service (TB-06) → Bedrock model (TB-11) | Screened question, this client's clauses, tool results | C | Guardrail before and after; VPC endpoint; IAM role allowed only the pinned model and guardrail; no client ID or secrets in the prompt | Grounding check and output screening; data not used for training under the supplier terms | SR-08, SR-09, SR-29, SR-38, D-18 |
| X-02 Knowledge base retrieval | Chat service → per-client knowledge base and vector table (TB-07) | Query; matching chunks | C | Knowledge base ID looked up on the server from the token's client | Separate vector table and database credentials per client; `client_id` metadata filter set by the server | SR-07, NFR-02, D-17 |
| X-03 Document ingestion | Upload (TB-01) → quarantine → index (TB-07, TB-11 for embeddings) | Untrusted file; extracted text; chunks and vectors | C | Type and size checks; malware scan; sanitiser; trusted or untrusted label | Unscanned files never indexed; documents passed only as data | SR-21, SR-37, SR-09 |
| X-04 Tool call | Chat service → client API (TB-03) | Read-only request with the user's own token | CF | Allow-list and schema check; no client or user parameter | API authorisation and RLS as for any request | SR-34, SR-35, SR-01 – SR-03 |
| X-05 Answer stream | Chat service → browser (TB-01) | Screened answer and citations | C | Plain text only; WAF on the load balancer | Content security policy in the portal | SR-10, SR-35 |
| X-06 Transcript store | Chat service → chat history (TB-07) | Masked transcript | C | Masking of secrets and personal data | RLS by `client_id`; only Compliance can read | SR-36, SR-22 |

## 5. HLD runtime view

### 5.1 Network tiers

| Tier | Contains | Rule |
|---|---|---|
| Edge and identity (outside the VPC) | CloudFront, WAF, Shield, Amplify Hosting (two apps), API Gateway, Cognito, Verified Access | Only public entry points |
| Public subnets | Application Load Balancer for the chat stream | No compute |
| Private subnets | AI zone (ECS chat tasks with read-only tools), Lambda functions, staff access service, RDS Proxy | No public IPs |
| Isolated subnets | Aurora PostgreSQL | No route to the internet |
| VPC endpoints | Bedrock runtime and agent runtime, S3, KMS, Secrets Manager, SQS, ECR, CloudWatch Logs, STS, Textract | Egress to AWS services stays private |
| Accounts | Workload, security tooling, log-archive, delivery (pipeline identity) | Audit is written to a separate account |

### 5.2 Component catalogue

| Component | AWS service(s) | Requirements and controls | ADR |
|---|---|---|---|
| Client identity | Cognito (client pool); password and second-factor reset; federation with clients' own identity systems later (INF-18) | FR-01, FR-05, FR-07, NFR-23, SR-15, SR-16, SR-20, INF-18 | ADR-006 |
| Staff identity and access | Cognito (staff pool), AWS Verified Access | FR-02, FR-06, NFR-23, SR-15, INF-01, INF-02 | ADR-006, ADR-026 |
| Edge | CloudFront, AWS WAF, AWS Shield | NFR-03, NFR-06, SR-31 | ADR-007 |
| Client and staff portals | Amplify Hosting, two apps | FR-08 – FR-16, FR-27, FR-28, FR-30, NFR-15, NFR-16, NFR-19 | ADR-008 |
| Client API | API Gateway + Lambda, Cognito authoriser; claims reporting and updates, each claim assigned to one handler; Compliance-only export | FR-03, FR-04, FR-25, FR-26, FR-31, FR-37, SR-01, SR-02, SR-14 | ADR-009 |
| Chat service | ECS on Fargate behind an ALB with WAF; images in ECR | FR-17 – FR-20, FR-40, FR-42, NFR-07, SR-06, SR-34 – SR-36, INF-23 | ADR-028, ADR-030, ADR-031 |
| Read-only tools | Inside the chat service; call the client API as the user | FR-42, SR-34, SR-35 | ADR-031 |
| Foundation model and guardrails | Bedrock (Claude), Bedrock Guardrails | FR-19, FR-20, NFR-21, NFR-22, SR-08 – SR-11, SR-38 | ADR-017, ADR-033 |
| Knowledge base | Bedrock Knowledge Bases on Aurora pgvector, per-client table and credentials | FR-17, FR-18, NFR-02, NFR-08, SR-07, INF-09 | ADR-032 |
| Embeddings | Titan Text Embeddings V2, in-region | NFR-12, INF-09 | ADR-033 |
| Staff access service | Lambda + Step Functions | NFR-29, FR-36, SR-17 – SR-19, INF-19 | ADR-005 |
| Relational data | Aurora PostgreSQL Serverless v2, RLS, RDS Proxy | FR-13, FR-33, FR-34, NFR-02, SR-03, SR-04, INF-04 | ADR-002, ADR-014 |
| Documents | S3, a bucket and KMS key per client | FR-09, FR-23, SR-05, INF-05 | ADR-015 |
| Document intake | GuardDuty Malware Protection for S3, sanitiser Lambda, Textract | FR-23, FR-24, SR-21, SR-37, INF-10 | ADR-016 |
| Certificate service | Lambda; idempotent requests so a dropped connection never duplicates a certificate | FR-10 – FR-14, FR-35, FR-41, NFR-04, NFR-09, NFR-17, NFR-31, SR-12, SR-13, INF-06, INF-20 | ADR-003 |
| Work queues | SQS FIFO, message group per client | FR-12, FR-21, FR-28, NFR-05, SR-04, INF-07 | ADR-012 |
| Events and notifications | EventBridge Scheduler, Lambda, SES | FR-21, FR-22, NFR-30, SR-30, INF-08 | ADR-011, ADR-018 |
| Secrets and keys | Secrets Manager, KMS | SR-05, SR-24 | ADR-019 |
| Observability | CloudWatch, ID-only logs | NFR-20, NFR-26, SR-23, INF-13 | ADR-020 |
| Audit | CloudTrail organisation trail; Firehose to S3 Object Lock in the log-archive account | FR-29, NFR-11, SR-22, INF-11 | ADR-021, ADR-027 |
| Security tooling | GuardDuty, Security Hub, AWS Config | NFR-20, SR-26 | ADR-022 |
| Cost control | AWS Budgets, default tags | NFR-25, NFR-33 | ADR-023 |
| Delivery | GitHub Actions (OIDC), Terraform modules, `tfvars` per profile, release gates including the isolation suite | FR-32, NFR-27, SR-24, SR-25, SR-32, SR-33, INF-14, INF-15, INF-21 | ADR-024, ADR-025 |

Not used in release one: Kinesis Data Streams and Kafka (ADR-013), EKS (ADR-028), Bedrock Agents (ADR-031), a WebSocket or live-update service (ADR-029), OpenSearch Serverless (ADR-032).

## 6. Deployment profiles: production versus demo

This replaces section 3 of deployment profiles v1. Showcase and local are unchanged from v1. **Security is identical in every profile (SR-33).**

| Setting | Production | Demo | Security-relevant? |
|---|---|---|---|
| Accounts | Workload, security tooling, log-archive | One dedicated account (R-11, AS-30) | Audit location only; audit itself unchanged |
| Availability zones | Two or more | One | No |
| ECS chat tasks | Two or more, autoscaled | One, smallest size | No |
| Aurora capacity | Sized for NFR-10 | Minimum | No |
| Knowledge bases | One per client | One per fictional client (two) | No: same isolation |
| Bedrock model and guardrail versions | Pinned (SR-38) | Same pins | **Identical** |
| Embeddings | Titan V2 in-region | Same | **Identical** |
| VPC endpoints | All listed in 5.1 | Same set | **Identical** |
| WAF rules | Managed rule sets and rate rules | Same rules | **Identical** |
| Cognito MFA | Required; phishing-resistant for staff and Client Admins | Same | **Identical** |
| Verified Access for staff | On | On | **Identical** |
| Encryption (KMS per client, TLS) | On | On | **Identical** |
| Malware scanning and sanitiser | On | On | **Identical** |
| Audit retention (Object Lock) | 7 years | 1 day (teardown) | Retention only; capture identical |
| Budget alerts | Production budget | $25, alerts at 50%, 80%, 100% (AS-26) | No |
| Lifetime | Not run | Created before a demo, destroyed after, with the user's go each time | No |

## 7. Architecture decision records

| ADR | Title | Status |
|---|---|---|
| ADR-001 | AI knowledge isolation | **Superseded by ADR-032** |
| ADR-010 | Chat service platform | **Superseded by ADR-028** |
| ADR-028 | Container platform for the chat service | Accepted (D-14) |
| ADR-029 | Live updates | Accepted (D-16): not adopted in release one |
| ADR-030 | Response streaming | Proposed (D-19) |
| ADR-031 | Chat orchestration | Proposed (D-19) |
| ADR-032 | Vector store and knowledge isolation | Proposed (D-17) |
| ADR-033 | Model and embeddings region | Proposed (D-18); depends on Q-03 |

ADR-002 to ADR-009 and ADR-011 to ADR-027 are unchanged. The full index is in `adr/README.md`.

## 8. Baseline, target, gap

| | |
|---|---|
| **Baseline** | Architecture v0.4 plus Build 1 (sign-in, dashboard, chatbot). Build 1 code is not in the repository, so the baseline is still unverified (EA-01). |
| **Target** | This document |
| **Gaps from v0.4** | Separate TB-11 for the AI model service · per-client vector tables and credentials (ADR-032) · labelled trusted and untrusted chunks (SR-37) · quarantine and rejected-file stores · VPC endpoints for every AWS service used · explicit network tiers · model and embeddings region decision (ADR-033) |

## 9. Gaps and questions

| ID | Question | Why it matters | Recommended answer |
|---|---|---|---|
| Q-01 | How long are AI conversations, messages and tool-call records kept? NFR-13 says transcripts 1 year; AS-10 (open) says 2 years; tool-call records are not covered | Retention and deletion (LINDDUN); transcripts are client data | 1 year for all three, as NFR-13; close AS-10 to match; Compliance can place a hold |
| Q-02 | How long are guardrail events and model invocation records kept? | Investigation needs versus storage cost | 1 year in the log-archive account (IDs only, no text) |
| Q-03 | Which Claude model version, and does it run in-region in us-east-1? | If not, D-18 uses a US geographic inference profile that may process in us-east-2 or us-west-2 | Choose a version with in-region support if quality is acceptable; otherwise accept the US profile and record it against NFR-12 |
| Q-04 | Does a US-only cross-region inference profile meet the data residency rule (NFR-12, AS-13)? | The security baseline for the threat model says "no cross-region inference" | To be decided by the user in the threat model, step 1 |
| Q-05 | When is the chatbot built? | Build order | Already decided: built now, as the first item of the next build (D-15) |
| Q-06 | Embeddings residency | Titan Text Embeddings V2 runs in-region in us-east-1 | No action: in-region (D-18) |
| Q-07 | Build 1 code is not in the repository (EA-01) | The baseline cannot be checked | The Claude Code session pushes Build 1 on a branch |

## 10. Traceability

Checked by `tools/diagrams/check_traceability.py`. Results are in `2026-12-06_vaultline-traceability_v2.md`: every decision (D), functional requirement (FR), non-functional requirement (NFR), infrastructure need (INF) and security requirement (SR) appears on at least one architecture artefact (diagram, component catalogue, ADR, crossings table or profiles table), or is listed there as not architecturally significant with a reason.

## 11. Threat-model handover

For the secure design threat model, in this order (AI path first).

| Order | Item | Where |
|---|---|---|
| 1 | AI assistant steps 6.1 – 6.9 and flows a – r; OWASP LLM mapping | DFD L2 assistant, section 2.2 |
| 2 | Crossings X-01 (model call), X-02 (retrieval), X-04 (tool call) | Section 4 |
| 3 | Document ingestion 4.1 – 4.6, crossing X-03; trusted and untrusted labels | DFD L2 ingestion, section 2.3 |
| 4 | Per-client knowledge base design and its second lock | ADR-032 |
| 5 | Model region and residency conflict (Q-03, Q-04) | ADR-033 |
| 6 | Transcripts and AI logging retention (Q-01, Q-02) | Section 3 |
| 7 | TB-07 per-client zone across all stores | DFD L1 |
| 8 | Staff cross-client path TB-08 | DFD L1, ADR-005 |
| 9 | Network tiers, endpoints and account separation | HLD runtime, section 5.1 |
| 10 | Profiles: demo differences and R-11 | Section 6 |

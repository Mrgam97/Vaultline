# Vaultline – Architecture v0.4: DFDs and HLD

> **Superseded by architecture v2** (`2026-12-06_vaultline-architecture_v2.md`). This includes DFD Level 0 v0.2, DFD Level 1 v0.2 and HLD v0.4 in `diagrams/`; their v2 replacements are listed in architecture v2. Kept for history.

> **Fictional company for training purposes.** All data is simulated.
>
> **Designed for production, built by me, deployed on demand for demonstration.** The diagrams show the production design; it is documented, not run.

| | |
|---|---|
| **Owner** | Enterprise architect |
| **Date** | 6 December 2026 |
| **Status** | Superseded by architecture v2 |
| **Version** | v0.4 (DFDs v0.2, HLD v0.4) |
| **Inputs** | Requirements v4, secure design review v1.1, HLD v0.2 and v0.3 |
| **Tailoring** | Small product: DFD Level 0, DFD Level 1, one HLD, component table, ADRs, deployment profiles |

## Diagrams

| File | Shows |
|---|---|
| `diagrams/Vaultline_DFD_L0_v0.2.drawio` | The system as one process, its 7 external entities and the trust boundaries |
| `diagrams/Vaultline_DFD_L1_v0.2.drawio` | 8 processes, 9 stores, 24 numbered flows, trust boundaries TB-01 to TB-10 (the AI zone TB-06 drawn around the chat service and model), sensitive data and the SRs applied at each point |
| `diagrams/Vaultline_HLD_v0.4.drawio` | AWS components by account and zone, the numbered riskiest path (an AI assistant question) and the controls against cross-client leakage |

## Baseline, target, gap

| | |
|---|---|
| **Baseline** | HLD v0.2 (AWS) plus Build 1 (sign-in, dashboard, chatbot). **Build 1 code is not in the repository, so the baseline is unverified (EA-01).** |
| **Target** | HLD v0.4 below |
| **Gaps from v0.2** | Chat service on ECS on Fargate behind an Application Load Balancer, with read-only tools (D-14, FR-42) · Terraform modules with per-profile settings (D-13) · Certificate service and register · document intake pipeline (sanitiser, Textract) · work queues · notifications (scheduler, email) · staff access service (JIT, four-eyes) · second Cognito pool with phishing-resistant MFA · conversation history under RLS · append-only audit store in a log-archive account · security tooling account · release gates in the pipeline |

## Component table

| Component | AWS service(s) | Requirements and controls it meets |
|---|---|---|
| Client identity | Amazon Cognito (client pool) | FR-01, FR-05, NFR-23, SR-15, SR-16, SR-20 |
| Staff identity | Amazon Cognito (staff pool) + AWS Verified Access | FR-02, FR-06, NFR-23, SR-15, INF-01, INF-02 |
| Edge | CloudFront, AWS WAF, AWS Shield | NFR-03, NFR-06, SR-31, TM-24 |
| Client portal | AWS Amplify Hosting | FR-08 – FR-16, NFR-15, NFR-16, NFR-19 |
| Staff portal | Separate Amplify app behind Verified Access | FR-27, FR-28, FR-30, INF-02 |
| Client API | API Gateway + Lambda, Cognito authoriser | FR-03, FR-04, SR-01, SR-02, SR-14 |
| Staff access service | Lambda + Step Functions (approvals) | NFR-29, FR-36, SR-17 – SR-19, INF-19 |
| Client records, conversations, certificate register | Aurora PostgreSQL Serverless v2 with Row-Level Security | FR-33, FR-34, FR-13, NFR-02, SR-03, SR-04, INF-04 |
| Documents and certificate PDFs | Amazon S3, a bucket and KMS key per client | FR-09, FR-23, SR-05, INF-05 |
| Document intake | GuardDuty Malware Protection for S3, sanitiser Lambda, Amazon Textract | FR-23, FR-24, SR-21, INF-10 |
| AI knowledge | Bedrock Knowledge Base per client (pending ADR-001) | FR-17, NFR-02, SR-07, INF-09 |
| Chat service | Amazon ECS on Fargate behind an Application Load Balancer with AWS WAF; images in Amazon ECR | FR-17 – FR-20, FR-40, FR-42, NFR-07, SR-06, SR-34 – SR-36, INF-23 (ADR-010) |
| Foundation model | Amazon Bedrock (Claude) + Bedrock Guardrails | FR-19, FR-20, NFR-21, NFR-22, SR-08 – SR-11, SR-38 (ADR-017) |
| Certificate service | Lambda (fixed rules, PDF generation) | FR-10 – FR-14, FR-35, FR-41, NFR-04, NFR-09, SR-12, SR-13, INF-06, INF-20 |
| Work queues | Amazon SQS FIFO, message group per client | FR-12, FR-21, FR-28, SR-04, INF-07 |
| Notifications | EventBridge Scheduler, Lambda, Amazon SES | FR-21, FR-22, NFR-30, SR-30, INF-08 |
| Keys and secrets | AWS KMS, Secrets Manager | SR-05, SR-24 |
| Monitoring | CloudWatch | NFR-20, NFR-26, SR-23, INF-13 |
| Audit | CloudTrail organisation trail; Firehose to S3 Object Lock in a log-archive account | FR-29, NFR-11, SR-22, INF-11 |
| Security tooling | GuardDuty, Security Hub, AWS Config | NFR-20, SR-26, TM-22 |
| Cost control | AWS Budgets and default tags | NFR-25, NFR-33, AS-26 (ADR-023) |
| Delivery | GitHub Actions (OIDC), Terraform modules with a `tfvars` file per profile, release gates | NFR-27, SR-24, SR-25, SR-32, SR-33, INF-14, INF-15, INF-21 (ADR-024, ADR-025) |

## Controls not visible on the diagrams (built inside components)

SR-11 (AI rate and cost limits), SR-12 (four-eyes verification), SR-14 (expiring links), SR-16 (session revocation), SR-20 (invitations), SR-27 (incident response), SR-28 (privacy notices), SR-29 (AI supplier terms).

## Decisions

Every service has an ADR in `adr/` (ADR-001 to ADR-027). Accepted: ADR-010 (ECS on Fargate, D-14) and ADR-024 (Terraform, D-13). The rest are Proposed until the user agrees them. ADR-003 is blocked by AS-14.

## Environments

See `2026-12-06_vaultline-deployment-profiles_v1.md`: production (documented, not run), demo (on demand), showcase (static), local. Security is identical in every profile (SR-33).

## Next

1. Secure design checks the trust boundaries and controls on DFD Level 1 v0.2.
2. On the user's go: update the Confluence architecture page.

## Change history

| Version | Date | Change |
|---|---|---|
| v0.3 | 6 Dec 2026 | First DFDs and HLD v0.3 (not published) |
| v0.4 | 6 Dec 2026 | Production labels and deployment profiles (D-10); AI zone boundary and read-only tools (D-12); ECS on Fargate chat service (D-14); Terraform (D-13); restrained diagram palette |

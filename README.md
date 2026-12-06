# Vaultline

A client portal and staff workspace for a commercial insurance broker, with an AI assistant that answers only from each client's own policies.
Designed for production, built by me, deployed on demand for demonstration.

![Status](https://img.shields.io/badge/status-design%20and%20build%20in%20progress-475569)
![Cloud](https://img.shields.io/badge/cloud-AWS%20us--east--1-334155)
![Platform](https://img.shields.io/badge/platform-ECS%20Fargate%20and%20Lambda-334155)
![IaC](https://img.shields.io/badge/IaC-Terraform-334155)

> Vaultline is a fictional company created for training purposes. Kestrel Groundworks and Saffron Lane Hospitality are fictional clients. All data is simulated.

## Contents

- [Problem](#problem)
- [Capabilities](#capabilities)
- [Architecture](#architecture)
- [Technology](#technology)
- [Security by design](#security-by-design)
- [Key flows](#key-flows)
- [Environments](#environments)
- [Requirements](#requirements)
- [Delivery](#delivery)
- [Repository](#repository)
- [Status](#status)

## Problem

Owners and finance managers of small and mid-sized businesses often don't know what their insurance covers, miss renewal dates, and chase certificates and policy documents across emails and PDFs. Contractors in particular need a certificate of insurance naming the job's general contractor before they can start work, and waiting a day for a broker stops a crew.

**Success metric (target, not yet measured):** 70% of certificate requests completed in the portal without a broker, within three months of a client going live.

**Biggest risk:** one client seeing another client's data, including through the AI assistant or a hidden instruction in an uploaded document.

## Capabilities

| Area | Client users (Client Admin, Client User) | Vaultline staff (broker, claims, compliance, platform admin) |
|---|---|---|
| Policies | See every policy, limits, deductibles and renewal dates (premiums hidden from Client Users) | Load and verify policies against the insurer's declarations page |
| Certificates | Request a certificate naming a holder; standard requests issued automatically | Approve requests that change cover; verify any certificate by reference |
| Documents | Upload documents, scanned and cleaned before use | Bulk-load a client's documents and policy data |
| Claims | Report a claim with evidence and follow its status | Assigned claims handler updates status and requests information |
| AI assistant | Ask about cover and get answers quoting the exact clause; read-only look-ups of renewals, certificates and claims | Use the assistant for one assigned client at a time; receive hand-offs for "will it be paid?" questions |
| Renewals | Reminders at 60 and 30 days; online renewal questionnaire | Send questionnaires; see renewals due across assigned clients |
| Audit | Not applicable | Compliance reviews audit events and assistant transcripts, read-only |

## Architecture

The diagram shows the production design. It is documented, not run; the demo profile deploys the same modules on demand. Red dashed groups are trust boundaries.

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 330}, "themeVariables": {"background": "#FFFFFF", "primaryColor": "#F1F5F9", "primaryTextColor": "#0F172A", "primaryBorderColor": "#334155", "lineColor": "#64748B", "textColor": "#0F172A", "clusterBkg": "#FFFFFF", "clusterBorder": "#64748B", "edgeLabelBackground": "#FFFFFF", "fontFamily": "Helvetica, Arial, sans-serif"}}}%%
flowchart LR
    users["Client users"]
    staff["Vaultline staff"]

    subgraph edge_zone["Edge"]
        cdn["CloudFront and AWS WAF"]
        idc["Cognito: client pool"]
        ids["Cognito: staff pool"]
        va["Verified Access: staff portal"]
    end

    subgraph client_zone["TB-07 Per-client zone: one client at a time"]
        api["Client API: API Gateway and Lambda"]
        db[("Aurora PostgreSQL with RLS")]
        s3[("S3 bucket and KMS key per client")]
        cert["Certificate service: Lambda"]
        q[("SQS FIFO per client")]
    end

    subgraph ai_zone["TB-06 AI zone"]
        chat["Chat service: ECS on Fargate, read-only tools"]
        kb[("Knowledge base per client: own vector table")]
    end

    subgraph model_zone["TB-11 AI model service"]
        llm["Bedrock model, Guardrails, embeddings"]
    end

    subgraph staff_zone["TB-08 Staff cross-client path"]
        sas["Staff access service: JIT, four-eyes"]
    end

    audit[("Audit store: S3 Object Lock")]

    users --> cdn
    users --> idc
    cdn --> api
    cdn --> chat
    chat --> kb
    chat --> llm
    chat -- "read-only tools as caller" --> api
    api --> db
    api --> s3
    api --> cert
    cert --> q
    staff --> ids
    staff --> va --> sas
    sas --> db
    api --> audit
    chat --> audit
    sas --> audit

    classDef node fill:#F1F5F9,stroke:#334155,color:#0F172A
    classDef store fill:#FFFFFF,stroke:#334155,color:#0F172A
    class users,staff,cdn,idc,ids,va,api,cert,chat,llm,sas node
    class db,s3,q,kb,audit store
    style edge_zone fill:#FFFFFF,stroke:#64748B,color:#0F172A
    style client_zone fill:#FFFFFF,stroke:#DC2626,stroke-dasharray:6 4,color:#991B1B
    style ai_zone fill:#FFFFFF,stroke:#DC2626,stroke-dasharray:6 4,color:#991B1B
    style staff_zone fill:#FFFFFF,stroke:#DC2626,stroke-dasharray:6 4,color:#991B1B
    style model_zone fill:#FFFFFF,stroke:#DC2626,stroke-dasharray:6 4,color:#991B1B
```

Full diagrams ([architecture v2](docs/architecture/2026-12-06_vaultline-architecture_v2.md)): [HLD runtime](docs/architecture/diagrams/Vaultline_HLD_runtime_v2.png), [DFD Level 0](docs/architecture/diagrams/Vaultline_DFD_L0_v2.png), [DFD Level 1](docs/architecture/diagrams/Vaultline_DFD_L1_v2.png), [DFD Level 2: AI assistant](docs/architecture/diagrams/Vaultline_DFD_L2_assistant_v2.png), [DFD Level 2: document ingestion](docs/architecture/diagrams/Vaultline_DFD_L2_ingestion_v2.png).

## Technology

One platform per kind of workload; each choice has an ADR in [docs/architecture/adr](docs/architecture/adr/README.md).

| Workload | Technology | Why | ADR |
|---|---|---|---|
| Request/response APIs | API Gateway and AWS Lambda | Short, spiky requests; no idle cost | ADR-009 |
| Long-running chat service | Amazon ECS on Fargate | Streams answers, runs a tool loop, keeps warm connections | ADR-028 |
| Event-driven processing | AWS Lambda and EventBridge | Document intake, certificate PDFs, notifications | ADR-011 |
| Asynchronous work | Amazon SQS FIFO | Approvals, hand-offs and reminders, grouped per client | ADR-012 |
| Relational data | Aurora PostgreSQL Serverless v2 | Policy lifecycle and records, with Row-Level Security | ADR-014, ADR-002 |
| Documents | Amazon S3 with a KMS key per client | Separate storage and keys per client | ADR-015 |
| AI model and screening | Amazon Bedrock and Bedrock Guardrails | Managed model with input and output screening | ADR-017 |
| AI knowledge | Bedrock Knowledge Bases on Aurora pgvector, one per client with its own table and credentials | Retrieval limited to one client, with a second lock | ADR-032 |
| Identity | Amazon Cognito (two pools) | Separate client and staff sign-in with MFA | ADR-006 |
| Audit | CloudTrail, Firehose, S3 Object Lock | Append-only, outside application control | ADR-021 |
| Infrastructure | Terraform, one `tfvars` file per profile | Same modules for every environment | ADR-024 |
| Delivery | GitHub Actions with OIDC | No stored cloud keys; security gates | ADR-025 |

No stream platform is used in release one: there is no high-volume ingestion yet (ADR-013).

## Security by design

| Control | How it works | Requirement |
|---|---|---|
| Client from verified identity | The client is read only from the signed-in token, never from the request or the prompt | SR-01 |
| Deny by default | Every endpoint checks object-level and function-level permissions | SR-02 |
| Second lock in the database | Row-Level Security blocks other clients' rows even if application code is wrong | SR-03 |
| Separate stores and keys | One bucket, encryption key and knowledge base per client; every derived store listed and tested | SR-04, SR-05, SR-07 |
| One client per conversation | Every assistant conversation, including staff ones, is bound to one client | SR-06 |
| Assistant screening | Guardrails on prompts and answers; documents treated as data; plain-text answers | SR-08 – SR-10 |
| Read-only, scoped tools | Assistant tools take no client parameter and call the API with the caller's own permissions | SR-34 |
| Untrusted model output | Model output and tool requests are never executed or rendered as HTML | SR-35 |
| Strong sign-in | Phishing-resistant MFA for staff and Client Admins; short, revocable sessions | SR-15, SR-16 |
| Four-eyes for sensitive staff actions | Staff grants, policy verification and exports need a second person | SR-12, SR-17, SR-19 |
| Append-only audit | Audit events written to a store no application or administrator can alter | SR-22 |
| Same security in every profile | Security settings are fixed in the modules; a pipeline check fails any profile-specific change | SR-33 |

Threat model: STRIDE, LINDDUN, OWASP Top 10 for LLM Applications and MITRE ATLAS. See the [security review v1.1](docs/security/2026-12-06_vaultline-security-review_v1.1.md).

## Key flows

### Cross-client request refused and audited

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#FFFFFF", "actorBkg": "#F1F5F9", "actorBorder": "#334155", "actorTextColor": "#0F172A", "actorLineColor": "#64748B", "signalColor": "#334155", "signalTextColor": "#0F172A", "noteBkgColor": "#FFFFFF", "noteBorderColor": "#64748B", "noteTextColor": "#0F172A", "labelBoxBkgColor": "#F1F5F9", "labelTextColor": "#0F172A", "fontFamily": "Helvetica, Arial, sans-serif"}}}%%
sequenceDiagram
    participant U as Kestrel user
    participant A as Client API
    participant D as Aurora with RLS
    participant L as Audit store
    rect rgb(255, 255, 255)
    U->>A: GET Saffron Lane policy ID, with Kestrel token
    A->>A: Client taken from token: Kestrel
    A->>D: Query as Kestrel
    D-->>A: No rows (Row-Level Security)
    A-->>U: 404 Not found
    A->>L: Audit event: cross-client attempt
    Note over A,L: Repeated attempts raise an alert
    end
```

### Assistant refuses a hidden instruction

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#FFFFFF", "actorBkg": "#F1F5F9", "actorBorder": "#334155", "actorTextColor": "#0F172A", "actorLineColor": "#64748B", "signalColor": "#334155", "signalTextColor": "#0F172A", "noteBkgColor": "#FFFFFF", "noteBorderColor": "#64748B", "noteTextColor": "#0F172A", "labelBoxBkgColor": "#F1F5F9", "labelTextColor": "#0F172A", "fontFamily": "Helvetica, Arial, sans-serif"}}}%%
sequenceDiagram
    participant U as Kestrel user
    participant C as Chat service
    participant K as Kestrel knowledge base
    participant G as Guardrails
    participant M as Model
    participant L as Audit store
    rect rgb(255, 255, 255)
    U->>C: Question about cover
    C->>C: Bind chat to Kestrel (from token)
    C->>K: Retrieve, Kestrel only
    K-->>C: Clauses, one with a hidden instruction
    C->>G: Screen prompt and retrieved text
    G-->>C: Injection detected and removed
    C->>M: Question with Kestrel clauses as data
    M-->>C: Answer with citations
    C->>G: Screen answer
    C-->>U: Plain-text answer, Kestrel citations only
    C->>L: Audit event and masked transcript
    end
```

### Certificate request, end to end

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#FFFFFF", "actorBkg": "#F1F5F9", "actorBorder": "#334155", "actorTextColor": "#0F172A", "actorLineColor": "#64748B", "signalColor": "#334155", "signalTextColor": "#0F172A", "noteBkgColor": "#FFFFFF", "noteBorderColor": "#64748B", "noteTextColor": "#0F172A", "labelBoxBkgColor": "#F1F5F9", "labelTextColor": "#0F172A", "fontFamily": "Helvetica, Arial, sans-serif"}}}%%
sequenceDiagram
    participant U as Site manager
    participant A as Client API
    participant S as Certificate service
    participant D as Aurora
    participant Q as Broker queue
    participant L as Audit store
    rect rgb(255, 255, 255)
    U->>A: Request certificate naming the holder
    A->>S: Request, client from token
    S->>D: Read policy: active and broker-verified?
    alt Standard request on a verified policy
        S->>D: Record certificate in the register
        S-->>U: PDF ready, link expires in 15 minutes
    else Changes cover or policy unverified
        S->>Q: Route to the broker for approval
        S-->>U: Awaiting broker approval
    end
    S->>L: Audit event
    end
```

## Environments

Designed for production, deployed on demand for demonstration. One codebase and one set of Terraform modules; profiles differ only by settings.

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 330}, "themeVariables": {"background": "#FFFFFF", "primaryColor": "#F1F5F9", "primaryTextColor": "#0F172A", "primaryBorderColor": "#334155", "lineColor": "#64748B", "textColor": "#0F172A", "clusterBkg": "#FFFFFF", "clusterBorder": "#64748B", "edgeLabelBackground": "#FFFFFF", "fontFamily": "Helvetica, Arial, sans-serif"}}}%%
flowchart LR
    code["One codebase and Terraform modules"]
    subgraph profiles["Profiles: settings files only"]
        prod["Production: full design, documented, not run"]
        demo["Demo: one account, small sizes, created and destroyed per demo"]
        show["Showcase: static site and recorded walkthrough"]
        local["Local: laptop"]
    end
    sec["Security identical in every profile: sign-in and MFA, authorisation, client separation, encryption, audit, least privilege, secrets"]
    code --> prod
    code --> demo
    code --> local
    code --> show
    profiles --- sec

    classDef node fill:#F1F5F9,stroke:#334155,color:#0F172A
    classDef note fill:#FFFFFF,stroke:#334155,color:#0F172A
    class code,prod,demo,show,local node
    class sec note
    style profiles fill:#FFFFFF,stroke:#64748B,color:#0F172A
```

| Profile | What changes from production | Risk accepted |
|---|---|---|
| Production | Nothing: the reference design, not run | None |
| Demo | One account, one availability zone, minimum sizes, two fictional clients, 1-day audit retention | Audit store in the same account (R-11, awaiting acceptance) |
| Showcase | Static site and recording; no live system or data | None |
| Local | Runs on a laptop; identity from the demo account | None |

Details: [deployment profiles](docs/architecture/2026-12-06_vaultline-architecture_v2.md#6-deployment-profiles-production-versus-demo) and [demo plan](docs/demo/2026-12-06_vaultline-demo-plan_v1.md). Cloud resources are never created or destroyed without the owner's go for that run.

## Requirements

From [requirements v5](docs/requirements/2026-12-06_vaultline-requirements_v5.md). Most items are Draft or Open until the remaining assumptions are agreed.

| Type | Count | Examples |
|---|---|---|
| User stories | 21 | US-04 request a certificate naming a holder; US-21 assistant looks things up |
| Functional | 42 | FR-11 auto-issue only for verified policies; FR-42 read-only assistant tools |
| Non-functional | 33 | NFR-01 zero cross-client reads; NFR-04 standard certificate within 60 seconds |
| Infrastructure needs | 23 | INF-14 deployment profiles; INF-23 container platform for the chat service |
| Security | 38 | SR-03 database second lock; SR-33 same security in every profile |
| Decisions | 19 | D-10 design for production, deploy on demand; D-17 per-client knowledge base |
| Architecture decisions | 33 (2 superseded) | ADR-032 vector store and knowledge isolation; ADR-024 Terraform |
| Risks | 12 | R-01 cross-client exposure; R-12 assistant tool misuse |

## Delivery

| Stage | Method | Status |
|---|---|---|
| Requirements | Product owner process aligned to TOGAF requirements management | v5, draft, not signed off |
| Architecture | TOGAF ADM, tailored for a single product | Architecture v2: DFDs Level 0 to 2, runtime HLD, 33 ADRs, draft |
| Security design | STRIDE, LINDDUN, OWASP LLM Top 10, MITRE ATLAS | Review v1.1, not signed off |
| Backlog | Jira, Given/When/Then acceptance criteria | Earlier backlog in Jira; backlog for v5 follows security sign-off |
| Build 1 | Sign-in with four roles, policy dashboard, chatbot | Built in a separate workspace; not yet in this repository |
| Infrastructure | Terraform modules, one settings file per profile | Not started |
| Demo deployment | On demand, destroyed after each demo | Not yet deployed |
| Showcase | Static site and recorded walkthrough | Not started |

## Repository

```text
docs/
  requirements/      requirements v1 to v5
  architecture/      architecture note, deployment profiles, ADRs, reviews
    adr/             ADR-001 to ADR-033
    diagrams/        DFD Level 0, 1 and 2, HLD (.drawio and .png)
  security/          secure design reviews v1 and v1.1
  demo/              demo plan
tools/
  diagrams/          scripts that generate the diagrams and ADRs
CLAUDE.md            instructions for the coding agent
README.md
```

Planned when the build starts: `apps/` (client and staff portals), `services/` (API, chat service), `infra/` (Terraform modules and `environments/*.tfvars`) and `tests/` (isolation suite).

## Status

Designed for production, built by me, deployed on demand for demonstration. There are no real clients, users or traffic, and no uptime figures or penetration test results to report. All data is simulated.

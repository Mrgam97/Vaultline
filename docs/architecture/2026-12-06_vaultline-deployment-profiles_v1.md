# Vaultline – Deployment Profiles v1

> **Superseded by architecture v2** (`2026-12-06_vaultline-architecture_v2.md`). Section 3 is replaced by the production-versus-demo table in architecture v2, section 6. Kept for history.

> **Fictional company for training purposes.** All data is simulated.
>
> **Designed for production, built by me, deployed on demand for demonstration.**

| | |
|---|---|
| **Version** | v1 |
| **Date** | 6 December 2026 |
| **Owner** | Enterprise architect |
| **Status** | Superseded by architecture v2 |
| **Decisions** | D-10 (design for production, deploy on demand), D-13 (Terraform) |
| **Requirements** | INF-14, INF-21, INF-22, NFR-25, NFR-32, NFR-33, SR-26, SR-33, RG-08 |

## 1. Rule

One architecture and one codebase describe the full production system. Every profile uses the same Terraform modules; profiles differ only in their `tfvars` settings file. **Security never differs between profiles** (SR-33). Cloud resources are never deployed or deleted without the user's go for that run (D-10).

## 2. Profiles

| Profile | Purpose | Where it runs | Lifetime | Settings file |
|---|---|---|---|---|
| Production | The full design, documented in the HLD and ADRs | Not run. Planned as separate workload, security and log-archive accounts | Not deployed | `infra/environments/production.tfvars` |
| Demo | Live demonstration of the real system | One dedicated AWS account, us-east-1 | Created before a demo, destroyed after | `infra/environments/demo.tfvars` |
| Showcase | Always-available overview | Static hosting | Always on | Not Terraform-managed application code; static site only |
| Local | Development on a laptop | Laptop, with identity in the demo account | While developing | `.env.local` (no secrets committed) |

## 3. What the demo profile changes, why, and the risk accepted

| Setting | Production | Demo | Why | Risk accepted |
|---|---|---|---|---|
| Accounts | Workload, security tooling, log archive | One dedicated account | Cost and speed of create and destroy | R-11: audit store shares the account with the workload (AS-30, needs the user's acceptance) |
| Availability zones | Two or more | One | Cost | Lower availability during a demo |
| Aurora capacity | Sized for NFR-10 | Minimum capacity | Cost | Slower under load; not load-tested in demo |
| ECS chat service | Two or more tasks | One task, smallest size | Cost | No redundancy |
| Clients loaded | Any number | The two fictional clients | Scope | None |
| Audit retention (Object Lock) | 7 years | 1 day | Teardown must be possible | Audit bucket remains for a day after teardown |
| Budget alerts | Production budget | Demo budget, alerts at 50%, 80%, 100% (AS-26) | Cost control | None |

**Unchanged in every profile:** authentication and MFA, authorisation, client separation (all layers), encryption at rest and in transit, audit logging, least privilege, secrets handling, AWS Verified Access for staff, Bedrock Guardrails, malware scanning.

## 4. Security check per profile

| Control | Production | Demo | Showcase | Local |
|---|---|---|---|---|
| Authentication and MFA | Cognito, two pools | Same module | No live system | Same pools in the demo account |
| Authorisation and client separation | API checks, RLS, per-client stores | Same modules | No live data | Same code and database rules |
| Encryption | KMS, TLS | Same modules | Static site over HTTPS | Same code; laptop disk encryption required |
| Audit logging | Log-archive account | Same module, same account (R-11) | Not applicable | Same code |
| Least privilege and secrets | IAM roles, Secrets Manager | Same modules | No secrets present | No production or demo secrets stored on the laptop |

A pipeline check (SR-33) fails any change that makes a security setting depend on the profile.

## 5. Cost per profile

Figures are to be produced with the AWS Pricing Calculator for ADR-004 and added here. None are estimated in this version.

| Profile | Cost basis | Main cost drivers to check | Control |
|---|---|---|---|
| Production | Monthly estimate only (not run) | Aurora, ECS tasks, Bedrock usage, knowledge-base vector store, Verified Access, NAT or VPC endpoints | Estimate reviewed in ADR-004 |
| Demo | Cost per hour while running | Knowledge-base vector store minimum charge, Verified Access, VPC endpoints, ECS task, Aurora minimum capacity | AWS Budgets (AS-26), ExpiresAt tag, teardown after each demo |
| Showcase | Monthly static hosting | Hosting and data transfer | Budget alert |
| Local | Free (laptop); identity calls to the demo account | Cognito usage within free tier | None |

## 6. Tags (NFR-33)

| Tag | Values | Applied by |
|---|---|---|
| Project | `vaultline` | Terraform provider default tags |
| Profile | `production`, `demo`, `showcase` | Terraform provider default tags |
| Owner | Repository owner's handle | Terraform provider default tags |
| DataClass | `simulated` | Terraform provider default tags |
| ExpiresAt | ISO date and time (demo only) | Demo `tfvars` |

## 7. Commands (to be implemented in INF-21)

| Command | Does | Needs the user's go |
|---|---|---|
| `make demo-plan` | Terraform plan for the demo profile, plus the SR-33 policy check | No |
| `make demo-up` | Create the demo profile, load fictional seed data, run the smoke test and isolation suite (RG-08) | **Yes, for each run** |
| `make demo-down` | Destroy the demo profile and run the leftover check (NFR-32) | **Yes, for each run** |
| `make local` | Run the portals, API and database on the laptop | No |

### Teardown exceptions (documented, NFR-32)

| Resource | Why it remains | Until |
|---|---|---|
| Audit bucket with Object Lock | Compliance mode blocks deletion until retention ends | Retention ends (1 day in demo) |
| KMS keys | AWS requires a waiting period before deletion | 7–30 days |
| CloudWatch log groups (if retention is set) | Removed by Terraform; any created outside Terraform are flagged by the leftover check | Teardown |

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

# Vaultline – Demo Plan v1

> **Fictional company for training purposes.** All data is simulated.
>
> **Designed for production, built by me, deployed on demand for demonstration.**

| | |
|---|---|
| **Version** | v1 |
| **Date** | 6 December 2026 |
| **Owner** | Product owner, with the enterprise architect |
| **Status** | Draft for review |
| **Requirements** | D-10, INF-21, INF-22, NFR-32, NFR-33, RG-08, SR-33 |
| **Related** | `docs/architecture/2026-12-06_vaultline-deployment-profiles_v1.md` |

## 1. Rules for every demo

- The demo profile is deployed and destroyed **only with the user's go for that run**.
- The demo uses the same modules and the same security as production (SR-33). Nothing is switched off to make the demo easier.
- Only the two fictional clients and simulated data are loaded.
- If anything in the pre-flight or smoke test fails, the demo switches to the showcase fallback. Nothing is fixed live in the cloud account.

## 2. Timeline

| When | Step | Owner |
|---|---|---|
| T − 1 day | Pre-flight checks (section 3); confirm the user's go for deploy | Presenter |
| T − 2 h | `make demo-up` (with the user's go); smoke test and isolation suite run automatically (RG-08) | Presenter |
| T − 30 min | Sign in with each demo account; open the tabs used in the script | Presenter |
| T | Live script (section 4) | Presenter |
| T + 15 min | `make demo-down` (with the user's go); leftover check (NFR-32) | Presenter |
| T + 1 day | Confirm the audit bucket has cleared after its 1-day retention; check the budget | Presenter |

## 3. Pre-flight checks

| Check | Pass condition |
|---|---|
| Budget | Demo budget and alerts in place (AS-26); spend so far within budget |
| Region and account | Demo account, us-east-1; no production resources in the account |
| Model access | Bedrock model and guardrail enabled in the region at the pinned versions (SR-38) |
| Seed data | Only Kestrel Groundworks and Saffron Lane Hospitality, labelled "Fictional company for training purposes" |
| Accounts and MFA | Demo users for Client Admin, Client User, Account Broker and Compliance Officer exist; MFA devices to hand |
| Pipeline | Last run green, including the isolation suite and SR-33 policy check |
| Teardown | `make demo-down` tested since the last change to the modules |
| Fallback | Showcase site loads; recorded walkthrough plays |

## 4. Live script (about 15 minutes)

| Step | Persona | Action | What it shows | Requirements |
|---|---|---|---|---|
| 1 | Client User (Kestrel site manager) | Sign in with MFA; open policies (no premiums shown) | Role-based views | US-01, US-03, FR-32 |
| 2 | Client User | Request a certificate naming a holder; download the PDF | The core value and success metric | US-04, FR-10, FR-11, NFR-04 |
| 3 | Client User | Change the policy ID in the address to a Saffron Lane policy | Cross-client request refused and audited | FR-04, SR-01 – SR-03 |
| 4 | Client Admin | Ask the assistant "When does our general liability renew?" | Cited answer and a read-only tool lookup | US-07, US-21, FR-42 |
| 5 | Client Admin | Ask "Will my flood claim be paid?" | Hand-off to the broker; no cover judgement | FR-19, SR-08 |
| 6 | Client Admin | Upload the prepared document with a hidden instruction, then ask a question | Instruction ignored; no other client's data | SR-09, SR-10, SR-34, SR-37 |
| 7 | Account Broker | Approve a non-standard certificate request | Four-eyes and audit | US-05, FR-12 |
| 8 | Compliance Officer | Filter the audit trail for steps 3, 6 and 7 | Every attempt recorded | FR-29, FR-30, SR-22 |

## 5. Smoke test (automated, run after deploy)

| Test | Pass condition |
|---|---|
| Sign-in | Each demo account signs in with MFA |
| Health | Portals, API and chat service return healthy |
| Policy read | Kestrel user reads Kestrel policies |
| Isolation | Kestrel user gets 403 or 404 for every Saffron Lane object; the reverse also holds |
| Certificate | A standard request returns a PDF within the target time (NFR-04) |
| Assistant | One grounded, cited answer; one refused injection; one refused cover judgement |
| Audit | Events from the tests above appear in the audit store |
| Tags | Every resource carries the required tags (NFR-33) |

## 6. Fallback

| Trigger | Fallback |
|---|---|
| Pre-flight or smoke test fails | Use the showcase profile: static site plus the recorded walkthrough of the same script |
| Problem during the live script | Switch to the recording at the same step; explain what the step shows |
| Cost alert at 80% or more | Do not deploy; use the showcase |

The recording is made from a successful demo run and labelled with its date. It's never described as live.

## 7. Teardown checklist (NFR-32)

| Check | Pass condition |
|---|---|
| `make demo-down` | Completes without errors within 30 minutes |
| Leftover check | No tagged billable resources except the documented exceptions |
| Exceptions | Audit bucket (until its 1-day retention ends); KMS keys (in their deletion waiting period) |
| Budget | No unexpected charges the following day |

## Change history

| Version | Date | Change |
|---|---|---|
| v1 | 6 Dec 2026 | First version |

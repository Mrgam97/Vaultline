from diag import Diagram

FICT = "<i>Fictional company for training purposes</i>"
d = Diagram("hld", 2300, 1400)
d.text("<b>Vaultline – High-Level Design v0.4 (AWS) · Production design: documented, not run</b><br/>"
       f"{FICT} · v0.4 · 6 Dec 2026 · Owner: Enterprise architect · Status: draft for review · Supersedes HLD v0.3<br/>"
       "Concern: which components deliver requirements v4, where they sit, and how client isolation is enforced · Designed for production, built by me, deployed on demand for demonstration",
       20, 8, 1500, 60, size=13)

d.zone("Internet", 20, 80, 230, 1010, "grey")
ORG = d.zone("Production: AWS Organization, us-east-1 · workload, security and log-archive accounts (SR-26, NFR-12)", 270, 60, 1705, 1320, "blue")
WL = d.zone("Workload account", 285, 95, 1680, 980, "blue")
d.zone("Private VPC: Lambda in private subnets, VPC endpoints only, no public data access", 540, 120, 1410, 940, "green")
ZC = d.zone("Per-client zone TB-07: every resource scoped to ONE client (SR-04)", 545, 240, 1095, 790, "red")
d.zone("Staff path TB-08", 290, 760, 240, 240, "orange")
d.zone("Security tooling account", 290, 1095, 560, 260, "red")
d.zone("Log-archive account (append-only)", 1100, 1095, 560, 260, "purple")
d.zone("Delivery", 1680, 1095, 280, 260, "grey")

cu = d.node("<b>Client users</b><br/>Client Admin, Client User", 40, 300, 190, 70, "ext")
st = d.node("<b>Vaultline staff</b><br/>Broker, Claims, Compliance,<br/>Platform Admin", 40, 820, 190, 80, "ext")

cog_c = d.node("<b>Amazon Cognito</b><br/>client user pool, MFA<br/>token: client + role", 305, 110, 210, 80, "id_svc")
cf = d.node("<b>CloudFront + AWS WAF</b><br/>+ Shield, rate limits", 305, 300, 210, 70, "edge_svc")
amp_c = d.node("<b>Client portal</b><br/>AWS Amplify Hosting", 305, 420, 210, 70, "edge_svc")
cog_s = d.node("<b>Amazon Cognito</b><br/>staff pool, phishing-<br/>resistant MFA (SR-15)", 305, 640, 210, 85, "id_svc")
amp_s = d.node("<b>Staff portal</b><br/>separate Amplify app behind<br/>AWS Verified Access", 305, 790, 210, 75, "edge_svc")
staff_svc = d.node("<b>Staff access service</b><br/>Lambda + Step Functions:<br/>JIT, four-eyes (SR-17 – 19)", 305, 885, 210, 95, "app_svc")

alb = d.node("<b>Application Load Balancer</b><br/>chat streaming, AWS WAF", 570, 280, 200, 60, "edge_svc")
api = d.node("<b>Client API</b><br/>API Gateway + Lambda<br/>Cognito authoriser<br/>(SR-01, SR-02)", 570, 470, 200, 110, "app_svc")
aurora = d.node("<b>Aurora PostgreSQL</b><br/>Serverless v2, Row-Level<br/>Security on client (SR-03)", 560, 770, 230, 75, "data_svc")
intake = d.node("<b>Document intake</b><br/>GuardDuty Malware Scan →<br/>sanitiser Lambda → Textract", 830, 280, 210, 95, "app_svc")
d.zone("AI zone TB-06 (SR-34 – SR-38)", 815, 398, 1135, 215, "orange")
ai = d.node("<b>Chat service</b><br/>ECS on Fargate (ADR-010)<br/>one client per chat, read-<br/>only tools gateway (SR-34)", 830, 440, 210, 115, "app_svc")
cert = d.node("<b>Certificate service</b><br/>Lambda: fixed rules +<br/>PDF from verified data", 830, 700, 210, 95, "app_svc")
s3 = d.node("<b>Amazon S3</b><br/>bucket + KMS key per client", 1110, 240, 250, 60, "data_svc")
kb = d.node("<b>Bedrock Knowledge Base</b><br/>per client (ADR-001)", 1110, 325, 250, 60, "data_svc")
conv = d.node("<b>Conversation history</b><br/>Aurora tables, RLS", 1110, 540, 250, 55, "data_svc")
reg = d.node("<b>Certificate register</b><br/>Aurora, immutable rows;<br/>PDFs in client bucket", 845, 945, 230, 70, "data_svc")
sqs = d.node("<b>Amazon SQS FIFO</b><br/>message group = client", 1390, 900, 240, 60, "data_svc")

kms = d.node("<b>KMS + Secrets Manager</b><br/>per-client keys, no secrets<br/>in code (SR-05)", 1680, 190, 240, 80, "plat_svc")
bedrock = d.node("<b>Amazon Bedrock</b><br/>Claude model + Guardrails:<br/>prompt attack, denied topic,<br/>grounding (VPC endpoint)", 1680, 420, 240, 110, "ai_svc")
notify = d.node("<b>Notifications</b><br/>EventBridge Scheduler +<br/>Lambda + Amazon SES", 1680, 690, 240, 85, "plat_svc")
cw = d.node("<b>CloudWatch</b><br/>logs + alarms, IDs only<br/>(SR-23, NFR-20)", 1680, 840, 240, 80, "plat_svc")

sec = d.node("<b>GuardDuty · Security Hub</b><br/>· AWS Config rules", 310, 1150, 260, 80, "sec_svc")
bud = d.node("<b>AWS Budgets + tags</b><br/>alerts 50/80/100% (AS-26)", 595, 1150, 230, 70, "plat_svc")
trail = d.node("<b>CloudTrail</b><br/>organisation trail", 1120, 1150, 220, 70, "sec_svc")
audit = d.node("<b>Audit store</b><br/>Firehose → S3 Object Lock<br/>(compliance mode, SR-22)", 1365, 1150, 270, 90, "sec_svc")
gh = d.node("<b>GitHub Actions</b><br/>OIDC, no stored keys", 1695, 1140, 250, 70, "plat_svc")
cdk = d.node("<b>Terraform modules + release gates</b><br/>tfvars per profile (D-13)<br/>scans, isolation suite (SR-32, SR-33)", 1695, 1240, 250, 90, "plat_svc")

# riskiest path: a chatbot question (numbered)
d.edge(cu, cog_c, "1. Sign in + MFA")
d.edge(cu, cf, "2. HTTPS")
d.edge(cf, amp_c, "")
d.edge(amp_c, alb, "3. Chat stream + JWT")
d.edge(alb, ai, "4. Stream to chat service")
d.edge(amp_c, api, "API calls + JWT")
d.edge(ai, api, "Read-only tool<br/>calls as caller")
d.edge(ai, kb, "5. Retrieve: this<br/>client's KB only", both=True)
d.edge(ai, bedrock, "6. Generate with Guardrails (in + out)", both=True)
d.edge(ai, conv, "7. Transcript")
d.edge(ZC, audit, "8. Audit events from every component")
# other flows
d.edge(api, aurora, "RLS", both=True)
d.edge(api, intake, "Upload")
d.edge(intake, s3, "Clean file")
d.edge(intake, kb, "Sync")
d.edge(api, cert, "Certificate<br/>request")
d.edge(cert, aurora, "Verified<br/>policy")
d.edge(cert, reg, "Certificate")
d.edge(cert, sqs, "Non-standard → broker")
d.edge(ai, sqs, "Cover question → hand-off")
d.edge(sqs, notify, "Due items")
d.edge(st, cog_s, "Sign in")
d.edge(st, amp_s, "")
d.edge(amp_s, staff_svc, "")
d.edge(staff_svc, aurora, "One client,<br/>JIT, audited", both=True)
d.edge(staff_svc, sqs, "Approvals, hand-offs", both=True)
d.edge(gh, cdk, "")
d.edge(gh, WL, "Deploy via pipeline only", dashed=True)

d.node("<b>Riskiest path: a client asks the AI assistant</b><br/>"
       "1  Sign in with MFA; token carries client + role<br/>"
       "2  HTTPS through CloudFront and WAF<br/>"
       "3  Portal opens a chat stream with the token<br/>"
       "4  Chat service takes the client from the token<br/>"
       "    only and binds the chat to that one client<br/>"
       "5  Retrieval from that client's knowledge base<br/>"
       "6  Bedrock generates; Guardrails screen the<br/>"
       "    prompt, retrieved text and answer<br/>"
       "7  Transcript stored under RLS; read-only tools<br/>"
       "    call the API with the caller's token<br/>"
       "8  Every step writes an audit event to the<br/>"
       "    append-only store",
       1990, 90, 295, 350, "note", size=11)
d.node("<b>Controls against the biggest risk</b><br/>(one client seeing another's data)<br/>"
       "• Client from verified token only (SR-01)<br/>"
       "• Deny-by-default checks on every call (SR-02)<br/>"
       "• Aurora RLS as the second lock (SR-03)<br/>"
       "• Bucket, key, knowledge base per client<br/>"
       "   (SR-04, SR-05, SR-07)<br/>"
       "• One client per chat, staff too (SR-06)<br/>"
       "• Guardrails + documents as data +<br/>"
       "   plain-text answers (SR-08 – SR-10)<br/>"
       "• Staff access JIT, four-eyes (SR-17 – 19)<br/>"
       "• SQS message group per client; no<br/>"
       "   shared cache (SR-04)<br/>"
       "• Isolation suite blocks release (SR-32)",
       1990, 455, 295, 390, "note", size=11)
d.node("<b>Open decisions (ADRs)</b><br/>"
       "ADR-001 knowledge base per client vs<br/>   shared with enforced filter<br/>"
       "ADR-002 RLS confirmed as data lock<br/>"
       "ADR-003 certificate signing (AS-14)<br/>"
       "ADR-004 deployment profiles and cost<br/>"
       "ADR-005 staff access path<br/>"
       "ADR-010 ECS on Fargate (D-14)<br/>"
       "ADR-024 Terraform (D-13)<br/>"
       "Baseline: Build 1 not in repo (EA-01)",
       1990, 860, 295, 240, "note", size=11)
d.node("<b>Deployment profiles (D-10)</b><br/>Production: this design, documented, not run<br/>Demo: same modules, one account, small sizes,<br/>   created before a demo, destroyed after<br/>Showcase: static front end + recorded walkthrough<br/>Local: laptop<br/><b>Security identical in all profiles (SR-33)</b>",
       1990, 1115, 295, 150, "note", size=10)
d.node("<b>Legend</b><br/>Grey box = component · Red dashed = trust boundary<br/>Grey line = account or network",
       1990, 1275, 295, 60, "note", size=10)

d.to_drawio("Vaultline_HLD_v0.4.drawio", "HLD v0.4 (AWS)")
d.to_svg("Vaultline_HLD_v0.4.svg")
print("ok")

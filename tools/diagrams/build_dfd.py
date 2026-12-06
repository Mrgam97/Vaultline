from diag import Diagram

FICT = "<i>Fictional company for training purposes</i>"
META = "v0.2 · 6 Dec 2026 · Owner: Enterprise architect · Status: draft for review<br/><b>Production design: documented, not run.</b> Demo, showcase and local profiles use the same design with identical security (D-10, SR-33)"

# ================= DFD LEVEL 0 =================
d = Diagram("dfd-l0", 1400, 860)
d.text(f"<b>Vaultline – DFD Level 0 (context)</b><br/>{FICT} · {META}<br/>"
       "Concern: what enters and leaves the system, and across which trust boundaries", 20, 6, 1300, 76, size=13)
z_int = d.zone("Internet / outside Vaultline (untrusted)", 20, 90, 330, 740, "grey")
z_aws = d.zone("Vaultline AWS accounts, US region (TB-01, TB-02 at the edge)", 400, 90, 600, 740, "blue")
z_ai = d.zone("AI zone boundary (TB-06)", 1040, 270, 330, 170, "orange")
z_out = d.zone("Third parties", 1040, 470, 330, 360, "grey")

e3 = d.node("<b>E3 Certificate holder</b><br/>(e.g. general contractor)<br/>no account", 60, 120, 250, 80, "ext")
e1 = d.node("<b>E1 Client users</b><br/>Client Admin, Client User", 60, 300, 250, 70, "ext")
e2 = d.node("<b>E2 Vaultline staff</b><br/>Broker, Claims Handler,<br/>Compliance, Platform Admin", 60, 520, 250, 90, "ext")
e6 = d.node("<b>E6 Insurer</b><br/>(issues declarations pages)", 60, 720, 250, 70, "ext")

p0 = d.node("<b>P0 Vaultline platform</b><br/>client portal · staff portal<br/>certificates · AI assistant<br/>audit<br/><i>isolation between clients (TB-07)</i>", 530, 330, 340, 220, "proc", size=12)

e5 = d.node("<b>E5 AI model and guardrails</b><br/>(managed AI service)", 1070, 320, 270, 80, "ext")
e4 = d.node("<b>E4 Email inboxes</b><br/>clients and staff", 1070, 520, 270, 70, "ext")
e7 = d.node("<b>E7 Delivery pipeline</b><br/>source code and builds", 1070, 700, 270, 70, "ext")

d.edge(e1, p0, "1. Sign-in, questions, uploads,<br/>certificate requests, claims<br/>2. Policies, certificates, answers,<br/>claim status", both=True)
d.edge(e2, p0, "3. Staff sign-in, policy data,<br/>verifications, approvals<br/>4. Client data, one client at a time,<br/>audited", both=True)
d.edge(p0, e5, "5. Prompt + one client's text<br/>6. Answer", both=True)
d.edge(p0, e4, "7. Notification:<br/>link only, no details")
d.edge(e7, p0, "8. Signed builds and<br/>infrastructure (pipeline only)", dashed=True)
d.edge(e1, e3, "Client forwards certificate<br/>(outside the system)", dashed=True)
d.edge(e6, e2, "Declarations page<br/>(outside the system)", dashed=True)

d.node("<b>Legend</b><br/>Rectangle = external entity · Ellipse = process<br/>Red dashed box = trust boundary · Dashed arrow = outside the system<br/>Flows 1–6 carry sensitive data (personal, financial or confidential)",
       430, 720, 540, 90, "note", size=11)
d.to_drawio("Vaultline_DFD_L0_v0.2.drawio", "DFD Level 0")
d.to_svg("Vaultline_DFD_L0_v0.2.svg")

# ================= DFD LEVEL 1 =================
d = Diagram("dfd-l1", 2220, 1300)
d.text(f"<b>Vaultline – DFD Level 1</b><br/>{FICT} · {META}<br/>"
       "Concern: where client data flows and is stored, and which controls apply at each boundary", 20, 4, 1500, 64, size=12)
d.zone("Internet (untrusted) TB-01 / TB-02", 20, 80, 250, 1190, "grey")
AWS = d.zone("Vaultline AWS accounts (US region)", 285, 70, 1640, 1200, "blue")
ZC = d.zone("Per-client data zone TB-07: every process and store works for ONE client at a time (SR-04)", 545, 240, 1095, 770, "red")
d.zone("Staff cross-client path TB-08", 290, 780, 240, 200, "orange")
d.zone("AI zone TB-06: chat service with tools gateway, guardrails, model (SR-34 – SR-38)", 815, 388, 1105, 245, "orange")
d.zone("Log-archive account (append-only)", 545, 1060, 560, 140, "purple")
d.zone("Third parties TB-09 / TB-10", 1940, 600, 265, 440, "grey")

E1 = d.node("<b>E1 Client users</b><br/>Client Admin, Client User", 40, 300, 210, 70, "ext")
E2 = d.node("<b>E2 Vaultline staff</b><br/>Broker, Claims, Compliance,<br/>Platform Admin", 40, 820, 210, 90, "ext")

P1 = d.node("<b>P1 Authenticate</b><br/>MFA, token with<br/>client + role (SR-15)", 320, 100, 190, 90, "proc")
D1 = d.node("<b>D1 Identity stores</b><br/>client pool · staff pool", 305, 250, 220, 50, "store")
P3 = d.node("<b>P3 Staff access</b><br/>JIT, four-eyes, reason<br/>logged (SR-17 – SR-19)", 305, 825, 210, 100, "proc")

P2 = d.node("<b>P2 Client API</b><br/>client from token, deny<br/>by default (SR-01, SR-02)", 570, 480, 200, 100, "proc")
D2 = d.node("<b>D2 Client records</b><br/>policies, claims, users<br/>(RLS, SR-03)", 560, 770, 230, 60, "store")
P4 = d.node("<b>P4 Document intake</b><br/>scan, sanitise, extract<br/>(SR-21)", 830, 280, 200, 95, "proc")
P6 = d.node("<b>P6 Chat service</b><br/>one client per chat; read-<br/>only tools, no client<br/>parameter (SR-06 – SR-10,<br/>SR-34, SR-35)", 820, 435, 220, 125, "proc")
P5 = d.node("<b>P5 Certificate service</b><br/>fixed rules, verified<br/>data (SR-12, SR-13)", 830, 720, 200, 95, "proc")
D3 = d.node("<b>D3 Client documents</b><br/>per-client store + key (SR-05)", 1110, 250, 240, 50, "store")
D5 = d.node("<b>D5 AI knowledge</b><br/>this client only (SR-07)", 1110, 330, 240, 50, "store")
D6 = d.node("<b>D6 Conversations</b><br/>transcripts", 1110, 540, 240, 50, "store")
D4 = d.node("<b>D4 Certificates + register</b><br/>immutable, verifiable (SR-13)", 845, 940, 230, 50, "store")
D7 = d.node("<b>D7 Work queues</b><br/>approvals, hand-offs, reminders", 1390, 900, 240, 50, "store")

E5 = d.node("<b>E5 AI model</b><br/>+ guardrails", 1700, 470, 190, 80, "ext")
P7 = d.node("<b>P7 Notify + schedule</b><br/>link only (NFR-30)", 1680, 690, 200, 80, "proc")

P8 = d.node("<b>P8 Audit writer</b>", 565, 1105, 180, 70, "proc")
D8 = d.node("<b>D8 Audit store</b><br/>append-only (SR-22)", 830, 1115, 240, 50, "store")
D9 = d.node("<b>D9 Logs + telemetry</b><br/>IDs only (SR-23)", 1180, 1115, 230, 50, "store")

E4 = d.node("<b>E4 Email inboxes</b>", 1965, 700, 215, 60, "ext")
E7 = d.node("<b>E7 Delivery pipeline</b><br/>scans + isolation gate<br/>(SR-24, SR-25, SR-32)", 1965, 900, 215, 90, "ext")

d.edge(E1, P1, "1. Sign-in + MFA and token", both=True)
d.edge(P1, D1, "", both=True)
d.edge(E1, P2, "2. Requests and responses,<br/>expiring links", both=True)
d.edge(P2, D2, "3. Read/write<br/>as client", both=True)
d.edge(P2, P4, "4. Upload")
d.edge(P4, D3, "5. Clean file")
d.edge(P4, D5, "6. Text")
d.edge(P2, P5, "7. Certificate<br/>request")
d.edge(P5, D2, "8. Verified<br/>policy")
d.edge(P5, D4, "9. Certificate")
d.edge(P5, D7, "10. Non-standard → broker")
d.edge(P2, P6, "11. Question")
d.edge(P6, D5, "12. Retrieve", both=True)
d.edge(P6, E5, "13. Screened prompt and answer", both=True)
d.edge(P6, D6, "14. Transcript")
d.edge(P6, D7, "15. Cover question → hand-off")
d.edge(D7, P7, "16. Due items")
d.edge(P7, E4, "17. Link-only email")
d.edge(E2, P3, "18. Requests (JIT)")
d.edge(P3, D2, "19. One client,<br/>reason logged", both=True)
d.edge(P3, D7, "20. Approve, reply", both=True)
d.edge(ZC, P8, "21. Audit events from every process")
d.edge(P8, D8, "22. Append")
d.edge(E7, AWS, "23. Deploys (pipeline only)", dashed=True)
d.edge(P6, D2, "24. Read-only tool<br/>lookups as caller (RLS)", pos=0.72)

d.node("<b>Legend</b><br/>Rectangle = external entity<br/>Ellipse = process<br/>Two lines = data store<br/>Red dashed box = trust boundary<br/>Sensitive data: D1–D6 and<br/>flows 2, 4, 19<br/>SR-xx = security requirement<br/>All processes also send<br/>ID-only telemetry to D9.",
       35, 980, 220, 200, "note", size=11)
d.node("<b>Open decisions</b><br/>ADR-001 AI knowledge per client<br/>vs shared with enforced filter<br/>ADR-002 data-layer isolation<br/>ADR-005 staff access path<br/>ADR-010 chat service platform",
       300, 1050, 220, 130, "note", size=10)
d.to_drawio("Vaultline_DFD_L1_v0.2.drawio", "DFD Level 1")
d.to_svg("Vaultline_DFD_L1_v0.2.svg")
print("ok")

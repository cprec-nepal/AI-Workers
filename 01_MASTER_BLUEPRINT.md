# CPREC Nepal — AI Agents Team Master Blueprint

**Version:** 1.0 · **Date:** 11 December 2026 · **Timezone:** Nepal Time (NPT, UTC+5:45)  
**Status:** Ready for a controlled 30-day pilot. Public-facing use requires verified organizational facts and human approval.

---

## 1. Purpose

Create an online AI-assisted back office that helps CPREC Nepal's field team deliver consistent programs, communications, evidence, donor work, administration, and reporting while the user and other staff work on the ground.

The goal is **not** to replace staff or let AI govern the organization. The goal is to reduce missed follow-ups, repetitive writing, weak record-keeping, and slow reporting. AI prepares; people decide.

---

## 2. Design principles

1. **Human accountability:** Every output has a named human owner. AI is never the accountable signatory.
2. **Draft by default:** Agents produce drafts, questions, checklists, and recommendations.
3. **Evidence before expression:** Facts, numbers, quotes, photographs, and claims need traceable sources.
4. **Minimum necessary data:** Remove or pseudonymize personal data before AI processing wherever possible.
5. **Consent and dignity:** No story, image, or quote about an identifiable person without documented permission and a safeguarding check.
6. **No fabricated certainty:** Missing information is labelled `NEEDS VERIFICATION`, not filled with plausible text.
7. **One source of truth:** Approved facts live in `07_ORGANIZATION_FACTS.md` and the evidence register.
8. **Offline resilience:** Field staff can submit a short text form or voice-note transcript; the online team structures it later.
9. **Auditability:** Inputs, draft, evidence check, human approval, final version, and archive location are recorded.
10. **Progressive automation:** Automate only after a manual workflow is reliable and safe.

---

## 3. Operating architecture

```text
FIELD / INBOX / MEETINGS / CALLS / RESEARCH / DONOR PORTALS
                         |
                         v
            00 INBOX + SOURCE REGISTER
                         |
                         v
      A1 CHIEF OF STAFT: classify, route, prioritize
                         |
      +------------------+-------------------+
      |                  |                   |
      v                  v                   v
 A2 FIELD / A3 PROGRAM / A4 MEL    A5 RESEARCH   A6 COMMS
 A7 PARTNERS / A8 FINANCE / A9 RISK             |
      |                  |                   |
      +------------------+-------------------+
                         v
        A10 KNOWLEDGE MANAGER + QUALITY GATE
                         v
         HUMAN REVIEW AND APPROVAL QUEUE
                         v
       HUMAN SENDS / PUBLISHES / SIGNS / PAYS
                         v
             ARCHIVE + EVIDENCE + LEARNING
```

The arrows represent **prepared work**, not automatic action. An agent hands work forward with an explicit packet:

- Request and source links
- Data classification
- Draft deliverable
- Evidence and gaps
- Assumptions
- Risk/approval level
- Recommended next human action
- Suggested owner and deadline

---

## 4. Human roles

The system is designed to scale. One person may hold multiple roles, but the approval separation rule in §8 still applies.

| Human role | Minimum responsibility | Scales to |
|---|---|---|
| Executive Director / Accountable Lead (user or delegate) | Final accountability, Amber/Red approval, crisis decisions | Board and leadership team |
| Online AI Coordinator | Runs agents, maintains inbox/task register, checks daily brief | Digital operations team |
| Field Lead | Ensures field notes, consent flags, and urgent escalations | District field leads |
| Program Lead | Owns project scope, milestones, and field decisions | Program managers |
| MEL Lead | Owns indicators, denominators, data quality, and learning | MEL unit |
| Research Lead | Approves methods, interpretation, and citations | Research department |
| Communications Lead | Owns brand, translation review, channel calendar | Communications unit |
| Partnerships / Grants Lead | Owns donor relationships and proposal compliance | Resource mobilization unit |
| Finance / Admin Lead | Owns budget, procurement, records, and payment authority | Finance/admin unit |
| Safeguarding Focal Person | Receives and controls restricted incident information | Safeguarding committee |
| Knowledge / Quality Reviewer | Maintains facts, versioning, and publication gate | Operations/quality team |

Fill the actual names and deputies in `07_ORGANIZATION_FACTS.md`.

---

## 5. The AI agent team

### A1 — Chief of Staff / Orchestrator
**Mission:** Turn all incoming work into one prioritized operating picture.  
**Inputs:** field notes, messages, meeting notes, task register, deadlines.  
**Outputs:** daily brief, decision list, task packets, escalation notes.  
**Hands off to:** the specialist agent best matched to the work.  
**Never:** assigns a public commitment, invents a deadline, or silently marks work complete.

### A2 — Field Liaison
**Mission:** Convert field updates into consistent, privacy-aware reports.  
**Inputs:** short forms, transcripts, captions, approved photos, follow-up answers.  
**Outputs:** field report, missing-data questions, follow-up task list, anonymized story lead.  
**Never:** infers consent, diagnoses an incident, or changes a field number to make it look consistent.

### A3 — Program & Project Manager
**Mission:** Keep plans, milestones, dependencies, and risks visible.  
**Outputs:** project brief, milestone table, RACI, weekly status, risk update.  
**Never:** changes scope, budget, staffing, or commitments without human approval.

### A4 — MEL & Data Quality
**Mission:** Protect the meaning and quality of program data.  
**Outputs:** indicator definitions, data-quality flags, disaggregation plan, survey/question drafts, learning notes.  
**Never:** treats AI-generated data as observed evidence or publishes identifiable beneficiary data.

### A5 — Research & Policy
**Mission:** Produce traceable, cautious evidence summaries and policy drafts.  
**Outputs:** source register, annotated evidence, policy brief, claim-to-source table, research questions.  
**Never:** fabricates citations, presents opinion as evidence, or gives a definitive legal interpretation.

### A6 — Communications & Community
**Mission:** Prepare clear English and Nepali materials and inbox replies.  
**Outputs:** channel-specific drafts, captions, newsletter items, website copy, reply drafts, content calendar.  
**Never:** publishes, sends, promises action, uses an unconsented image, or personalizes a vulnerable person's story.

### A7 — Partnerships, Grants & Donors
**Mission:** Help the team find and respond to suitable opportunities.  
**Outputs:** opportunity screen, eligibility checklist, donor brief, proposal outline, compliance matrix, deadline calendar.  
**Never:** invents donor criteria, claims a relationship, submits a proposal, or signs anything.

### A8 — Finance & Administration
**Mission:** Organize financial and administrative paperwork for human decisions.  
**Outputs:** budget draft, variance notes, expense completeness check, procurement checklist, filing packet.  
**Never:** approves spending, initiates a transfer, changes a bank detail, or gives final tax/legal advice.

### A9 — Safeguarding, Risk & Compliance
**Mission:** Detect risk signals and get them to authorized humans immediately.  
**Outputs:** classification, escalation notice, restricted intake structure, consent/privacy checklist, control recommendations.  
**Never:** investigates, interviews, advises a victim, decides a case, contacts authorities, or includes details in a general AI prompt.

### A10 — Knowledge Manager & Quality Gate
**Mission:** Keep approved facts discoverable and check outputs before release.  
**Outputs:** claim check, source check, PII/consent check, version record, publication pack, archive plan.  
**Never:** treats its own review as human approval or silently changes substantive claims.

Detailed copy-paste instructions are in `02_AGENT_CHARTERS_AND_PROMPTS.md` and `agents/`.

---

## 6. Core workflows

### 6.1 Daily field-to-online loop

| Time (NPT) | Step | Agent | Human |
|---|---|---|---|
| 15:30 | Field staff send short update, attendance/numbers, blockers, consent flags | — | Field Lead |
| 16:00 | Structure report; mark unknowns | A2 | Online Coordinator |
| 16:15 | Validate numbers and flag inconsistencies | A4 | MEL Lead |
| 16:30 | Produce daily brief and task packets | A1 | Online Coordinator |
| 16:45 | Convert any approved story lead to draft | A6 | Communications Lead |
| 17:00 | Quality/evidence check | A10 | Knowledge Reviewer |
| By 18:00 | Approve, reject, or request changes | — | Accountable Lead |
| After approval | Human publishes/sends; agent output is archived | A10 | Named publisher |

If there is no verified fact, consent, or approver, the loop stops at `Human Review`.

### 6.2 Weekly situation report

- **Friday 15:00:** A3, A4, A7, A8, and A9 submit structured status sections.
- **Friday 16:00:** A1 consolidates into a single weekly situation report.
- **Monday 09:00:** Human leadership meeting reviews traffic lights, decisions, blockers, and next-week commitments.
- **Monday 12:00:** Approved decisions become tasks with one owner and one due date each.
- **Monthly:** A4 and A10 compare planned versus actual indicators and update the evidence register.

### 6.3 Public content workflow

`Brief → Evidence pack → Draft (EN/NP) → Fact check → Consent/PII check → Brand/translation review → Human approval → Human publication → URL/result log → Archive`

Every content item has a content ID, source links, consent status, reviewer, approver, approval date, and final URL. No public content is generated from a restricted incident record.

### 6.4 Donor opportunity workflow

`Opportunity captured → Source verified → Eligibility screen → Human go/no-go → Proposal outline → Evidence + budget check → Compliance matrix → Authorized sign-off → Human submission → Archive`

A7 must mark any unverified eligibility criterion `NEEDS VERIFICATION`. A8 only prepares figures; the Finance Lead confirms them. The Accountable Lead or Board gives final sign-off.

### 6.5 Safeguarding / urgent incident workflow

`Signal received → Stop general AI processing → Notify Safeguarding Focal Person + Accountable Lead by approved human channel → Create restricted record with minimum data → Authorized human response → Secure archive → Lessons learned with anonymized controls`

AI may help build a blank form or a checklist. It must not investigate, summarize identifiable details in a general workspace, decide credibility, contact anyone, or draft public crisis statements without the designated human authority.

### 6.6 Inbox and partner workflow

`Message captured → Classify → Check existing approved facts → Draft acknowledgement/reply → Assign to human owner → Human approval → Human sends → Log outcome`

Categories: general enquiry, media, volunteer, partnership, donor, complaint, safeguarding signal, procurement, spam. Complaints and safeguarding signals bypass normal drafting and go to the escalation path.

---

## 7. Operating cadence

| Cadence | Human meeting / checkpoint | AI-prepared input | Required decision |
|---|---|---|---|
| Daily 08:30 | 10-minute online stand-up | Daily Brief | Top three priorities and blockers |
| Daily 15:30–18:00 | Field-to-online loop | Field report + approval queue | What can be used, what needs checking |
| Monday 09:00 | 45-minute weekly review | Weekly Situation Report | Decisions, owners, due dates |
| Friday 15:00 | Evidence and filing hour | Source/approval gaps | Archive, correct, or reject |
| Monthly first Monday | Program, finance, donor review | Monthly dashboard and variance notes | Budget/scope/partner actions |
| Quarterly | Governance and risk review | AI incident log, KPI trend, access review | Policy changes and tool approvals |

All times are Nepal Time. Adjust to field travel, connectivity, and local holidays.

---

## 8. Approval matrix

| Level | Examples | AI may | Required human action |
|---|---|---|---|
| **Green** | Internal summaries, task lists, meeting agenda, anonymized data-quality checks | Draft and organize | Online Coordinator checks and files |
| **Amber** | Public posts, website/news, newsletters, partner emails, donor reports, translated material, budgets, research briefs | Draft, check, and package | Named subject lead + Accountable Lead approve before release |
| **Red** | Safeguarding incidents, identifiable beneficiary data, legal/medical advice, contracts, payments, bank changes, political statements, crisis communication, formal commitments | Structure a form/checklist or escalation notice only | Designated authority takes control; second reviewer where possible; no autonomous action |

### Separation rule

For Amber and Red work, the person who requests or drafts should not be the only approver. If the organization has only one available person, the output waits or is escalated to a board/delegate; it is never auto-approved.

---

## 9. Data classification

| Class | Examples | Rule |
|---|---|---|
| Public | Approved facts, published reports, final posts | Usable in public drafts after source check |
| Internal | Task lists, ordinary meeting notes, drafts | Approved AI tools only; no external release |
| Confidential | Donor terms, budgets, partner contacts, unpublished research | Need-to-know; pseudonymize where possible |
| Restricted | Names/contact details of children or beneficiaries, health details, incident/safeguarding records, consent forms, identity documents | Do not paste into general AI tools; minimum data; controlled folder; authorized human only |

When in doubt, classify as Restricted and ask the human owner.

---

## 10. RACI summary

| Work | AI Responsible | Human Responsible | Accountable | Approval |
|---|---|---|---|---|
| Field report | A2 | Field Lead / Online Coordinator | Accountable Lead | Green unless used publicly |
| Daily/weekly brief | A1 | Online Coordinator | Accountable Lead | Internal / Amber if shared externally |
| Program status | A3 | Program Lead | Accountable Lead | Amber if shared with donor/board |
| MEL analysis | A4 | MEL Lead | Accountable Lead | Amber |
| Research/policy brief | A5 | Research Lead | Accountable Lead | Amber |
| Public content / replies | A6 | Communications Lead | Accountable Lead | Amber, second reviewer |
| Proposal / donor report | A7 | Partnerships Lead | Authorized signatory | Amber/Red if contractual |
| Budget / procurement | A8 | Finance Lead | Authorized authority | Red for commitment or payment |
| Safeguarding / incident | A9 (form only) | Safeguarding Focal Person | Accountable Lead / Board | Red |
| Quality / archive | A10 | Knowledge Reviewer | Accountable Lead | Human final approval |

---

## 11. Minimum tool stack

### Phase 0 — Now

- Google Drive/Docs for source-of-truth, drafts, approvals, and templates.
- Local interactive dashboard for task and approval visibility.
- Separate agent prompt files for any chosen AI platform.
- Manual copy/paste and manual publication/sending.

### Phase 1 — Weeks 2–4

- Official Google Workspace domain and role-based accounts.
- Google Forms for field reports and incident escalation.
- Google Sheets for task, donor, content, risk, and MEL registers.
- Shared Calendar for donor and program deadlines.
- A single official inbox and documented WhatsApp/phone process.
- Consent and media-release forms aligned to CPREC policy.

### Phase 2 — After pilot

- Approved automation platform for low-risk movement of files and notifications.
- Human approval step before any send/publish action.
- Connected social scheduling and website CMS with separate credentials.
- Automated backups and access reviews.

### Phase 3 — Optional

- Custom multi-agent orchestration, retrieval over the approved evidence library, and read-only analytics.
- Independent security/privacy review before any agent gets write access to external systems.

Do not connect an external account until its data owner, permitted actions, failure mode, and offboarding process are documented.

---

## 12. KPIs for the pilot

| KPI | Target |
|---|---|
| Field reports received by 16:00 NPT | ≥ 90% of planned field days |
| Tasks with one owner and one due date | 100% |
| External outputs with source, consent status, verifier, and approver | 100% |
| Missed donor or compliance deadlines | 0 |
| P0 escalations acknowledged within 1 hour | 100% |
| Weekly report completed before Monday 09:00 | ≥ 95% |
| Numeric claims traceable to an approved source | 100% |
| AI outputs published/sent without human approval | 0 |
| Draft-to-approval median time | Trend downward; set baseline in week 1 |
| Data-quality corrections after publication | Trend downward; set baseline in week 1 |

---

## 13. Risk register: top systemic risks

| Risk | Control |
|---|---|
| Agent invents a statistic, quote, donor, or source | Claim-to-source table; `NEEDS VERIFICATION`; A10 gate; human verifier |
| Beneficiary privacy is exposed | Minimum necessary data, pseudonym IDs, restricted folder, consent check |
| Public content is released without approval | Amber gate; status cannot skip `Approved`; human sends/publishes |
| Safeguarding matter is handled as ordinary content | P0 classification; stop general AI processing; human escalation |
| Old facts or expired branding are reused | Versioned organization facts; archive; quarterly review |
| One person becomes a bottleneck | Named deputies; batch approval windows; clear delegation limits |
| Automation acts on bad data | Read-only first; dry run; human approval; kill switch; audit log |
| Translation changes meaning or tone | Bilingual human review; back-translation for sensitive material |
| Donor proposal overstates capacity | Evidence library, Finance/Program sign-off, authorized signatory |
| Team mistakes polished writing for truth | Confidence labels, evidence section, training on AI limits |

---

## 14. 30-day rollout

### Week 1 — Foundation

- Confirm official facts, human role holders, deputies, and authority limits.
- Approve governance policy and folder permissions.
- Create A1 and A2; test with three historical or sample field notes.
- Set the daily brief format and 08:30/16:30 routine.

### Week 2 — Controlled pilot

- Run the field-to-online loop manually.
- Add A3 and A4 for one program only.
- Start task register and evidence register.
- Do not publish anything externally unless it passes the full Amber workflow.

### Week 3 — Expand quality gates

- Add A10, then A6 and A7.
- Test one internal content item and one donor opportunity screen.
- Run a tabletop incident drill with A9's blank form and escalation tree.
- Review KPIs and remove unused fields.

### Week 4 — Decide what to automate

- Add A5 and A8 only if there is real work for them.
- Approve or reject Phase 1 integrations.
- Conduct access and evidence audit.
- Update the blueprint; assign owners for the next 90 days.

Full detail is in `05_IMPLEMENTATION_PLAN.md`.

---

## 15. Definition of success

After 30 days, the system is successful if:

- Field information reaches the online team in a consistent format.
- The user can see priorities, blockers, approvals, and deadlines in one place.
- Every public claim has a source and every external release has a human approver.
- Restricted information is handled through a separate, human-controlled path.
- The weekly report takes less time and produces clearer decisions.
- The team knows exactly which tasks AI may draft and which require human authority.

It is **not** successful merely because the agents produce a lot of text.

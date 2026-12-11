# CPREC Nepal — AI Operations Hub: Start Here

**Version:** 1.0  
**Prepared:** 11 December 2026 (Nepal Time, UTC+5:45)  
**Operating principle:** AI agents prepare work; people make decisions, approve external communication, and remain accountable.

---

## 1. What has been built

This package is a practical, platform-agnostic operating system for an AI-assisted online team supporting CPREC Nepal's field work.

It contains:

1. **A 10-agent team** with clear missions, boundaries, handoffs, and copy-paste system prompts.
2. **A master blueprint** covering workflows, cadence, human roles, approval gates, KPIs, and phased technology.
3. **Standard operating procedures** for field reporting, content, donors, incidents, inbox triage, and weekly reporting.
4. **An AI governance and risk policy** with Green/Amber/Red approval levels and data-protection rules.
5. **A 30-day implementation plan** and setup checklist.
6. **Ready-to-use templates** for field reports, weekly reports, project briefs, donor tracking, content approval, evidence, meetings, and restricted incident intake.
7. **Working spreadsheets** for tasks, donors, content approvals, risks, and MEL indicators.
8. **An interactive local dashboard** with an agent directory, task board, approval queue, daily brief builder, workflow diagrams, and JSON import/export.
9. **Separate agent prompt files** and `agent_prompts.json` for configuring each role in an AI platform or automation tool.

---

## 2. Important: what this system does and does not do now

### It does now

- Converts messy field updates into structured drafts, reports, tasks, and briefings.
- Maintains a repeatable review-and-approval process.
- Keeps evidence, decisions, risks, and deadlines in a common structure.
- Gives you copy-paste instructions for creating each AI agent in the platform of your choice.
- Works with the connected Google Drive and Google Docs account and with local workspace files.
- Stores dashboard changes in the browser's local storage and allows JSON backup/restore.

### It does not yet do automatically

- Publish to Facebook, LinkedIn, Instagram, TikTok, or a website.
- Send or reply to email, messages, or WhatsApp.
- Access calendars, forms, a CRM, payment systems, or bank accounts.
- Make grants, contracts, purchases, payments, or public commitments.
- Investigate safeguarding incidents or make legal, medical, employment, or beneficiary-eligibility decisions.
- Operate 24/7 as persistent autonomous agents.

Those capabilities require additional connected accounts, credentials, automation, a named human owner for each integration, and a security review. **Never put passwords or one-time codes into these documents or prompts.**

---

## 3. Verified facts versus working assumptions

The following public information is **unverified third-party context**, not a substitute for CPREC's official records:

- A public Facebook listing identifies the organization as **Center for Policy Research and Consultancy (CPReC), Kathmandu**, and says it is registered under a District Administration Office [1](https://www.facebook.com/www.cprecnepal.org/).
- A third-party NGO directory places **CPREC Nepal** in Kathmandu and lists community development and education/literacy among its work areas [4](https://ngobase.org/ciswa/NP.BA.KA/DEV.CD/community-development-kathmandu).
- The same directory describes a mission involving education, health, equity, rural Nepal, students, gender equality, and youth [4](https://ngobase.org/ciswa/NP.BA.KA/DEV.CD/community-development-kathmandu).

### Replace these assumptions before any public use

The designated human owner must confirm and add to `07_ORGANIZATION_FACTS.md`:

- Legal name, acronym styling, registration number, PAN, and Social Welfare Council affiliation, if applicable.
- Official mission, vision, theory of change, and current strategic plan.
- Current programs, districts, target groups, safeguarding policy, and consent practices.
- Official website, email addresses, phone numbers, postal address, and social handles.
- Board/executive approvers, finance authority limits, and donor signatories.
- Official logo, colours, fonts, photography rules, and language/accessibility standards.
- Approved organizational facts and current statistics with source dates.

No agent may invent any of these details.

---

## 4. The 10-agent team at a glance

| ID | Agent | Main output | Autonomy |
|---|---|---|---|
| A1 | Chief of Staff / Orchestrator | Daily brief, task routing, decision list | Internal drafts only |
| A2 | Field Liaison | Structured field reports and follow-up questions | Internal drafts only |
| A3 | Program & Project Manager | Project plans, milestone/risk updates | Internal drafts only |
| A4 | MEL & Data Quality | Indicator definitions, data-quality checks, learning notes | Internal drafts only |
| A5 | Research & Policy | Source register, evidence notes, policy briefs | Internal drafts only |
| A6 | Communications & Community | Content, inbox replies, community-facing drafts | Draft only; human approval before release |
| A7 | Partnerships, Grants & Donors | Opportunity screen, proposal outline, donor brief | Draft only; authorized sign-off required |
| A8 | Finance & Administration | Budget drafts, expense checks, admin packets | Draft only; no payment or approval |
| A9 | Safeguarding, Risk & Compliance | Escalation packet, privacy/consent review | Structure only; immediate human control |
| A10 | Knowledge Manager & Quality Gate | Evidence check, publication pack, archive record | Recommends; never replaces human approval |

---

## 5. The one rule that prevents most failures

Every external-facing output must carry five things:

1. **Source** — where each factual claim came from.
2. **Consent** — whether identifiable people, images, quotes, or stories may be used.
3. **Verification** — who checked the facts and when.
4. **Approval** — the named human who authorized release.
5. **Record** — where the final version and evidence are archived.

If any one is missing, the status remains **Blocked** or **Needs Review**.

---

## 6. How to start tomorrow

1. Confirm the organization facts and name the human role holders in `07_ORGANIZATION_FACTS.md`.
2. Choose one online coordinator and one field reporting channel.
3. Create one AI agent for A1 and one for A2 using the files in `agents/`.
4. Run the **Daily Field-to-Online Loop** for five working days.
5. Hold a 20-minute Monday review using the weekly report template.
6. Add A10 as the quality gate before any public content.
7. Add other agents only when the first loop is reliable.

Do **not** connect social media, email, or payment systems during the pilot.

---

## 7. Status vocabulary

`Intake → Draft → Evidence Check → Human Review → Approved → Published/Sent → Archived`

Other allowed states: `Blocked`, `Needs Field Confirmation`, `Escalated`, `Rejected`.

Priority:

- **P0:** Immediate safety, safeguarding, legal, or reputational emergency; wake/call the named human authority.
- **P1:** Deadline or field-critical within 24 hours.
- **P2:** Normal weekly work.
- **P3:** Useful backlog.

---

## 8. Where things live

### Local workspace

- `01_MASTER_BLUEPRINT.md` — the complete operating model.
- `02_AGENT_CHARTERS_AND_PROMPTS.md` — role charters and copy-paste prompts.
- `03_SOPS_AND_WORKFLOWS.md` — repeatable procedures.
- `04_AI_GOVERNANCE_AND_RISK.md` — policy and approval matrix.
- `05_IMPLEMENTATION_PLAN.md` — 30-day rollout.
- `06_EXTERNAL_CONTEXT.md` — public-source notes and verification checklist.
- `07_ORGANIZATION_FACTS.md` — source-of-truth facts to complete.
- `templates/` — document and spreadsheet templates.
- `agents/` — one prompt file per agent.
- `agent_prompts.json` — machine-readable prompt set.
- `index.html` — interactive dashboard.
- `GOOGLE_DRIVE_INDEX.md` — links to the Google Drive copies, once created.

### Google Drive

The numbered folders mirror the sections above. The Drive copies are private to the connected account unless you explicitly share them. No files were made public and no sharing invitations were sent.

---

## 9. Recommended first decision

Keep the human approval role separate from the person who drafts or requests the work. In a very small team, one person may hold several operational roles, but **Red and Amber outputs require a second named reviewer** whenever possible.

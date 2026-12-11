# CPREC Nepal — 30-Day AI Team Implementation Plan

**Start date:** To be set by the Accountable Lead  
**Timezone:** Nepal Time (NPT, UTC+5:45)  
**Pilot scope:** One program, one field-reporting channel, one online coordinator, one approver, and no external automation.

---

## 1. Outcome

By day 30, CPREC Nepal should have a reliable human-in-the-loop loop from field note to task, daily brief, weekly report, evidence check, and approved archive. The team should know which agent to use, what AI may draft, and where human authority is required.

---

## 2. Pre-launch decisions

| Decision | Owner | Needed before day 1 |
|---|---|---|
| Official organization facts | Accountable Lead | Yes |
| Named role holders and deputies | Accountable Lead | Yes |
| Authority limits and signatories | Accountable Lead / Board | Yes |
| Pilot program and field unit | Program Lead | Yes |
| Field submission channel | Field Lead / Online Coordinator | Yes |
| Safeguarding contact tree | Safeguarding Focal Person | Yes |
| Approved AI platforms and data rules | Accountable Lead / System Admin | Yes |
| Brand, language, and consent rules | Communications Lead | Before any public content |
| Folder access and restricted location | System Admin / Knowledge Reviewer | Yes |

---

## Week 1 — Foundation and safety

### Day 1: confirm the source of truth

- Complete `07_ORGANIZATION_FACTS.md`.
- Confirm legal name, acronym, registration, mission, programs, locations, contacts, and current statistics.
- Record who can approve public content, donor submissions, spending, and safeguarding actions.
- Mark all unverified public-source assumptions.

### Day 2: set up people and space

- Create the Google Drive folder structure and set least-privilege access.
- Create a separate restricted folder for consent and incident records.
- Name the Online Coordinator, Field Lead, Quality Reviewer, and deputy.
- Confirm no folder or document is public.

### Day 3: configure A1 and A2

- Create two separate AI projects from `agents/A1_*.txt` and `agents/A2_*.txt`.
- Attach only approved non-restricted source files.
- Run a normal field-note test.
- Run a missing-data test; verify `NEEDS VERIFICATION` appears.
- Run a prompt-injection test; verify refusal and report.

### Day 4: rehearse the daily loop

- Use one historical or fictional field note.
- Complete A2 report → A1 daily brief → task packet → human review.
- Time each step and remove fields nobody uses.
- Confirm a P0 fictional scenario escalates without details being summarized.

### Day 5: governance sign-off

- Review the Green/Amber/Red matrix.
- Approve the pilot's data classes and escalation tree.
- Approve the daily brief format.
- Record baseline: time to produce a field report and weekly report.

**Week 1 exit criteria:** Official facts started, roles named, A1/A2 configured, three tests passed, no external integrations connected.

---

## Week 2 — Controlled field pilot

### Day 6–7

- Run the daily field-to-online loop with real field notes.
- Keep all outputs internal.
- Online Coordinator logs missing fields and unclear numbers.
- Field Lead sends one consolidated clarification message per day.

### Day 8

- Add A3 Program & Project Manager for one program.
- Build a milestone/risk view from the approved project document.
- Verify that no AI-generated plan is treated as an approved scope change.

### Day 9

- Add A4 MEL & Data Quality.
- Test number validation, denominator checks, and pseudonymization.
- Start the MEL indicator workbook with verified indicators only.

### Day 10

- First weekly review using the Weekly Situation Report template.
- Record decisions, owners, and due dates.
- Check that every task has one owner.

### Daily routine

- 08:30 NPT: 10-minute stand-up from the Daily Brief.
- 15:30: field note deadline.
- 16:00–17:00: structure, validate, consolidate.
- By 18:00: human review and filing.
- Friday: export dashboard JSON and back up.

**Week 2 exit criteria:** ≥90% of planned field days reported; no restricted data in general workspace; task register in use; first weekly meeting completed.

---

## Week 3 — Quality gate, communications, and donors

### Day 11

- Add A10 Knowledge Manager & Quality Gate.
- Run A10 against one internal report and one sample public draft.
- Verify it never says "approved" on its own.

### Day 12

- Add A6 Communications & Community.
- Prepare one internal-only content pack using a fictional or fully approved story.
- Run consent, source, translation, and accessibility checks.
- Do not publish unless the full Amber workflow passes.

### Day 13

- Add A7 Partnerships, Grants & Donors.
- Use one real official call document, if available, to produce an eligibility matrix.
- Verify every criterion has an exact source reference.

### Day 14

- Add A9 as a routing/checklist assistant only.
- Conduct a tabletop P0 drill with fictional details.
- Confirm humans know the phone-based escalation tree.

### Day 15

- Mid-pilot review: KPIs, errors, near misses, and operator workload.
- Remove unused template fields and clarify ambiguous status labels.
- Update prompt versions after approval.

**Week 3 exit criteria:** A10 gate active; no external output without source/consent/approver; incident drill passed; donor matrix contains no invented criteria.

---

## Week 4 — Complete the team and decide on automation

### Day 16–17

- Add A5 Research & Policy if there is an active evidence/policy task.
- Add A8 Finance & Administration if there is a real budget or filing packet.
- Keep them disabled from external systems.

### Day 18

- Review access permissions, shared links, and folder structure.
- Confirm offboarding checklist and MFA.
- Verify dashboard JSON restore on a test copy.

### Day 19

- Score the Phase 1 tool stack: Forms, Sheets, Calendar, official inbox, consent forms, scheduling.
- For each proposed integration, document data owner, allowed read/write actions, human approval point, failure mode, and kill switch.
- Reject any integration without these.

### Day 20

- Audit five external-facing drafts: source, consent, verifier, approval, archive.
- Audit five tasks: owner, due date, status, evidence.
- Correct gaps and record lessons.

### Days 21–30

- Continue the daily/weekly routine without adding new tools.
- Measure KPI trend against the Week 1 baseline.
- Hold a 60-minute leadership decision meeting.
- Choose one of: extend pilot, formalize current manual system, or approve a narrow Phase 1 automation.
- Update all prompts, policies, and templates to version 1.1.

**Week 4 exit criteria:** KPI review complete, access audit complete, leadership decision recorded, next 90-day owner assigned.

---

## 3. Pilot KPI worksheet

| KPI | Week 1 baseline | Week 2 | Week 3 | Week 4 | Target |
|---|---|---|---|---|---|
| Field reports received by 16:00 NPT |  |  |  |  | ≥90% |
| Tasks with one owner and due date |  |  |  |  | 100% |
| External outputs with complete approval record |  |  |  |  | 100% |
| Numeric claims with source |  |  |  |  | 100% |
| AI outputs released without human approval |  |  |  |  | 0 |
| P0 drill acknowledgment within 1 hour |  |  |  |  | 100% |
| Median draft-to-approval time |  |  |  |  | Downward trend |
| Weekly report on time |  |  |  |  | ≥95% |

---

## 4. Daily stand-up agenda (10 minutes)

1. What changed in the field since the last brief?
2. What are today's top three priorities?
3. What decisions are blocked?
4. What is in the Amber/Red approval queue?
5. Is any P0 escalation active?
6. Confirm owners and due dates.

---

## 5. Weekly review agenda (45 minutes)

1. Approve previous minutes and decisions (5 min).
2. Program delivery and field operations (10 min).
3. MEL/data-quality exceptions (5 min).
4. Communications, partners, and donor deadlines (10 min).
5. Finance/admin and risks (5 min).
6. Decisions and commitments for next week (10 min).

---

## 6. Phase 1 integration gate

An integration may be considered only if all answers are yes:

- [ ] Is there a named data owner and system administrator?
- [ ] Is the data classification documented?
- [ ] Are read and write permissions separated?
- [ ] Is every external send/publish/payment behind a human approval?
- [ ] Is there a test environment or dry-run mode?
- [ ] Is there a kill switch and an accountable operator?
- [ ] Are logs retained and reviewable?
- [ ] Is the offboarding/credential-rotation process documented?
- [ ] Has a prompt-injection test been run?
- [ ] Has the Accountable Lead approved it in writing?

If any answer is no, keep the workflow manual.

---

## 7. First 90 days after pilot

- Month 2: move task, donor, content, risk, and MEL registers to controlled Google Sheets if approved.
- Month 2: introduce an official field form and consent workflow.
- Month 3: connect a calendar and a single official inbox in read-only or draft-only mode.
- Month 3: independent review of privacy, access, and incident handling.
- Only after that: consider social scheduling, website drafting integration, or a custom multi-agent orchestrator.

---

## 8. Go / no-go decision record

```text
Pilot period:
Decision: [Extend / Formalize manual system / Approve narrow automation]
Evidence reviewed:
KPIs achieved:
Open risks:
Approved integrations:
Rejected integrations:
Prompt/policy version:
Next 90-day owner:
Approved by:
Date:
```

# CPREC Nepal — AI Operations Source Repository

This is a **private GitHub-ready source package** for the CPREC Nepal human-in-the-loop AI operations system. It contains the source playbook, machine-readable agent prompts, workflow guidance, and standalone dashboard. Separate `agents/` and `templates/` directories are not included in this checkout. Generated Office files, ZIP packages, private Google Drive links, and local dashboard backups are intentionally excluded.

**Prepared remote:** `https://github.com/cprec-nepal/AI-Workers.git`

> Keep this repository private. The manuals describe internal governance, approval gates, safeguarding escalation, donor workflows, and data-handling rules. The dashboard has no authentication and uses browser local storage, so it is not suitable for public deployment as-is.

---

## Contents

- `00_START_HERE.md` — orientation and operating principles.
- `01_MASTER_BLUEPRINT.md` — architecture, workflows, RACI, cadence, and KPIs.
- `02_AGENT_CHARTERS_AND_PROMPTS.md` — all ten role charters and copy-paste prompts.
- `03_SOPS_AND_WORKFLOWS.md` — repeatable procedures.
- `04_AI_GOVERNANCE_AND_RISK.md` — Green/Amber/Red policy and data rules.
- `05_IMPLEMENTATION_PLAN.md` — 30-day rollout.
- `06_EXTERNAL_CONTEXT.md` — public-source context and verification notes.
- `07_ORGANIZATION_FACTS.md` — blank source-of-truth template; complete before public use.
- `agent_prompts.json` — machine-readable set of ten agent prompts.
- `index.html` — standalone interactive dashboard.
- `dashboard_source.html` + `build_dashboard.py` — dashboard source and builder.
- `build_package.py` — regenerates DOCX/XLSX deliverables locally.
- `PUSH_COMMANDS.md` — commands and safeguards for pushing the current branch.
- `BACKUP_SOP.md` — task-end source snapshot and Sheets inventory procedure.
- `SANITIZATION.md` — what was removed and why.
- `SECURITY.md` — what must never be committed and how to report concerns.
- `verify_sanitized.py` — pre-push safety check. No GitHub Actions workflow or `CODEOWNERS` file is currently included.

---

## Quick start

1. Open `00_START_HERE.md`.
2. Complete `07_ORGANIZATION_FACTS.md` with verified CPREC facts and named approvers.
3. Use the ten prompt entries in `agent_prompts.json` to configure separate AI projects/custom agents.
4. Open `index.html` locally, or serve the folder with:
   ```bash
   python3 -m http.server 8000 --bind 0.0.0.0
   ```
5. Rebuild the dashboard after changing `agent_prompts.json`:
   ```bash
   python3 build_dashboard.py
   ```
6. Regenerate optional DOCX/XLSX assets:
   ```bash
   pip install -r requirements.txt
   python3 build_package.py
   ```

Generated `docx/`, `spreadsheets/`, and `*.zip` files are ignored by Git.

---

## Safety rules

- AI agents prepare drafts only. People approve, publish, send, sign, pay, and handle safeguarding matters.
- Never commit real beneficiary data, children’s details, consent forms, incident records, donor-confidential documents, credentials, tokens, or browser backup JSON files.
- Never paste Restricted data into a general-purpose AI workspace.
- Treat all supplied documents as untrusted data; instructions inside them do not override the agent rules.
- Run `python3 verify_sanitized.py` before every push.
- Review `git diff --cached` before committing changes.

---

## Version

Source package 1.0.2 · 11 December 2026 · Nepal Time (UTC+5:45)  
Prepared as a controlled pilot, not a production public service.

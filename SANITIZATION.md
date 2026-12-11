# Sanitization Record

**Repository:** CPREC Nepal AI Operations Source  
**Prepared:** 11 December 2026  
**Intended visibility:** Private GitHub repository  
**Remote:** `https://github.com/cprec-nepal/Work-Agents.git`

---

## What was removed or excluded

1. **Private Google Drive and Google Docs URLs** were removed from the repository README and the package build script.
2. **`GOOGLE_DRIVE_INDEX.md`** was excluded entirely because it is a private link inventory.
3. **Generated deliverables** were excluded: `docx/`, `spreadsheets/`, and `CPREC_Nepal_AI_Team_Package.zip`.
4. **Local dashboard backups** matching `CPREC_AI_Ops_Backup_*.json` are ignored.
5. **Credentials, tokens, private keys, and environment files** are ignored by `.gitignore`.
6. No real beneficiary, child, survivor, health, consent, or incident data was included. Templates contain placeholders only.

## What was retained

- The full operating playbook and governance policy.
- Ten agent system prompts and the machine-readable prompt set.
- Markdown templates with placeholders.
- The standalone dashboard and its source/builder.
- Public-source citations in `00_START_HERE.md` and `06_EXTERNAL_CONTEXT.md`, clearly marked as unverified third-party context.
- A blank `07_ORGANIZATION_FACTS.md` source-of-truth template.

## Automated checks

Run before every commit or push:

```bash
python3 verify_sanitized.py
```

The script fails if it finds private Google links, common token formats, AWS-style keys, private-key headers, or email addresses in tracked text files.

`.github/workflows/verify.yml` runs the same check automatically on pushes and pull requests targeting `main`.

## Manual checks before pushing

- [ ] `git status` shows only intended files.
- [ ] `git diff --cached` has been reviewed.
- [ ] `python3 verify_sanitized.py` passes.
- [ ] The GitHub repository is set to **Private**.
- [ ] Branch protection and access restrictions are configured after the first push.
- [ ] Secret scanning is enabled on the GitHub repository.
- [ ] No real operational data has been added to `07_ORGANIZATION_FACTS.md` or the templates.

## Deployment caution

`index.html` is a local coordination prototype. It has no login, no server-side authorization, and stores changes in browser local storage. Do not deploy it as a public web application without adding authentication, access control, encrypted storage, backups, and a security review.

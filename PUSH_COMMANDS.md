# GitHub Push Commands

**Repository:** `https://github.com/cprec-nepal/Work-Agents.git`  
**Current local branch:** `arena/c55a4876-ai-workers`
**Workspace:** `/home/user/AI-Workers`

This checkout's `origin` remote should point to the repository above. The session branch name is fixed; push this branch rather than `main`:

```bash
cd /home/user/AI-Workers
python3 verify_sanitized.py
git status
git remote -v
git push -u origin arena/c55a4876-ai-workers
```

If `origin` needs to be set or corrected:

```bash
git remote set-url origin https://github.com/cprec-nepal/Work-Agents.git
```

Do not force-push. If the remote branch already exists with unrelated commits, inspect and reconcile before pushing.

## Before pushing

- Confirm the GitHub repository is **Private** and access is restricted to maintainers.
- Run `python3 verify_sanitized.py` and review `git diff`.
- Never add real beneficiary, consent, incident, donor-confidential, or credential files.
- Do not put credentials in the remote URL or repository files. Authenticate through an approved Git credential helper, GitHub CLI login, or SSH setup; never share passwords, tokens, or one-time codes in chat.

## After the push

Configure repository protections in GitHub, including branch protection and available secret scanning. No GitHub Actions workflow or `CODEOWNERS` file is currently included in this checkout.

# GitHub Push Commands

**Repository:** `https://github.com/cprec-nepal/Work-Agents.git`  
**Local branch:** `main`  
**Workspace copy:** `/home/user/cprec-ai-team-github`

The `origin` remote is already configured in the workspace copy and in the portable ZIP. GitHub is **not** available as an Arena connector, and this workspace has no credential helper, GitHub CLI login, or SSH key. Non-interactive push attempts from this workspace stop at authentication; run the final push from an authenticated terminal.

> Use a **private** repository. The repository was anonymously readable from this workspace during setup, so confirm its visibility in GitHub settings.

---

## Included automation

The repository now contains:

- `.github/workflows/verify.yml` — runs `verify_sanitized.py` on pushes and pull requests to `main`.
- `.github/CODEOWNERS` — default ownership template; replace `@cprec-nepal` with a real user or team if needed.
- `SECURITY.md` — reporting and data-handling rules.
- `SANITIZATION.md` — record of removed private links and generated artifacts.

These files are included in the commits and in `cprec-ai-team-github-repo.zip`.

---

## Option A — Push from an authenticated terminal with access to this workspace

```bash
cd /home/user/cprec-ai-team-github
python3 verify_sanitized.py
git status
git remote -v
git log --oneline -4

git push -u origin main
```

If `origin` is missing in another copy of the repo:

```bash
git remote add origin https://github.com/cprec-nepal/Work-Agents.git
git push -u origin main
```

If `origin` points somewhere else:

```bash
git remote set-url origin https://github.com/cprec-nepal/Work-Agents.git
git push -u origin main
```

If the remote already contains a `main` branch with unrelated commits, do **not** force-push. Reconcile first:

```bash
git pull --rebase origin main
git push -u origin main
```

---

## Option B — Push from your own computer

1. Download `cprec-ai-team-github-repo.zip` from the workspace.
2. Unzip it.
3. Run:

```bash
cd cprec-ai-team-github
python3 verify_sanitized.py
git remote -v
git push -u origin main
```

The ZIP includes the `.git` directory, so all commits and the `main` branch are preserved.

---

## Option C — GitHub CLI

The repository already exists, so use `git push`, not `gh repo create`:

```bash
cd /home/user/cprec-ai-team-github
gh auth login
gh repo set-default cprec-nepal/Work-Agents
git push -u origin main
```

---

## After the push — GitHub UI steps

These cannot be changed from this workspace without authenticated GitHub access:

- Set repository visibility to **Private**.
- Enable secret scanning and any available dependency/CodeQL alerts.
- Protect the `main` branch.
- Require the `Verify sanitized source` workflow to pass before merges.
- Restrict access to the maintainers.
- Review `.github/CODEOWNERS` and replace `@cprec-nepal` with a valid user or team if necessary.

---

## Authentication options

- Use a Git credential helper or GitHub CLI login on your own machine.
- Or configure a deploy key / SSH remote and change `origin` to the SSH URL.
- Or use your organization's approved authentication method.
- Do **not** paste personal access tokens, passwords, or one-time codes into chat, prompts, or repository files.
- Do **not** put credentials inside the remote URL.

---

## Do not

- Do not use `--force` for the initial push.
- Do not add real beneficiary, consent, incident, donor-confidential, or credential files.
- Do not make the repository public without a separate sanitization and security review.

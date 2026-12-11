# Security Policy

## Purpose

This repository contains the source files for CPREC Nepal's human-in-the-loop AI operations system. It must not become a storage location for operational personal data or credentials.

## Never commit

- Beneficiary, child, survivor, health, consent, or incident records.
- Donor-confidential documents, contracts, budgets with real figures, or private partner information.
- Passwords, personal access tokens, API keys, recovery codes, or private keys.
- Browser backups exported from the dashboard.
- Private Google Drive indexes or access-controlled links.
- Real filled-in versions of `07_ORGANIZATION_FACTS.md` if they contain sensitive internal information.

## Reporting a concern

Use GitHub's **private security advisory** feature or contact the repository maintainers directly. Do not open a public issue containing sensitive details, credentials, or personal data.

If a secret is accidentally committed:

1. Revoke or rotate the secret immediately.
2. Remove it from the current branch.
3. Contact GitHub Support if history rewriting is required.
4. Review access logs and repository permissions.
5. Record the incident and corrective action under the organization's risk process.

## Automated checks

`.github/workflows/verify.yml` runs `verify_sanitized.py` on pushes and pull requests targeting `main`. Run it locally before committing:

```bash
python3 verify_sanitized.py
```

## Deployment caution

`index.html` is a local prototype with no authentication and browser-local storage. Do not deploy it as a public web application without adding authentication, access control, encrypted storage, backups, and a security review.

# SOP: Repository Backup to Google Drive and Sheets

## 1. Purpose

Create a dated, auditable snapshot of the AI-Workers source files in the CPREC Nepal — AI Operations Hub Drive folder, plus a Google Sheets inventory that identifies each file and verifies its contents by SHA-256 checksum.

This is a **manual, task-end procedure**. It does not run automatically or continuously.

## 2. Scope and limits

- The ZIP is a source snapshot of repository files, including current edits and non-ignored new files present at backup time.
- The ZIP does **not** contain `.git`, commit history, credentials, ignored files, generated build artifacts, or local environment data.
- The Sheet is an inventory and integrity index, not a second copy of each source file.
- This procedure does not replace Git remote hosting or a full Git-history backup.
- Never include beneficiary, child, survivor, health, consent, incident, donor-confidential, credential, token, or private-key data.

## 3. Responsibilities

The person preparing the backup must:

1. Confirm the intended repository and current branch.
2. Review the working-tree changes and run the sanitization check.
3. Create a ZIP and matching inventory from the same set of files.
4. Upload both to the approved Drive folder without changing sharing settings.
5. Verify both uploaded items and record their links in the task completion note.

## 4. Cadence

Run after a substantive repository task when a Drive/Sheets backup is requested or has been agreed for that task. A backup created for one task does not update when later files change. Do not claim automatic synchronization.

## 5. Procedure

### A. Pre-backup checks

1. From the repository root, identify the current branch and inspect `git status --short --branch` and `git diff`.
2. Confirm the backup scope includes intended tracked edits and any relevant non-ignored new files. Resolve accidental files before continuing.
3. Run:

   ```bash
   python3 verify_sanitized.py
   ```

4. Stop if the check fails or if any sensitive operational data is present. Do not upload the material to Drive or Sheets until it has been removed and reviewed.
5. Record the current `HEAD` commit. If there are uncommitted changes, state that the archive contains the working-tree versions and that the commit ID alone does not represent those edits.

### B. Create the source ZIP

Create a dated ZIP using the working-tree contents of tracked files plus relevant, non-ignored new files. Exclude `.git`, ignored files, local credentials, and the backup outputs themselves. Use a descriptive name such as:

```text
AI-Workers-source-backup-YYYY-MM-DD.zip
```

The ZIP should preserve repository-relative paths. Do not use a command that archives only `HEAD` if the backup is intended to include uncommitted edits.

### C. Create the Sheets inventory

For exactly the files included in the ZIP, create a CSV with these columns:

- `File path`
- `Size (bytes)`
- `SHA-256`
- `Working tree status`
- `HEAD commit`

Use the same date in the CSV filename. Compute SHA-256 from the exact bytes placed in the ZIP. Convert/upload the CSV as a native Google Sheet named, for example, `AI-Workers backup index YYYY-MM-DD`.

### D. Upload to Drive

1. Upload the ZIP and Google Sheet to the approved **CPREC Nepal — AI Operations Hub** folder.
2. Keep the items restricted to the folder's existing access. Do not enable “anyone with the link” sharing or send invitations unless separately authorized.
3. Use descriptive dated filenames. Keep earlier snapshots unless an approved retention policy directs otherwise.

### E. Verify and report

1. Confirm Drive reports a successful upload for both the ZIP and the Google Sheet.
2. Confirm both items appear in the intended folder and their names match the date/commit being backed up.
3. If practical, download the ZIP and compare its file list and checksums to the Sheet. At minimum, confirm the file count matches the inventory row count.
4. Report the Drive links, date, file count, recorded commit, whether the working tree was dirty, and the fact that `.git` history is not included.
5. Do not report success if either upload or verification fails.

## 6. Restore guidance

To restore the source snapshot, download and extract the ZIP into a new directory, then verify selected files against the SHA-256 values in the matching Sheet. The result is a source tree, not a Git clone. To recover Git history, use the approved Git remote or create a separate Git bundle from a complete, non-shallow repository and store it under an approved backup procedure.

## 7. Security and retention

- Treat the ZIP and Sheet as internal operational materials; keep them in the approved restricted Drive folder.
- Do not paste private Drive links, credentials, or confidential operational data into repository files or chat.
- Follow CPREC's applicable retention and access-control requirements; this SOP does not set a retention period.
- If a backup contains data outside the approved scope, restrict access and escalate according to the organization's incident process rather than redistributing it.

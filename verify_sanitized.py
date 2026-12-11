#!/usr/bin/env python3
"""Fail if private links, credentials, or contact details appear in source files."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv"}
SKIP_FILES = {"verify_sanitized.py"}
TEXT_EXTENSIONS = {".md", ".txt", ".json", ".html", ".py", ".yml", ".yaml", ".sh", ".gitattributes"}

PATTERNS = [
    ("private Google link", re.compile(r"https?://(?:drive|docs)\." + r"google\.com", re.I)),
    ("GitHub token", re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}")),
    ("AWS access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("private key header", re.compile(r"-----BEGIN (?:RSA|OPENSSH|EC|PRIVATE) PRIVATE KEY-----")),
    ("email address", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
]


def main() -> int:
    findings: list[tuple[str, int, str, str]] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name in SKIP_FILES:
            continue
        if path.suffix not in TEXT_EXTENSIONS and path.name != ".gitignore":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pattern in PATTERNS:
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                findings.append((str(path.relative_to(ROOT)), line, label, match.group(0)[:100]))

    if findings:
        print("Sanitization check FAILED:")
        for file_name, line, label, value in findings:
            print(f"  {file_name}:{line} — {label}: {value}")
        print("\nRemove or redact the finding before committing or pushing.")
        return 1

    print("Sanitization check passed: no private Google links, tokens, keys, or email addresses found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

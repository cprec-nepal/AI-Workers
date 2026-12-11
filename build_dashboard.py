#!/usr/bin/env python3
"""Inject the generated agent prompts into the standalone dashboard."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
source = (ROOT / "dashboard_source.html").read_text(encoding="utf-8")
data = json.loads((ROOT / "agent_prompts.json").read_text(encoding="utf-8"))
# Keep the standalone HTML safe inside a script element.
payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
html = source.replace("__AGENT_DATA__", payload)
if "__AGENT_DATA__" in html:
    raise RuntimeError("Agent data placeholder was not replaced")
(ROOT / "index.html").write_text(html, encoding="utf-8")
print(f"Built index.html ({len(html):,} characters) with {len(data['agents'])} agent prompts")

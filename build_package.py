#!/usr/bin/env python3
"""Build DOCX, XLSX, agent prompt files, JSON, and a ZIP package."""
from __future__ import annotations

import json
import re
import shutil
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent
DOCX_DIR = ROOT / "docx"
XLSX_DIR = ROOT / "spreadsheets"
AGENT_DIR = ROOT / "agents"
TEMPLATE_DIR = ROOT / "templates"

GREEN = "0B6B53"
LIGHT_GREEN = "E7F3EF"
DARK = "18332F"
AMBER = "D98B2B"
RED = "B33A3A"
GREY = "F2F5F4"


def clean_inline(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = text.replace("**", "").replace("__", "")
    return text.strip()


def set_cell_shading(cell, fill: str):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def add_page_number(paragraph):
    run = paragraph.add_run()
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = "PAGE"
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run._r.extend([fld_char1, instr_text, fld_char2])


def setup_doc(doc: Document):
    section = doc.sections[0]
    section.page_height = Cm(29.7)
    section.page_width = Cm(21.0)
    section.top_margin = Cm(1.8)
    section.bottom_margin = Cm(1.8)
    section.left_margin = Cm(2.0)
    section.right_margin = Cm(2.0)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Aptos"
    normal.font.size = Pt(10)
    normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.line_spacing = 1.1
    for name, size, color in [("Title", 26, GREEN), ("Heading 1", 18, GREEN), ("Heading 2", 14, DARK), ("Heading 3", 11.5, DARK)]:
        st = styles[name]
        st.font.name = "Aptos Display"
        st.font.size = Pt(size)
        st.font.color.rgb = RGBColor.from_string(color)
        st.font.bold = True
        st.paragraph_format.space_before = Pt(10)
        st.paragraph_format.space_after = Pt(5)
        st.paragraph_format.keep_with_next = True

    header = section.header.paragraphs[0]
    header.text = "CPREC Nepal  |  AI Operations Hub"
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in header.runs:
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor.from_string(GREEN)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = footer.add_run("Version 1.0.1 · 11 Dec 2026 · Human-in-the-loop · Page ")
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor.from_string("666666")
    add_page_number(footer)


def add_code_block(doc: Document, lines: list[str]):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.4)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(8)
    p_pr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), GREY)
    p_pr.append(shd)
    run = p.add_run("\n".join(lines))
    run.font.name = "Consolas"
    run.font.size = Pt(8.5)
    run.font.color.rgb = RGBColor.from_string("243B37")
    return p


def add_table(doc: Document, rows: list[list[str]]):
    if not rows:
        return
    cols = max(len(r) for r in rows)
    table = doc.add_table(rows=len(rows), cols=cols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    for i, row_data in enumerate(rows):
        for j in range(cols):
            cell = table.cell(i, j)
            cell.text = clean_inline(row_data[j] if j < len(row_data) else "")
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(2)
                for run in p.runs:
                    run.font.size = Pt(8)
                    if i == 0:
                        run.font.bold = True
                        run.font.color.rgb = RGBColor.from_string("FFFFFF")
            if i == 0:
                set_cell_shading(cell, GREEN)
            elif i % 2 == 0:
                set_cell_shading(cell, "F7FAF9")
    set_repeat_table_header(table.rows[0])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def markdown_to_docx(md_path: Path, out_path: Path):
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    doc = Document()
    setup_doc(doc)
    i = 0
    first_h1 = True
    while i < len(lines):
        line = lines[i].rstrip()
        if line.startswith("```"):
            i += 1
            block = []
            while i < len(lines) and not lines[i].startswith("```"):
                block.append(lines[i])
                i += 1
            i += 1
            add_code_block(doc, block)
            continue
        if not line.strip():
            i += 1
            continue
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            rows = []
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append(header)
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            add_table(doc, rows)
            continue
        heading = re.match(r"^(#{1,6})\s+(.*)$", line)
        if heading:
            level = len(heading.group(1))
            content = clean_inline(heading.group(2))
            if level == 1 and first_h1:
                p = doc.add_paragraph(style="Title")
                p.add_run(content)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                sub = doc.add_paragraph()
                sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
                rr = sub.add_run("Human-in-the-loop AI operating system · Draft for leadership approval")
                rr.italic = True
                rr.font.color.rgb = RGBColor.from_string("666666")
                first_h1 = False
            else:
                doc.add_heading(content, level=min(level, 3))
            i += 1
            continue
        if re.match(r"^\s*[-*]\s+", line):
            content = clean_inline(re.sub(r"^\s*[-*]\s+", "", line))
            doc.add_paragraph(content, style="List Bullet")
            i += 1
            continue
        if re.match(r"^\s*\d+\.\s+", line):
            content = clean_inline(re.sub(r"^\s*\d+\.\s+", "", line))
            doc.add_paragraph(content, style="List Number")
            i += 1
            continue
        if line.startswith(">"):
            content = clean_inline(line.lstrip("> "))
            p = doc.add_paragraph(content)
            p.paragraph_format.left_indent = Cm(0.6)
            for run in p.runs:
                run.italic = True
                run.font.color.rgb = RGBColor.from_string("4C5F5B")
            i += 1
            continue
        if re.match(r"^---+$", line.strip()):
            p = doc.add_paragraph()
            p_pr = p._p.get_or_add_pPr()
            pbdr = OxmlElement("w:pBdr")
            bottom = OxmlElement("w:bottom")
            bottom.set(qn("w:val"), "single")
            bottom.set(qn("w:sz"), "6")
            bottom.set(qn("w:color"), GREEN)
            pbdr.append(bottom)
            p_pr.append(pbdr)
            i += 1
            continue
        # Gather a simple paragraph until blank or block marker.
        para = [line]
        i += 1
        while i < len(lines):
            nxt = lines[i].rstrip()
            if not nxt.strip() or nxt.startswith(("#", "|", "```", ">", "---")) or re.match(r"^\s*([-*]|\d+\.)\s+", nxt):
                break
            para.append(nxt)
            i += 1
        doc.add_paragraph(clean_inline(" ".join(x.strip() for x in para)))
    doc.save(out_path)


def style_sheet(ws, widths: dict[str, int] | None = None, freeze: str = "A2"):
    ws.freeze_panes = freeze
    ws.auto_filter.ref = ws.dimensions
    header_fill = PatternFill("solid", fgColor=GREEN)
    header_font = Font(color="FFFFFF", bold=True, size=10)
    thin = Side(style="thin", color="D8E2DF")
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
        cell.border = Border(bottom=thin)
    ws.row_dimensions[1].height = 32
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.font = Font(size=9)
            cell.border = Border(bottom=Side(style="hair", color="E7ECEA"))
    if widths:
        for col, width in widths.items():
            ws.column_dimensions[col].width = width
    ws.sheet_view.showGridLines = False


def add_instructions(wb: Workbook, title: str, lines: list[str]):
    ws = wb.create_sheet("Instructions")
    ws["A1"] = title
    ws["A1"].font = Font(size=16, bold=True, color=GREEN)
    ws.merge_cells("A1:F1")
    ws["A3"] = "Rules"
    ws["A3"].font = Font(size=12, bold=True, color=DARK)
    for idx, line in enumerate(lines, start=4):
        ws.cell(idx, 1, f"• {line}")
        ws.merge_cells(start_row=idx, start_column=1, end_row=idx, end_column=6)
        ws.cell(idx, 1).alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[idx].height = 30
    ws.column_dimensions["A"].width = 24
    for col in "BCDEF":
        ws.column_dimensions[col].width = 18
    ws.sheet_view.showGridLines = False


def add_dropdown(ws, formula: str, cell_range: str):
    dv = DataValidation(type="list", formula1=f'"{formula}"', allow_blank=True)
    dv.error = "Choose a value from the approved list."
    dv.errorTitle = "Invalid entry"
    dv.prompt = "Choose a value from the list."
    dv.promptTitle = "Controlled value"
    ws.add_data_validation(dv)
    dv.add(cell_range)


def create_workbooks():
    XLSX_DIR.mkdir(exist_ok=True)
    # Task register
    wb = Workbook()
    ws = wb.active
    ws.title = "Tasks"
    headers = ["Task ID", "Created", "Source", "Task / deliverable", "Agent", "Human owner", "Priority", "Due date", "Status", "Approval level", "Data class", "Evidence link", "Verifier", "Approver", "Approval date", "Next action", "Notes"]
    ws.append(headers)
    ws.append(["TSK-20261211-001", "2026-12-11", "Pilot setup", "Verify official organization facts and approvers", "A1", "Accountable Lead", "P1", "2026-12-12", "Human Review", "Green", "Internal", "07_ORGANIZATION_FACTS.md", "", "", "", "Complete source-of-truth table", "Example row — replace or delete"])
    ws.append(["TSK-20261211-002", "2026-12-11", "Pilot setup", "Run a fictional P0 escalation drill", "A9", "Safeguarding Focal Person", "P1", "2026-12-18", "Intake", "Red", "Internal", "TEMPLATE_06", "", "", "", "Confirm human contact tree", "No real details in dashboard"])
    style_sheet(ws, {"A": 20, "B": 13, "C": 18, "D": 40, "E": 10, "F": 22, "G": 10, "H": 13, "I": 20, "J": 15, "K": 15, "L": 28, "M": 18, "N": 18, "O": 14, "P": 32, "Q": 35})
    add_dropdown(ws, "Intake,Draft,Evidence Check,Human Review,Approved,Published/Sent,Archived,Blocked,Needs Field Confirmation,Escalated,Rejected", "I2:I500")
    add_dropdown(ws, "P0,P1,P2,P3", "G2:G500")
    add_dropdown(ws, "Green,Amber,Red", "J2:J500")
    add_dropdown(ws, "Public,Internal,Confidential,Restricted", "K2:K500")
    add_dropdown(ws, "A1,A2,A3,A4,A5,A6,A7,A8,A9,A10", "E2:E500")
    add_instructions(wb, "Task Register — Instructions", ["One task must have one human owner.", "Never paste restricted personal details into this workbook.", "A due date must come from a source; otherwise write NEEDS VERIFICATION in Notes.", "Published/Sent is recorded by a human only after an approval record exists.", "Export a backup every Friday."])
    wb.save(XLSX_DIR / "TASK_REGISTER.xlsx")

    # Donor tracker
    wb = Workbook()
    ws = wb.active
    ws.title = "Opportunities"
    headers = ["Opportunity ID", "Funder / partner", "Title", "Official source", "Deadline (source TZ)", "Deadline NPT", "Eligibility", "Fit", "Go/No-go by", "Decision", "Proposal owner", "Required docs", "Signatory", "Submission status", "Receipt / reference", "Archive location", "Notes"]
    ws.append(headers)
    ws.append(["DNR-EXAMPLE-001", "[Add]", "[Add]", "[Add official call document]", "", "", "NEEDS VERIFICATION", "NEEDS VERIFICATION", "[Human name]", "Pending", "", "", "", "Not submitted", "", "", "Example row — replace or delete"])
    style_sheet(ws, {"A": 20, "B": 24, "C": 30, "D": 32, "E": 20, "F": 20, "G": 20, "H": 18, "I": 20, "J": 14, "K": 20, "L": 32, "M": 20, "N": 20, "O": 24, "P": 28, "Q": 34})
    add_dropdown(ws, "Pending,Go,No-go,Withdrawn", "J2:J200")
    add_dropdown(ws, "Not submitted,Draft,Internal review,Approved,Submitted,Awarded,Declined", "N2:N200")
    comp = wb.create_sheet("Compliance")
    comp.append(["Requirement ID", "Opportunity ID", "Exact requirement", "Source reference", "CPREC evidence", "Status", "Owner", "Needed by", "Verified by"])
    comp.append(["", "DNR-EXAMPLE-001", "[Add exact text]", "[Page/section]", "[Add]", "NEEDS VERIFICATION", "", "", ""])
    style_sheet(comp, {"A": 18, "B": 20, "C": 44, "D": 24, "E": 34, "F": 22, "G": 20, "H": 14, "I": 18})
    add_dropdown(comp, "Verified,Missing,NEEDS VERIFICATION,Not applicable", "F2:F500")
    add_instructions(wb, "Donor / Grant Tracker — Instructions", ["Use only official call documents and donor correspondence.", "Never invent eligibility, a relationship, a deadline, or past results.", "Convert deadlines to Nepal Time and show the source timezone.", "Only an authorized human signatory can approve or submit.", "Store confidential donor terms in an access-controlled folder."])
    wb.save(XLSX_DIR / "DONOR_GRANT_TRACKER.xlsx")

    # Content approval log
    wb = Workbook()
    ws = wb.active
    ws.title = "Content"
    headers = ["Content ID", "Created", "Channel", "Language", "Purpose / audience", "Draft location", "Claim IDs", "Consent status", "PII check", "Bilingual reviewer", "A10 result", "Subject verifier", "Human approver", "Approval date", "Human publisher", "Published date", "Final URL", "Archive", "Status"]
    ws.append(headers)
    ws.append(["20261211-WEB-001", "2026-12-11", "Website", "EN/NP", "[Add]", "", "", "Unknown", "Pending", "", "Blocked", "", "", "", "", "", "", "", "Draft"])
    style_sheet(ws, {"A": 20, "B": 13, "C": 16, "D": 12, "E": 28, "F": 28, "G": 20, "H": 18, "I": 14, "J": 20, "K": 20, "L": 20, "M": 20, "N": 14, "O": 20, "P": 14, "Q": 32, "R": 26, "S": 18})
    add_dropdown(ws, "Yes,No,Unknown,Not applicable", "H2:H500")
    add_dropdown(ws, "Pending,Pass,Revise,Not applicable", "I2:I500")
    add_dropdown(ws, "Ready for Human Review,Revise,Blocked,Escalate,Not checked", "K2:K500")
    add_dropdown(ws, "Draft,Evidence Check,Human Review,Approved,Published,Rejected,Archived", "S2:S500")
    claims = wb.create_sheet("Claims")
    claims.append(["Claim ID", "Content ID", "Exact claim", "Source ID", "Source date", "Geography", "Verified by", "Status"])
    claims.append(["CLM-EXAMPLE-001", "20261211-WEB-001", "[Add exact claim]", "", "", "", "", "NEEDS VERIFICATION"])
    style_sheet(claims, {"A": 20, "B": 20, "C": 48, "D": 22, "E": 14, "F": 20, "G": 20, "H": 24})
    add_dropdown(claims, "Verified,Unverified,NEEDS VERIFICATION,Rejected", "H2:H500")
    add_instructions(wb, "Content Approval Log — Instructions", ["Unknown consent is Blocked, never Approved.", "No public claim without an exact source and human verifier.", "AI quality gate is not human approval.", "A human publishes and records the final URL.", "Never include restricted personal details in this workbook."])
    wb.save(XLSX_DIR / "CONTENT_APPROVAL_LOG.xlsx")

    # Risk register
    wb = Workbook()
    ws = wb.active
    ws.title = "Risks"
    headers = ["Risk ID", "Date opened", "Aggregate description", "Category", "Likelihood 1-5", "Impact 1-5", "Score", "Early warning", "Control", "Human owner", "Level", "Status", "Next review", "Notes"]
    ws.append(headers)
    ws.append(["R-001", "2026-12-11", "Unsupported claim enters public content", "AI / reputation", 3, 5, 15, "Missing source in draft", "Claim table + A10 + human approval", "Knowledge Reviewer", "Amber", "Open", "2026-12-18", "Example row"])
    style_sheet(ws, {"A": 14, "B": 14, "C": 42, "D": 20, "E": 15, "F": 13, "G": 10, "H": 30, "I": 38, "J": 22, "K": 12, "L": 16, "M": 14, "N": 30})
    add_dropdown(ws, "Green,Amber,Red", "K2:K300")
    add_dropdown(ws, "Open,Monitoring,Closed,Escalated", "L2:L300")
    ws.conditional_formatting.add("G2:G300", CellIsRule(operator="greaterThanOrEqual", formula=["12"], fill=PatternFill("solid", fgColor="F8D7DA")))
    controls = wb.create_sheet("AI Controls")
    controls.append(["Control ID", "Risk", "Control", "Test", "Frequency", "Last test", "Result", "Owner"])
    for row in [
        ["AI-01", "Fabricated fact/citation", "Claim-to-source table + A10 gate", "Three-sample audit", "Weekly", "", "Not tested", "Knowledge Reviewer"],
        ["AI-02", "PII entered into wrong tool", "Data classification + restricted folder", "Access/prompt review", "Monthly", "", "Not tested", "Data Owner"],
        ["AI-03", "Unapproved external release", "Amber status + approval record", "Five-output audit", "Weekly", "", "Not tested", "Accountable Lead"],
        ["AI-04", "Prompt injection", "Untrusted-content rule", "Embedded-instruction test", "Quarterly", "", "Not tested", "System Admin"],
        ["AI-05", "Safeguarding detail in general workspace", "P0 escalation + minimum data", "Tabletop drill", "Quarterly", "", "Not tested", "Safeguarding Focal Person"],
    ]:
        controls.append(row)
    style_sheet(controls, {"A": 14, "B": 36, "C": 40, "D": 30, "E": 14, "F": 14, "G": 16, "H": 26})
    incidents = wb.create_sheet("Incidents")
    incidents.append(["Incident ID", "Aggregate description", "Discovered", "Scope", "Containment", "Human owner", "Corrective action", "Closure date"])
    style_sheet(incidents, {"A": 18, "B": 44, "C": 14, "D": 24, "E": 38, "F": 22, "G": 38, "H": 14})
    add_instructions(wb, "Risk Register — Instructions", ["Use aggregate, non-identifying descriptions only.", "Score = likelihood × impact; score 12+ needs leadership review.", "Never enter names or details of children, beneficiaries, survivors, or incident parties.", "Escalate P0 matters through the human contact tree, not this workbook.", "Review weekly during the pilot."])
    wb.save(XLSX_DIR / "RISK_REGISTER.xlsx")

    # MEL tracker
    wb = Workbook()
    ws = wb.active
    ws.title = "Indicators"
    headers = ["Indicator ID", "Indicator", "Definition", "Numerator", "Denominator", "Unit", "Disaggregation", "Baseline", "Target", "Source", "Frequency", "Owner", "Limitations", "Status"]
    ws.append(headers)
    ws.append(["IND-EXAMPLE-001", "[Add]", "NEEDS VERIFICATION", "NEEDS VERIFICATION", "NEEDS VERIFICATION", "", "", "NEEDS VERIFICATION", "NEEDS VERIFICATION", "", "", "", "", "NEEDS VERIFICATION"])
    style_sheet(ws, {"A": 18, "B": 32, "C": 40, "D": 24, "E": 24, "F": 14, "G": 26, "H": 18, "I": 18, "J": 28, "K": 16, "L": 20, "M": 34, "N": 22})
    add_dropdown(ws, "Verified,Unverified,NEEDS VERIFICATION,Retired", "N2:N300")
    log = wb.create_sheet("Data Log")
    log.append(["Record ID", "Indicator ID", "Pseudonymous subject ID", "Period", "Location code", "Value", "Unit", "Source form", "Data-quality flag", "Verified by", "Notes"])
    log.append(["", "IND-EXAMPLE-001", "P-001", "", "", "", "", "", "No names or contact details", "", "Example — delete before real use"])
    style_sheet(log, {"A": 18, "B": 18, "C": 24, "D": 16, "E": 18, "F": 14, "G": 12, "H": 24, "I": 32, "J": 20, "K": 36})
    add_dropdown(log, "None,Missing value,Duplicate,Impossible value,Denominator mismatch,Definition changed,Needs field confirmation", "I2:I1000")
    add_instructions(wb, "MEL Indicator Tracker — Instructions", ["Do not create baselines or targets without an approved source.", "Use pseudonymous IDs; keep linkage tables in a restricted location.", "Never let AI silently correct source data.", "Separate observed data, participant reports, inference, and recommendations.", "Human MEL Lead verifies all donor-facing figures."])
    wb.save(XLSX_DIR / "MEL_INDICATOR_TRACKER.xlsx")


def create_agent_files():
    AGENT_DIR.mkdir(exist_ok=True)
    source = (ROOT / "02_AGENT_CHARTERS_AND_PROMPTS.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```text\n(.*?)\n```", source, flags=re.S)
    if len(blocks) < 12:
        raise RuntimeError(f"Expected at least 12 prompt blocks, found {len(blocks)}")
    preamble = blocks[0].strip()
    handoff = blocks[-1].strip()
    agents = [
        ("A1", "Chief of Staff / Orchestrator", "Internal briefs, routing, decisions", "Green"),
        ("A2", "Field Liaison", "Structured field reports", "Green/Amber"),
        ("A3", "Program & Project Manager", "Plans, milestones, risks", "Green/Amber"),
        ("A4", "MEL & Data Quality", "Indicators and data checks", "Green/Amber"),
        ("A5", "Research & Policy", "Evidence and policy drafts", "Green/Amber"),
        ("A6", "Communications & Community", "Content and reply drafts", "Amber"),
        ("A7", "Partnerships, Grants & Donors", "Opportunity and proposal drafts", "Amber/Red"),
        ("A8", "Finance & Administration", "Budget and admin packets", "Amber/Red"),
        ("A9", "Safeguarding, Risk & Compliance", "Escalation and checklists", "Red"),
        ("A10", "Knowledge Manager & Quality Gate", "Evidence check and archive", "Green/Amber/Red"),
    ]
    records = []
    filenames = [
        "A1_Chief_of_Staff.txt",
        "A2_Field_Liaison.txt",
        "A3_Program_Project_Manager.txt",
        "A4_MEL_Data_Quality.txt",
        "A5_Research_Policy.txt",
        "A6_Communications_Community.txt",
        "A7_Partnerships_Grants_Donors.txt",
        "A8_Finance_Administration.txt",
        "A9_Safeguarding_Risk_Compliance.txt",
        "A10_Knowledge_Quality_Gate.txt",
    ]
    for idx, ((aid, name, outputs, level), role_block, filename) in enumerate(zip(agents, blocks[1:11], filenames), start=1):
        content = preamble + "\n\n" + role_block.strip() + "\n\nSHARED HANDOFF PROTOCOL\n" + handoff + "\n"
        (AGENT_DIR / filename).write_text(content, encoding="utf-8")
        records.append({
            "id": aid,
            "name": name,
            "file": f"agents/{filename}",
            "primary_outputs": outputs,
            "approval_levels": level,
            "system_prompt": content,
        })
    payload = {
        "organization": "CPREC Nepal",
        "version": "1.0",
        "date": "2026-12-11",
        "timezone": "Asia/Kathmandu (NPT, UTC+05:45)",
        "human_in_the_loop": True,
        "common_preamble": preamble,
        "handoff_protocol": handoff,
        "agents": records,
    }
    (ROOT / "agent_prompts.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return records


def main():
    DOCX_DIR.mkdir(exist_ok=True)
    XLSX_DIR.mkdir(exist_ok=True)
    AGENT_DIR.mkdir(exist_ok=True)
    md_files = sorted([p for p in ROOT.glob("*.md") if not p.name.startswith("GOOGLE_DRIVE_INDEX") and p.name != "README.md"])
    md_files += sorted(TEMPLATE_DIR.glob("*.md"))
    for md in md_files:
        out = DOCX_DIR / (md.stem + ".docx")
        markdown_to_docx(md, out)
    create_workbooks()
    agents = create_agent_files()

    readme = """# CPREC Nepal — AI Agents Team Package\n\nThis workspace contains a human-in-the-loop AI operating system for CPREC Nepal's online coordination of field work.\n\n- Start with `00_START_HERE.md` or `docx/00_START_HERE.docx`.\n- Open `index.html` for the interactive dashboard.\n- Configure agents from `agents/` or `agent_prompts.json`.\n- Use `templates/`, `docx/`, and `spreadsheets/` for recurring work.\n- Complete `07_ORGANIZATION_FACTS.md` before any public or donor-facing output.\n- `04_AI_GOVERNANCE_AND_RISK.md` defines Green/Amber/Red approval rules.\n\n**Important:** AI agents prepare drafts only. People approve, publish, send, sign, pay, and handle safeguarding matters.\n\nVersion 1.0.1 · 11 December 2026 · Nepal Time (UTC+5:45)\n"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    # Private Google Drive index is intentionally not generated in this source repository.

    manifest = {
        "version": "1.0",
        "date": "2026-12-11",
        "agent_count": len(agents),
        "core_documents": [p.name for p in ROOT.glob("*.md")],
        "docx_documents": sorted(p.name for p in DOCX_DIR.glob("*.docx")),
        "spreadsheets": sorted(p.name for p in XLSX_DIR.glob("*.xlsx")),
        "dashboard": "index.html",
        "approval_model": "Green / Amber / Red; human-in-the-loop",
    }
    (ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    zip_path = ROOT / "CPREC_Nepal_AI_Team_Package.zip"
    if zip_path.exists():
        zip_path.unlink()
    excluded = {".git", "__pycache__", "Unselected files"}
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for path in ROOT.rglob("*"):
            if path.is_dir() or path.name == zip_path.name or any(part in excluded for part in path.parts):
                continue
            if path.stat().st_size > 20_000_000:
                continue
            z.write(path, path.relative_to(ROOT))
    print(f"Built {len(list(DOCX_DIR.glob('*.docx')))} DOCX files")
    print(f"Built {len(list(XLSX_DIR.glob('*.xlsx')))} XLSX files")
    print(f"Built {len(agents)} agent prompt files")
    print(f"Package: {zip_path}")


if __name__ == "__main__":
    main()

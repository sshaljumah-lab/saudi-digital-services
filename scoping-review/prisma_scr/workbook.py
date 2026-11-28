"""Excel screening workbooks: drop-down decisions, criteria sheet, live progress counts.

Reviewers fill only the yellow columns (decision, reason, notes). The workbook can be
imported directly with `prisma-scr screen import FILE.xlsx`.
"""

from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

FONT = "Arial"
YELLOW = PatternFill("solid", fgColor="FFF2CC")
HEAD = PatternFill("solid", fgColor="D9E1F2")
THIN = Side(style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
COLS = [  # header, width, fill-in?
    ("id", 13, False), ("decision", 12, True), ("reason", 30, True), ("notes", 26, True), ("flags", 18, False),
    ("title", 45, False), ("year", 7, False), ("authors", 22, False), ("venue", 22, False),
    ("link", 14, False), ("abstract", 90, False),
]
SHEET = "Screening"


def export_workbook(rows: list[dict], out: Path, *, stage: str, reviewer: str, protocol: dict) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = SHEET
    for c, (h, w, fill) in enumerate(COLS, 1):
        cell = ws.cell(row=1, column=c, value=h)
        cell.font = Font(name=FONT, bold=True)
        cell.fill = YELLOW if fill else HEAD
        cell.border = BOX
        cell.alignment = Alignment(vertical="center")
        ws.column_dimensions[cell.column_letter].width = w
    n = len(rows)
    for r, rec in enumerate(rows, 2):
        vals = [rec.get("id", ""), "", "", "", rec.get("flags", ""), rec.get("title", ""), rec.get("year", ""),
                rec.get("authors", ""), rec.get("venue", ""), "", (rec.get("abstract") or "")[:32000]]
        for c, v in enumerate(vals, 1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.font = Font(name=FONT, size=10)
            cell.border = BOX
            cell.alignment = Alignment(wrap_text=c in (3, 4, 5, 6, 8, 9, 11), vertical="top")
            if COLS[c - 1][2]:
                cell.fill = YELLOW
        url = rec.get("url") or (f"https://doi.org/{rec['doi']}" if rec.get("doi") else "")
        if url:
            link = ws.cell(row=r, column=10, value="open")
            link.hyperlink = url
            link.font = Font(name=FONT, size=10, color="0563C1", underline="single")
        ws.row_dimensions[r].height = 150
    ws.freeze_panes = "C2"
    last = n + 1

    allowed = "include,exclude,maybe" + (",not_retrieved" if stage == "ft" else "")
    dv = DataValidation(type="list", formula1=f'"{allowed}"', allow_blank=True, showDropDown=False,
                        errorTitle="Decision", error=f"Choose one of: {allowed}")
    ws.add_data_validation(dv)
    dv.add(f"B2:B{last}")

    reasons = protocol.get("exclusion_reasons") or []
    lists = wb.create_sheet("Lists")
    for i, rsn in enumerate(reasons, 1):
        lists.cell(row=i, column=1, value=rsn).font = Font(name=FONT)
    lists.sheet_state = "hidden"
    if reasons:
        rv = DataValidation(type="list", formula1=f"=Lists!$A$1:$A${len(reasons)}", allow_blank=True,
                            showErrorMessage=False)  # free text still allowed
        ws.add_data_validation(rv)
        rv.add(f"C2:C{last}")

    for word, colour in (("include", "C6EFCE"), ("exclude", "F8CBAD"), ("maybe", "FFE699"), ("not_retrieved", "D9D9D9")):
        ws.conditional_formatting.add(f"B2:B{last}", FormulaRule(formula=[f'$B2="{word}"'],
                                                                fill=PatternFill("solid", fgColor=colour)))

    # ---- Instructions
    ins = wb.create_sheet("Instructions", 0)
    ins.column_dimensions["A"].width = 26
    ins.column_dimensions["B"].width = 110
    elig = protocol.get("eligibility") or {}
    stage_name = "Title and abstract" if stage == "ta" else "Full text"
    lines = [
        ("Reviewer", reviewer), ("Stage", f"{stage_name} screening"), ("Records", str(n)), ("", ""),
        ("What to edit", "Only the yellow columns on the Screening sheet: decision (drop-down), reason, notes. Do not change the id column."),
        ("Decisions", "include = meets the criteria; exclude = clearly fails one; maybe = cannot tell from title and abstract "
                      "(maybe goes forward to full text)." + (" not_retrieved = full text unobtainable." if stage == "ft" else "")),
        ("Reason", "Required for exclusions at full text; optional but helpful at title/abstract. Pick from the list or type."),
        ("Independence", "Screen without consulting the other reviewer or any AI suggestions. Disagreements are resolved afterwards."),
        ("Flags", "Rule-based hints only (e.g. book review, language). They never decide a record."),
        ("Return", "Save the workbook and send it back, or import it: prisma-scr screen import FILE.xlsx "
                   f"--stage {stage} --reviewer {reviewer}"), ("", ""),
        ("Example row", "decision: exclude | reason: Focal text not substantially discussed | notes: As I Lay Dying, not The Sound and the Fury"),
        ("", ""), ("INCLUSION CRITERIA", ""),
    ]
    lines += [("", f"• {c}") for c in elig.get("inclusion", [])]
    lines += [("", ""), ("EXCLUSION CRITERIA", "")] + [("", f"• {c}") for c in elig.get("exclusion", [])]
    if reasons:
        lines += [("", ""), ("EXCLUSION REASONS", "")] + [("", f"{i}. {r}") for i, r in enumerate(reasons, 1)]
    for i, (a, b) in enumerate(lines, 1):
        ca, cb = ins.cell(row=i, column=1, value=a), ins.cell(row=i, column=2, value=b)
        ca.font = Font(name=FONT, bold=True)
        cb.font = Font(name=FONT)
        cb.alignment = Alignment(wrap_text=True, vertical="top")
    ins["A1"].fill = ins["B1"].fill = HEAD

    # ---- Progress (live formulas)
    pr = wb.create_sheet("Progress", 1)
    pr.column_dimensions["A"].width = 24
    pr.column_dimensions["B"].width = 12
    rng = f"{SHEET}!$B$2:$B${last}"
    items = [("Records", f"=COUNTA({SHEET}!$A$2:$A${last})"), ("Decided", f"=COUNTA({rng})"),
             ("include", f'=COUNTIF({rng},"include")'), ("exclude", f'=COUNTIF({rng},"exclude")'),
             ("maybe", f'=COUNTIF({rng},"maybe")'), ("Remaining", "=B2-B3")]
    if stage == "ft":
        items.insert(5, ("not_retrieved", f'=COUNTIF({rng},"not_retrieved")'))
        items[-1] = ("Remaining", "=B2-B3")
    pr.cell(row=1, column=1, value="Count").font = Font(name=FONT, bold=True)
    pr.cell(row=1, column=2, value="n").font = Font(name=FONT, bold=True)
    for i, (a, f) in enumerate(items, 2):
        pr.cell(row=i, column=1, value=a).font = Font(name=FONT)
        c = pr.cell(row=i, column=2, value=f)
        c.font = Font(name=FONT)
        c.number_format = "0"
    wb.active = wb.sheetnames.index(SHEET)
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)


def read_workbook(path: Path):
    """Yield (row_number, dict) from the Screening sheet."""
    wb = load_workbook(path, read_only=True, data_only=True)
    ws = wb[SHEET] if SHEET in wb.sheetnames else wb.active
    it = ws.iter_rows(values_only=True)
    header = [str(h).strip() if h is not None else "" for h in next(it)]
    for i, row in enumerate(it, 2):
        yield i, {h: ("" if v is None else str(v)) for h, v in zip(header, row)}

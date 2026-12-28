from pathlib import Path
from docx import Document
from docx.shared import Pt
import re


def add_runs(paragraph, text: str) -> None:
    parts = re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text)
    for p in parts:
        if not p:
            continue
        if p.startswith("**") and p.endswith("**"):
            run = paragraph.add_run(p[2:-2])
            run.bold = True
        elif p.startswith("`") and p.endswith("`"):
            run = paragraph.add_run(p[1:-1])
            run.font.name = "Consolas"
        else:
            paragraph.add_run(p)


def md_to_docx(md_path: Path, docx_path: Path) -> None:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip() == "---":
            i += 1
            continue
        if line.startswith("# "):
            doc.add_heading(line[2:].strip(), level=0)
        elif line.startswith("## "):
            doc.add_heading(line[3:].strip(), level=1)
        elif line.startswith("### "):
            doc.add_heading(line[4:].strip(), level=2)
        elif line.startswith("|") and "|" in line[1:]:
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                row = [c.strip() for c in lines[i].strip("|").split("|")]
                if not all(re.match(r"^:?-+:?$", c.replace(" ", "")) for c in row):
                    rows.append(row)
                i += 1
            if rows:
                table = doc.add_table(rows=len(rows), cols=len(rows[0]))
                table.style = "Table Grid"
                for r_idx, row in enumerate(rows):
                    for c_idx, cell in enumerate(row):
                        if c_idx < len(table.rows[r_idx].cells):
                            table.rows[r_idx].cells[c_idx].text = cell
            continue
        elif line.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_runs(p, line[2:])
        elif re.match(r"^\d+\. ", line):
            p = doc.add_paragraph(style="List Number")
            add_runs(p, re.sub(r"^\d+\. ", "", line))
        elif line.strip() == "":
            pass
        else:
            p = doc.add_paragraph()
            add_runs(p, line)
        i += 1
    docx_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(docx_path)
    print("wrote", docx_path)


if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    md_to_docx(base / "paper" / "Term_Paper_English.md", base / "paper" / "Term_Paper_English.docx")
    md_to_docx(base / "annex" / "A_resource_log.md", base / "annex" / "A_resource_log.docx")
    md_to_docx(base / "annex" / "B_AI_use_statement.md", base / "annex" / "B_AI_use_statement.docx")

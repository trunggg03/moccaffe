"""Generate an editable Word deployment guide from its Markdown source."""
from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "docs" / "HUONG_DAN_TRIEN_KHAI_CLOUDFLARE.md"
OUTPUT = ROOT / "docs" / "HUONG_DAN_TRIEN_KHAI_CLOUDFLARE.docx"

def set_font(style, size=13, bold=False):
    style.font.name = "Times New Roman"
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    style.font.size = Pt(size)
    style.font.bold = bold

def add_field(paragraph, instruction):
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), instruction)
    paragraph._p.append(field)

def add_table(doc, rows):
    usable = [r for index, r in enumerate(rows) if index != 1]
    if len(usable) < 2:
        return
    table = doc.add_table(rows=len(usable), cols=len(usable[0]))
    table.style = "Table Grid"
    for row_index, row in enumerate(usable):
        for cell_index, text in enumerate(row):
            cell = table.cell(row_index, cell_index)
            cell.text = ""
            run = cell.paragraphs[0].add_run(text.strip())
            run.bold = row_index == 0
            run.font.name = "Times New Roman"
            run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
            run.font.size = Pt(10)

def main():
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin, section.bottom_margin = Cm(2.5), Cm(2.5)
    section.left_margin, section.right_margin = Cm(3), Cm(2)
    set_font(doc.styles["Normal"], 13)
    doc.styles["Normal"].paragraph_format.line_spacing = 1.5
    doc.styles["Normal"].paragraph_format.space_after = Pt(6)
    for level, size in [(1, 16), (2, 14), (3, 13)]:
        set_font(doc.styles[f"Heading {level}"], size, True)

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    header.add_run("Mộc Café — Hướng dẫn triển khai Cloudflare").italic = True
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("Trang ")
    add_field(footer, "PAGE")

    for _ in range(7): doc.add_paragraph()
    cover = doc.add_paragraph()
    cover.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title = cover.add_run("HƯỚNG DẪN TRIỂN KHAI\nMỘC CAFÉ LÊN CLOUDFLARE")
    title.bold, title.font.size = True, Pt(21)
    sub = doc.add_paragraph("Tài liệu từng bước dành cho người mới")
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_page_break()
    doc.add_heading("Mục lục", level=1)
    add_field(doc.add_paragraph(), 'TOC \\o "1-3" \\h \\z \\u')
    doc.add_page_break()

    in_code = False
    rows = []
    def flush_table():
        nonlocal rows
        add_table(doc, rows)
        rows = []

    for raw in SOURCE.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if line.startswith("|") and line.endswith("|"):
            rows.append([part.strip() for part in line.strip("|").split("|")])
            continue
        flush_table()
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            paragraph = doc.add_paragraph()
            paragraph.paragraph_format.left_indent = Cm(0.8)
            run = paragraph.add_run(line)
            run.font.name, run.font.size = "Consolas", Pt(9)
            continue
        if not line.strip():
            continue
        if line.startswith("> "):
            p = doc.add_paragraph(line[2:])
            p.paragraph_format.left_indent = Cm(0.6)
            continue
        if line.startswith("### "):
            doc.add_heading(line[4:], level=3)
        elif line.startswith("## "):
            doc.add_heading(line[3:], level=2)
        elif line.startswith("# "):
            doc.add_heading(line[2:], level=1)
        elif line.startswith("- [ "):
            doc.add_paragraph(line[6:], style="List Bullet")
        elif line.startswith("- "):
            doc.add_paragraph(line[2:], style="List Bullet")
        elif len(line) > 3 and line[0].isdigit() and ". " in line[:5]:
            doc.add_paragraph(line, style="List Number")
        else:
            p = doc.add_paragraph(line.replace("**", ""))
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    flush_table()
    doc.save(OUTPUT)
    print(OUTPUT)

if __name__ == "__main__":
    main()

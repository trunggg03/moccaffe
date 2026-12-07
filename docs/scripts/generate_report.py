"""Generate the editable A4 Word report and its illustrative figures."""

from pathlib import Path
import re
import textwrap

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
SOURCE = DOCS / "BAO_CAO_DO_AN.md"
OUTPUT = DOCS / "BAO_CAO_DO_AN.docx"
FIGURES = DOCS / "figures"

GREEN = "#3D4B38"
PALE = "#F5F1E8"
INK = "#263027"
GOLD = "#B58D52"


def load_font(size):
    candidates = [
        Path("C:/Windows/Fonts/arial.ttf"),
        Path("C:/Windows/Fonts/segoeui.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


def draw_centered(draw, xy, text, font, fill, spacing=7):
    x1, y1, x2, y2 = xy
    lines = text.splitlines()
    sizes = [draw.textbbox((0, 0), line, font=font) for line in lines]
    heights = [box[3] - box[1] for box in sizes]
    total_height = sum(heights) + spacing * max(0, len(lines) - 1)
    y = y1 + (y2 - y1 - total_height) / 2
    for line, box, height in zip(lines, sizes, heights):
        width = box[2] - box[0]
        draw.text((x1 + (x2 - x1 - width) / 2, y), line, font=font, fill=fill)
        y += height + spacing


def draw_box(draw, xy, title, detail, title_font, detail_font, fill="#FFFFFF"):
    draw.rounded_rectangle(xy, radius=24, fill=fill, outline=GREEN, width=4)
    x1, y1, x2, y2 = xy
    draw_centered(draw, (x1 + 18, y1 + 18, x2 - 18, y1 + 90), title, title_font, GREEN)
    wrapped = "\n".join(textwrap.wrap(detail, width=25))
    draw_centered(draw, (x1 + 18, y1 + 92, x2 - 18, y2 - 18), wrapped, detail_font, INK)


def draw_arrow(draw, start, end, color=GOLD, width=7):
    draw.line((start, end), fill=color, width=width)
    x1, y1 = start
    x2, y2 = end
    draw.polygon(
        [(x2, y2), (x2 - 20, y2 - 12), (x2 - 20, y2 + 12)],
        fill=color,
    )


def make_architecture_figure(path):
    image = Image.new("RGB", (1700, 1050), PALE)
    draw = ImageDraw.Draw(image)
    title_font, box_title, body_font = load_font(46), load_font(31), load_font(25)
    draw.text((70, 38), "KIẾN TRÚC MINI PROJECT MỘC CAFÉ", font=title_font, fill=GREEN)

    draw_box(draw, (55, 190, 390, 430), "Người dùng", "Khách hàng • quản trị viên\nTrình duyệt web", box_title, body_font)
    draw_box(draw, (520, 160, 1010, 460), "Cloudflare Worker", "Hono API • TypeScript\nWorkers Assets phục vụ UI\nNghiệp vụ đơn, admin, Catalog", box_title, body_font, "#E8ECDD")
    draw_box(draw, (1200, 115, 1630, 350), "D1", "Menu • đơn hàng\norder_items", box_title, body_font)
    draw_box(draw, (1200, 390, 1630, 625), "R2", "Ảnh sản phẩm\nObject storage", box_title, body_font)
    draw_box(draw, (75, 650, 505, 900), "Catalog stream", "Sự kiện truy cập/tương tác\nCountry • device • time", box_title, body_font)
    draw_box(draw, (635, 650, 1065, 900), "AI + Vectorize", "Chat tư vấn menu\nEmbedding • FAQ retrieval", box_title, body_font)
    draw_box(draw, (1190, 705, 1630, 945), "GHN / VNPay", "Tích hợp tùy cấu hình\nGiao hàng • thanh toán", box_title, body_font)

    draw_arrow(draw, (390, 305), (520, 305))
    draw_arrow(draw, (1010, 250), (1200, 235))
    draw_arrow(draw, (1010, 355), (1200, 505))
    draw_arrow(draw, (570, 460), (390, 650))
    draw_arrow(draw, (770, 460), (845, 650))
    draw_arrow(draw, (970, 460), (1240, 705))
    draw.text(
        (70, 975),
        "Sơ đồ logic theo mã nguồn; không biểu thị trạng thái deployment production.",
        font=body_font,
        fill=INK,
    )
    image.save(path)


def make_deploy_figure(path):
    image = Image.new("RGB", (1700, 790), PALE)
    draw = ImageDraw.Draw(image)
    title_font, box_title, body_font = load_font(46), load_font(30), load_font(24)
    draw.text((70, 38), "LUỒNG TRIỂN KHAI THAM KHẢO", font=title_font, fill=GREEN)
    boxes = [
        (50, 180, 400, 480, "1. Tạo tài nguyên", "D1 • R2\nAI • Vectorize\nXác nhận tên và ID"),
        (475, 180, 825, 480, "2. Cấu hình Worker", "Bindings • vars\nSecrets an toàn\nKiểm tra môi trường"),
        (900, 180, 1250, 480, "3. Migrate & deploy", "Typecheck • test\nD1 migration\nWrangler deploy"),
        (1325, 180, 1650, 480, "4. Smoke test", "HTTPS • API\nAdmin • tích hợp\nLogs & dữ liệu"),
    ]
    for x1, y1, x2, y2, title, detail in boxes:
        draw_box(draw, (x1, y1, x2, y2), title, detail, box_title, body_font, "#FFFFFF")
    draw_arrow(draw, (400, 330), (475, 330))
    draw_arrow(draw, (825, 330), (900, 330))
    draw_arrow(draw, (1250, 330), (1325, 330))
    draw.rounded_rectangle((70, 570, 1630, 700), radius=20, fill="#E8ECDD")
    draw_centered(
        draw,
        (90, 585, 1610, 685),
        "Minh họa quy trình, KHÔNG phải ảnh chụp Dashboard.\nProduction chưa được xác minh trong lần lập báo cáo.",
        body_font,
        GREEN,
    )
    image.save(path)


def prepare_figures():
    FIGURES.mkdir(parents=True, exist_ok=True)
    home_source = DOCS / "homepage-local.png"
    admin_source = DOCS / "admin-login-ui-local.png"
    if not home_source.exists() or not admin_source.exists():
        raise FileNotFoundError("Không tìm thấy ảnh giao diện local cần để tạo báo cáo.")

    with Image.open(home_source) as source:
        width, height = source.size
        source.crop((0, 0, width, min(height, 1450))).save(FIGURES / "ui-home-local.png")
    with Image.open(admin_source) as source:
        source.crop((0, 0, min(source.width, 940), min(source.height, 720))).save(
            FIGURES / "admin-login-local.png"
        )
    make_architecture_figure(FIGURES / "architecture.png")
    make_deploy_figure(FIGURES / "deploy-flow.png")


def set_font(style, size=13, bold=False, color=None):
    style.font.name = "Times New Roman"
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    style.font.size = Pt(size)
    style.font.bold = bold
    if color:
        style.font.color.rgb = RGBColor.from_string(color.lstrip("#"))


def add_field(paragraph, instruction):
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), instruction)
    paragraph._p.append(field)


def set_cell_text(cell, text, bold=False):
    cell.text = ""
    paragraph = cell.paragraphs[0]
    paragraph.paragraph_format.space_after = Pt(2)
    run = paragraph.add_run(text.strip().replace("`", "").replace("**", ""))
    run.bold = bold
    run.font.name = "Times New Roman"
    run.font.size = Pt(9)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")


def add_markdown_table(doc, rows):
    cleaned = [row for row in rows if not all(re.fullmatch(r":?-{3,}:?", cell) for cell in row)]
    if not cleaned:
        return
    columns = max(len(row) for row in cleaned)
    table = doc.add_table(rows=len(cleaned), cols=columns)
    table.style = "Table Grid"
    table.autofit = True
    for row_index, row in enumerate(cleaned):
        for column_index in range(columns):
            value = row[column_index] if column_index < len(row) else ""
            set_cell_text(table.cell(row_index, column_index), value, row_index == 0)
    doc.add_paragraph()


def add_markdown_image(doc, line):
    match = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", line.strip())
    if not match:
        return False
    image_path = (DOCS / match.group(2)).resolve()
    if not image_path.is_file():
        raise FileNotFoundError(f"Không tìm thấy hình minh họa: {image_path}")
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    width_cm = 10.8 if "ui-home" in image_path.name else 12.5
    if image_path.name in ("architecture.png", "deploy-flow.png"):
        width_cm = 15.5
    paragraph.add_run().add_picture(str(image_path), width=Cm(width_cm))
    return True


def main():
    prepare_figures()
    text = SOURCE.read_text(encoding="utf-8")
    marker = "<!-- report-body -->"
    if marker not in text:
        raise ValueError(f"Không tìm thấy dấu phân cách nội dung: {marker}")
    lines = text.split(marker, 1)[1].splitlines()

    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin, section.bottom_margin = Cm(2.4), Cm(2.3)
    section.left_margin, section.right_margin = Cm(3.0), Cm(2.0)
    set_font(doc.styles["Normal"], 13)
    doc.styles["Normal"].paragraph_format.line_spacing = 1.5
    doc.styles["Normal"].paragraph_format.space_after = Pt(6)
    for level, size in ((1, 16), (2, 14), (3, 13)):
        set_font(doc.styles[f"Heading {level}"], size, True, GREEN)
        doc.styles[f"Heading {level}"].paragraph_format.space_before = Pt(14)
        doc.styles[f"Heading {level}"].paragraph_format.space_after = Pt(8)
    set_font(doc.styles["List Bullet"], 13)
    set_font(doc.styles["List Number"], 13)

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    header.add_run("Báo cáo mini project — Mộc Café").italic = True
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("Trang ")
    add_field(footer, "PAGE")

    for _ in range(4):
        doc.add_paragraph()
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("BÁO CÁO MINI PROJECT")
    run.bold, run.font.size = True, Pt(21)
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run("HỆ THỐNG ĐẶT MÓN TRỰC TUYẾN MỘC CAFÉ")
    run.bold, run.font.size = True, Pt(18)
    doc.add_paragraph(
        "\nTrường: [BỔ SUNG TÊN TRƯỜNG]\n"
        "Khoa/Bộ môn: [BỔ SUNG KHOA/BỘ MÔN]\n"
        "Học phần: [BỔ SUNG TÊN HỌC PHẦN]\n"
        "Nhóm: Nhóm 06 — CNTTK22E (đối chiếu trước khi nộp)\n"
        "Sinh viên: [BỔ SUNG HỌ TÊN VÀ MSSV]\n"
        "Giảng viên hướng dẫn: [BỔ SUNG HỌ TÊN]"
    )
    location = doc.add_paragraph("[ĐỊA ĐIỂM], 2026")
    location.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_page_break()

    doc.add_heading("MỤC LỤC", level=1)
    add_field(doc.add_paragraph(), 'TOC \\o "1-3" \\h \\z \\u')
    doc.add_paragraph(
        "Trong Microsoft Word, chọn Update Field → Update entire table để cập nhật số trang."
    )
    doc.add_page_break()

    in_code = False
    code_lines = []
    table_rows = []

    def flush_table():
        nonlocal table_rows
        if table_rows:
            add_markdown_table(doc, table_rows)
            table_rows = []

    def flush_code():
        nonlocal code_lines
        if code_lines:
            paragraph = doc.add_paragraph()
            paragraph.paragraph_format.left_indent = Cm(0.7)
            paragraph.paragraph_format.space_after = Pt(2)
            run = paragraph.add_run("\n".join(code_lines))
            run.font.name = "Consolas"
            run.font.size = Pt(9)
            code_lines = []

    for raw in lines:
        line = raw.rstrip()
        if line.startswith("```"):
            flush_table()
            if in_code:
                flush_code()
            in_code = not in_code
            continue
        if in_code:
            code_lines.append(line)
            continue
        if line.startswith("|") and line.endswith("|"):
            table_rows.append([cell.strip() for cell in line.strip("|").split("|")])
            continue
        flush_table()
        if not line.strip() or line.strip() == "---":
            continue
        if add_markdown_image(doc, line):
            continue
        if line.startswith("### "):
            doc.add_heading(line[4:], level=3)
        elif line.startswith("## "):
            doc.add_heading(line[3:], level=2)
        elif line.startswith("# "):
            doc.add_heading(line[2:], level=1)
        elif line.startswith("- [ ] "):
            doc.add_paragraph("☐ " + line[6:], style="List Bullet")
        elif line.startswith("- "):
            doc.add_paragraph(line[2:].replace("**", "").replace("`", ""), style="List Bullet")
        elif re.match(r"^\d+\.\s", line):
            doc.add_paragraph(re.sub(r"^\d+\.\s", "", line), style="List Number")
        else:
            paragraph = doc.add_paragraph(line.replace("**", "").replace("`", ""))
            paragraph.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    flush_table()
    flush_code()
    settings = doc.settings.element
    update_fields = OxmlElement("w:updateFields")
    update_fields.set(qn("w:val"), "true")
    settings.append(update_fields)
    doc.save(OUTPUT)
    print(f"Generated: {OUTPUT}")
    print(f"Figures: {FIGURES}")


if __name__ == "__main__":
    main()

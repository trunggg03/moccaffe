"""Export docs/BAO_CAO_TOT_NGHIEP_ICTU.md to an ICTU-standard A4 Word (.docx) file."""

from pathlib import Path
import re

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
SOURCE = DOCS / "BAO_CAO_TOT_NGHIEP_ICTU.md"
OUTPUT = DOCS / "BAO_CAO_TOT_NGHIEP_ICTU.docx"
FIGURES = DOCS / "figures"
ICTU_LOGO = ROOT / "ictu" / "Template_DA_KLTN_ICTU" / "Figures" / "logo_ictu.jpg"

BLACK = RGBColor(0, 0, 0)
PRIMARY = "#1F3A52"
BORDER = "#334E68"
FILL_LIGHT = "#F4F6F8"
FILL_ACCENT = "#E6EEF5"
TEXT_DARK = "#111827"
TEXT_MUTED = "#4B5563"


def load_font(size: int, bold: bool = False):
    candidates = (
        [
            Path("C:/Windows/Fonts/timesbd.ttf"),
            Path("C:/Windows/Fonts/arialbd.ttf"),
            Path("C:/Windows/Fonts/segoeuib.ttf"),
        ]
        if bold
        else [
            Path("C:/Windows/Fonts/times.ttf"),
            Path("C:/Windows/Fonts/arial.ttf"),
            Path("C:/Windows/Fonts/segoeui.ttf"),
        ]
    )
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


def draw_centered_text(draw, box, text, font, fill, line_spacing=6):
    x1, y1, x2, y2 = box
    lines = text.splitlines()
    bboxes = [draw.textbbox((0, 0), line, font=font) for line in lines]
    heights = [b[3] - b[1] for b in bboxes]
    total_h = sum(heights) + line_spacing * max(0, len(lines) - 1)
    y = y1 + (y2 - y1 - total_h) / 2
    for line, b, h in zip(lines, bboxes, heights):
        w = b[2] - b[0]
        draw.text((x1 + (x2 - x1 - w) / 2, y), line, font=font, fill=fill)
        y += h + line_spacing


def draw_box(draw, xy, title, body, title_font, body_font, fill="#FFFFFF", outline=BORDER):
    draw.rounded_rectangle(xy, radius=14, fill=fill, outline=outline, width=3)
    x1, y1, x2, y2 = xy
    if body:
        draw_centered_text(draw, (x1 + 12, y1 + 10, x2 - 12, y1 + 52), title, title_font, PRIMARY)
        draw.line((x1 + 16, y1 + 54, x2 - 16, y1 + 54), fill="#D1D5DB", width=2)
        draw_centered_text(draw, (x1 + 12, y1 + 58, x2 - 12, y2 - 10), body, body_font, TEXT_DARK)
    else:
        draw_centered_text(draw, (x1 + 12, y1 + 8, x2 - 12, y2 - 8), title, title_font, TEXT_DARK)


def draw_arrow(draw, start, end, color=BORDER, width=3):
    draw.line((start, end), fill=color, width=width)
    x1, y1 = start
    x2, y2 = end
    dx, dy = x2 - x1, y2 - y1
    length = max((dx * dx + dy * dy) ** 0.5, 1.0)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    size = 13
    p1 = (x2, y2)
    p2 = (x2 - ux * size + px * 6, y2 - uy * size + py * 6)
    p3 = (x2 - ux * size - px * 6, y2 - uy * size - py * 6)
    draw.polygon([p1, p2, p3], fill=color)


def generate_architecture_diagram(path: Path):
    img = Image.new("RGB", (1520, 860), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    f_title = load_font(30, True)
    f_head = load_font(22, True)
    f_body = load_font(19, False)

    draw.text((40, 24), "KIẾN TRÚC TỔNG THỂ HỆ THỐNG MỘC CAFÉ TRÊN CLOUDFLARE", font=f_title, fill=PRIMARY)

    # Clients
    draw_box(draw, (45, 130, 385, 290), "Trình duyệt Khách hàng", "index.html • app.css\napp.js • chat.js", f_head, f_body, FILL_ACCENT)
    draw_box(draw, (45, 340, 385, 500), "Trình duyệt Quản trị viên", "admin.html • admin.css\nadmin.js (Bearer Token)", f_head, f_body, FILL_ACCENT)

    # Worker box
    draw.rounded_rectangle((470, 105, 1015, 530), radius=18, fill=FILL_LIGHT, outline=BORDER, width=3)
    draw.text((515, 122), "Cloudflare Edge (Worker: moc-cafe-ordering)", font=f_head, fill=PRIMARY)
    draw_box(draw, (505, 170, 980, 325), "Hono API & Middleware (src/index.ts)", "Định tuyến REST API • Workers Assets (./public)\nMiddleware ghi nhận page_view (run_worker_first)", f_head, f_body, "#FFFFFF")
    draw_box(draw, (505, 355, 980, 500), "Mô-đun nghiệp vụ (TypeScript)", "validation.ts (Zod) • vnpay.ts (HMAC-SHA512)\nghn.ts (API v2) • chat-policy.ts & menu.ts", f_head, f_body, "#FFFFFF")

    # Data & AI services
    draw_box(draw, (1100, 110, 1475, 255), "Cloudflare D1", "moc-cafe-db (SQLite)\nproducts • orders • order_items", f_head, f_body)
    draw_box(draw, (1100, 290, 1475, 435), "Cloudflare R2", "moc-cafe-product-images\nLưu ảnh sản phẩm tải lên", f_head, f_body)
    draw_box(draw, (1100, 470, 1475, 625), "Workers AI & Vectorize", "embeddinggemma-300m (768d)\ngemma-4-26b-a4b-it • moc-cafe-menu", f_head, f_body)

    # External integrations
    draw_box(draw, (120, 650, 510, 800), "Catalog Stream", "Gửi bất đồng bộ (waitUntil)\npage_view • click • submit • change", f_head, f_body, "#FFF8E7", "#8B6914")
    draw_box(draw, (580, 650, 970, 800), "Cổng thanh toán VNPay 2.1.0", "Tạo URL thanh toán • IPN & Return URL\nXác minh chữ ký HMAC-SHA512", f_head, f_body, "#FFF8E7", "#8B6914")
    draw_box(draw, (1040, 650, 1475, 800), "Dịch vụ vận chuyển GHN v2", "Địa chỉ 3 cấp • Báo cước vận chuyển\nTạo & đồng bộ trạng thái vận đơn", f_head, f_body, "#FFF8E7", "#8B6914")

    # Arrows
    draw_arrow(draw, (385, 210), (505, 235))
    draw_arrow(draw, (385, 420), (505, 275))
    draw_arrow(draw, (980, 225), (1100, 185))
    draw_arrow(draw, (980, 280), (1100, 360))
    draw_arrow(draw, (980, 455), (1100, 545))
    draw_arrow(draw, (570, 530), (340, 650))
    draw_arrow(draw, (750, 530), (775, 650))
    draw_arrow(draw, (920, 530), (1180, 650))

    img.save(path)


def generate_usecase_diagram(path: Path):
    img = Image.new("RGB", (1500, 900), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    f_title = load_font(30, True)
    f_sub = load_font(22, True)
    f_body = load_font(20, False)

    draw.text((40, 24), "SƠ ĐỒ USE CASE TỔNG QUÁT - HỆ THỐNG MỘC CAFÉ", font=f_title, fill=PRIMARY)
    draw.rounded_rectangle((330, 85, 1130, 845), radius=18, fill=FILL_LIGHT, outline=BORDER, width=3)
    draw.text((545, 102), "Hệ thống đặt món Mộc Café", font=f_sub, fill=PRIMARY)

    draw_box(draw, (45, 220, 260, 310), "Khách hàng", "", f_sub, f_body, FILL_ACCENT)
    draw_box(draw, (45, 575, 260, 665), "Quản trị viên", "", f_sub, f_body, FILL_ACCENT)
    draw_box(draw, (1210, 195, 1455, 285), "Cổng VNPay", "", f_sub, f_body, "#FFF8E7", "#8B6914")
    draw_box(draw, (1210, 395, 1455, 485), "Hệ thống GHN", "", f_sub, f_body, "#FFF8E7", "#8B6914")
    draw_box(draw, (1210, 610, 1455, 710), "Workers AI &\nVectorize", "", f_sub, f_body, "#FFF8E7", "#8B6914")

    customer_ucs = [
        ("UC01: Xem & lọc thực đơn", 160),
        ("UC02: Quản lý giỏ hàng", 230),
        ("UC03: Đặt món & tính phí giao", 300),
        ("UC04: Thanh toán COD / CK / VNPay", 370),
        ("UC05: Hỏi đáp trợ lý RAG", 440),
    ]
    admin_ucs = [
        ("UC06: Đăng nhập quản trị", 530),
        ("UC07: Xem & lọc đơn hàng", 600),
        ("UC08: Xử lý đơn & xác nhận thu tiền", 670),
        ("UC09: Tạo & đồng bộ vận đơn GHN", 740),
        ("UC10: Tải ảnh R2 & Seed Vectorize", 810),
    ]

    for label, cy in customer_ucs:
        draw.ellipse((420, cy - 26, 1040, cy + 26), fill="#FFFFFF", outline=BORDER, width=2)
        draw_centered_text(draw, (430, cy - 22, 1030, cy + 22), label, f_body, TEXT_DARK)
        draw.line((260, 265, 420, cy), fill=BORDER, width=2)

    for label, cy in admin_ucs:
        draw.ellipse((420, cy - 26, 1040, cy + 26), fill="#FFFFFF", outline=BORDER, width=2)
        draw_centered_text(draw, (430, cy - 22, 1030, cy + 22), label, f_body, TEXT_DARK)
        draw.line((260, 620, 420, cy), fill=BORDER, width=2)

    draw.line((1040, 370, 1210, 240), fill="#8B6914", width=2)
    draw.line((1040, 300, 1210, 440), fill="#8B6914", width=2)
    draw.line((1040, 740, 1210, 440), fill="#8B6914", width=2)
    draw.line((1040, 440, 1210, 660), fill="#8B6914", width=2)
    draw.line((1040, 810, 1210, 660), fill="#8B6914", width=2)

    img.save(path)


def generate_erd_diagram(path: Path):
    img = Image.new("RGB", (1520, 760), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    f_title = load_font(30, True)
    f_head = load_font(22, True)
    f_body = load_font(19, False)

    draw.text((40, 24), "SƠ ĐỒ THỰC THỂ - LIÊN KẾT (ERD) CƠ SỞ DỮ LIỆU D1", font=f_title, fill=PRIMARY)

    def draw_entity(xy, name, fields):
        x1, y1, x2, y2 = xy
        draw.rounded_rectangle(xy, radius=12, fill="#FFFFFF", outline=BORDER, width=3)
        draw.rounded_rectangle((x1, y1, x2, y1 + 48), radius=12, fill=FILL_ACCENT, outline=BORDER, width=3)
        draw_centered_text(draw, (x1 + 8, y1 + 6, x2 - 8, y1 + 44), name, f_head, PRIMARY)
        y = y1 + 60
        for field in fields:
            draw.text((x1 + 18, y), field, font=f_body, fill=TEXT_DARK)
            y += 30

    draw_entity(
        (45, 110, 435, 515),
        "products",
        [
            "PK  id (TEXT)",
            "    name (TEXT)",
            "    description (TEXT)",
            "    category (TEXT)",
            "    category_label (TEXT)",
            "    price_vnd (INTEGER)",
            "    image_key (TEXT)",
            "    is_available (INTEGER)",
            "    weight_g (INTEGER)",
            "    embedding (TEXT)",
            "    created_at (TEXT)",
        ],
    )
    draw_entity(
        (545, 165, 955, 480),
        "order_items",
        [
            "PK  id (INTEGER AUTO)",
            "FK  order_id -> orders.id",
            "FK  product_id -> products.id",
            "    product_name (TEXT)",
            "    unit_price_vnd (INTEGER)",
            "    quantity (INTEGER)",
            "    line_total_vnd (INTEGER)",
            "    weight_g (INTEGER)",
        ],
    )
    draw_entity(
        (1065, 95, 1475, 700),
        "orders",
        [
            "PK  id (TEXT UUID)",
            "    customer_name (TEXT)",
            "    customer_phone (TEXT)",
            "    fulfillment_type (TEXT)",
            "    delivery_address (TEXT)",
            "    delivery_street / ward / district",
            "    customer_note (TEXT)",
            "    subtotal_vnd (INTEGER)",
            "    delivery_fee_vnd (INTEGER)",
            "    total_vnd (INTEGER)",
            "    status (TEXT)",
            "    payment_method (TEXT)",
            "    payment_status (TEXT)",
            "    payment_transaction_no / paid_at",
            "UK  ghn_order_code (TEXT)",
            "    ghn_status / ghn_fee_vnd",
            "    shipping_label_url / created_at",
        ],
    )

    draw_arrow(draw, (435, 310), (545, 310))
    draw.text((455, 275), "1 : N", font=f_head, fill=PRIMARY)
    draw_arrow(draw, (1065, 310), (955, 310))
    draw.text((978, 275), "1 : N", font=f_head, fill=PRIMARY)
    draw.text((545, 535), "ON DELETE CASCADE khi xóa orders", font=f_body, fill=TEXT_MUTED)

    img.save(path)


def generate_sequence_diagram(path: Path):
    img = Image.new("RGB", (1520, 860), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    f_title = load_font(28, True)
    f_head = load_font(20, True)
    f_body = load_font(18, False)

    draw.text((40, 22), "SƠ ĐỒ TUẦN TỰ: ĐẶT HÀNG, TÍNH PHÍ GIAO HÀNG VÀ THANH TOÁN", font=f_title, fill=PRIMARY)

    actors = [
        ("Khách hàng\n(Trình duyệt)", 170),
        ("Cloudflare Worker\n(Hono API)", 490),
        ("Cloudflare D1", 810),
        ("GHN API v2", 1090),
        ("VNPay Gateway", 1360),
    ]
    for label, cx in actors:
        draw_box(draw, (cx - 110, 82, cx + 110, 146), label, "", f_head, f_body, FILL_ACCENT)
        draw.line((cx, 146, cx, 820), fill="#9CA3AF", width=2)

    steps = [
        (170, 490, 195, "1. POST /api/orders (productId, quantity, địa chỉ, paymentMethod)"),
        (490, 490, 250, "2. Kiểm tra dữ liệu bằng Zod (orderRequestSchema)"),
        (490, 810, 305, "3. findProducts(): truy vấn giá & trọng lượng thực tế"),
        (810, 490, 355, "4. Trả danh sách sản phẩm hợp lệ từ D1"),
        (490, 1090, 415, "5. [Nếu GHN] Báo phí vận chuyển theo tổng trọng lượng"),
        (1090, 490, 465, "6. Trả cước vận chuyển (hoặc áp phí cố định 15.000đ)"),
        (490, 810, 525, "7. DB.batch(): ghi đồng bộ orders + order_items"),
        (490, 170, 580, "8. 201 Created (orderId, total, paymentUrl / VietQR)"),
        (170, 1360, 645, "9. [Nếu VNPay] Chuyển hướng thanh toán ký HMAC-SHA512"),
        (1360, 490, 705, "10. GET /api/payments/vnpay/ipn (xác minh chữ ký & số tiền)"),
        (490, 810, 760, "11. Cập nhật payment_status = 'paid' và paid_at"),
    ]
    for x1, x2, y, text in steps:
        if x1 == x2:
            draw.rounded_rectangle((x1 - 15, y - 16, x1 + 420, y + 18), radius=6, fill=FILL_LIGHT, outline=BORDER, width=1)
            draw.text((x1 - 4, y - 10), text, font=f_body, fill=TEXT_DARK)
        else:
            draw_arrow(draw, (x1, y), (x2, y))
            tx = min(x1, x2) + 16
            draw.text((tx, y - 24), text, font=f_body, fill=TEXT_DARK)

    img.save(path)


def generate_rag_diagram(path: Path):
    img = Image.new("RGB", (1500, 620), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    f_title = load_font(28, True)
    f_head = load_font(21, True)
    f_body = load_font(18, False)

    draw.text((40, 24), "LUỒNG XỬ LÝ TRỢ LÝ TƯ VẤN THỰC ĐƠN THEO KIẾN TRÚC RAG", font=f_title, fill=PRIMARY)

    draw_box(draw, (40, 230, 290, 390), "1. Yêu cầu khách", "POST /api/chat\nCâu hỏi + 6 lượt gần nhất\nKiểm tra Zod (1-500 ký tự)", f_head, f_body, FILL_ACCENT)
    draw_box(draw, (370, 110, 700, 270), "2A. Đọc thực đơn D1", "Truy vấn trực tiếp products\n(is_available = 1)\nLuôn đúng giá mới nhất", f_head, f_body)
    draw_box(draw, (370, 350, 700, 520), "2B. Truy xuất RAG", "embeddinggemma-300m (768d)\nVectorize query (topK = 5)\nLọc ngữ cảnh FAQ liên quan", f_head, f_body)
    draw_box(draw, (790, 210, 1130, 410), "3. Ghép Prompt & LLM", "chatSystemPrompt an toàn\n+ Menu D1 + RAG FAQ\ngemma-4-26b-a4b-it", f_head, f_body, FILL_LIGHT)
    draw_box(draw, (1210, 230, 1460, 390), "4. Phản hồi UI", "JSON { response }\nTối đa 3 món gợi ý\nKhông bịa tồn kho/giá", f_head, f_body, FILL_ACCENT)

    draw_arrow(draw, (290, 280), (370, 195))
    draw_arrow(draw, (290, 340), (370, 430))
    draw_arrow(draw, (700, 195), (790, 280))
    draw_arrow(draw, (700, 430), (790, 340))
    draw_arrow(draw, (1130, 310), (1210, 310))

    img.save(path)


def prepare_all_figures():
    FIGURES.mkdir(parents=True, exist_ok=True)
    generate_architecture_diagram(FIGURES / "architecture-ictu.png")
    generate_usecase_diagram(FIGURES / "usecase-ictu.png")
    generate_erd_diagram(FIGURES / "erd-ictu.png")
    generate_sequence_diagram(FIGURES / "sequence-order-ictu.png")
    generate_rag_diagram(FIGURES / "rag-flow-ictu.png")


def set_run_font(run, size=13, bold=False, italic=False, font_name="Times New Roman"):
    run.font.name = font_name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = BLACK
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(attr), font_name)


def set_style_font(style, size=13, bold=False, italic=False):
    style.font.name = "Times New Roman"
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.italic = italic
    style.font.color.rgb = BLACK
    rPr = style._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(attr), "Times New Roman")


def configure_page_margins(section):
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(3.5)
    section.right_margin = Cm(2.0)


def remove_page_border(section):
    sectPr = section._sectPr
    for existing in sectPr.findall(qn("w:pgBorders")):
        sectPr.remove(existing)


def add_cover_border(section):
    remove_page_border(section)
    sectPr = section._sectPr
    pgBorders = OxmlElement("w:pgBorders")
    pgBorders.set(qn("w:offsetFrom"), "text")
    for side in ("top", "left", "bottom", "right"):
        border = OxmlElement(f"w:{side}")
        border.set(qn("w:val"), "thickThinSmallGap")
        border.set(qn("w:sz"), "18")
        border.set(qn("w:space"), "16")
        border.set(qn("w:color"), "000000")
        pgBorders.append(border)
    sectPr.append(pgBorders)


def set_page_numbering(section, fmt: str, start: int = 1):
    section.footer.is_linked_to_previous = False
    section.header.is_linked_to_previous = False
    sectPr = section._sectPr
    for existing in sectPr.findall(qn("w:pgNumType")):
        sectPr.remove(existing)
    pgNumType = OxmlElement("w:pgNumType")
    pgNumType.set(qn("w:fmt"), fmt)
    pgNumType.set(qn("w:start"), str(start))
    sectPr.append(pgNumType)

    footer = section.footer.paragraphs[0]
    footer.text = ""
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_field(footer, "PAGE")


def add_field(paragraph, instruction: str):
    run = paragraph.add_run()
    set_run_font(run, 12)
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {instruction} "
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_sep)
    run._r.append(fld_end)


def add_formatted_runs(paragraph, text: str, size: int = 13, base_bold: bool = False, base_italic: bool = False):
    cleaned = text.replace(r"\_", "_")
    token_re = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)")
    pos = 0
    for match in token_re.finditer(cleaned):
        if match.start() > pos:
            r = paragraph.add_run(cleaned[pos:match.start()])
            set_run_font(r, size, base_bold, base_italic)
        tok = match.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            r = paragraph.add_run(tok[2:-2])
            set_run_font(r, size, True, base_italic)
        elif tok.startswith("*") and tok.endswith("*"):
            r = paragraph.add_run(tok[1:-1])
            set_run_font(r, size, base_bold, True)
        elif tok.startswith("`") and tok.endswith("`"):
            r = paragraph.add_run(tok[1:-1])
            set_run_font(r, max(size - 1, 10), base_bold, base_italic, "Consolas")
        pos = match.end()
    if pos < len(cleaned):
        r = paragraph.add_run(cleaned[pos:])
        set_run_font(r, size, base_bold, base_italic)


def shade_cell(cell, fill_hex: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)
    tcPr.append(shd)


def set_table_borders_none(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), "none")
        borders.append(el)
    tblPr.append(borders)


def set_table_width_and_padding(table, width_dxa: int = 8788):
    tblPr = table._tbl.tblPr
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(width_dxa))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)

    tblCellMar = OxmlElement("w:tblCellMar")
    for side, val in (("top", "60"), ("bottom", "60"), ("left", "100"), ("right", "100")):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), val)
        node.set(qn("w:type"), "dxa")
        tblCellMar.append(node)
    tblPr.append(tblCellMar)


def add_table(doc, rows):
    cleaned = [r for r in rows if not all(re.fullmatch(r":?-{3,}:?", c.strip()) for c in r)]
    if not cleaned:
        return
    cols = max(len(r) for r in cleaned)
    table = doc.add_table(rows=len(cleaned), cols=cols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    set_table_width_and_padding(table, 8788)

    for r_idx, row in enumerate(cleaned):
        is_header = r_idx == 0
        trPr = table.rows[r_idx]._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        if is_header:
            trPr.append(OxmlElement("w:tblHeader"))

        for c_idx in range(cols):
            cell = table.cell(r_idx, c_idx)
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            if is_header:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                shade_cell(cell, "EAEAEA")
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            val = row[c_idx] if c_idx < len(row) else ""
            add_formatted_runs(p, val, size=11, base_bold=is_header)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)


def add_cover_page(doc, is_sub_cover: bool = False):
    def add_centered(text, size=13, bold=False, italic=False, before=0, after=4):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(before)
        p.paragraph_format.space_after = Pt(after)
        p.paragraph_format.line_spacing = 1.25
        r = p.add_run(text)
        set_run_font(r, size, bold, italic)
        return p

    add_centered("ĐẠI HỌC THÁI NGUYÊN", 13, True, before=6, after=2)
    add_centered("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG", 13, True, after=4)
    add_centered("KHOA CÔNG NGHỆ THÔNG TIN", 13, True, after=20)

    if ICTU_LOGO.is_file():
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(4)
        p_logo.paragraph_format.space_after = Pt(20)
        p_logo.add_run().add_picture(str(ICTU_LOGO), width=Cm(3.6))

    add_centered("ĐỒ ÁN TỐT NGHIỆP ĐẠI HỌC", 18, True, after=18)
    add_centered("ĐỀ TÀI:", 13, True, after=6)
    add_centered(
        "XÂY DỰNG HỆ THỐNG ĐẶT MÓN TRỰC TUYẾN VÀ QUẢN LÝ ĐƠN HÀNG\n"
        "CHO QUÁN CÀ PHÊ MỘC CAFÉ TRÊN NỀN TẢNG CLOUDFLARE WORKERS\n"
        "TÍCH HỢP TRỢ LÝ TƯ VẤN RAG",
        15,
        True,
        after=36,
    )

    info_rows = [
        ("Giảng viên hướng dẫn:", "[BỔ SUNG HỌC HÀM, HỌC VỊ, HỌ TÊN GVHD]"),
        ("Sinh viên thực hiện:", "[BỔ SUNG HỌ VÀ TÊN SINH VIÊN]"),
        ("Lớp:", "[BỔ SUNG LỚP, VD: CNTT K22E]"),
        ("Mã sinh viên:", "[BỔ SUNG MSSV]"),
    ]
    if is_sub_cover:
        info_rows.append(("Ngành đào tạo:", "[BỔ SUNG NGÀNH, VD: Công nghệ thông tin]"))

    tbl = doc.add_table(rows=len(info_rows), cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders_none(tbl)
    for idx, (label, val) in enumerate(info_rows):
        c0, c1 = tbl.cell(idx, 0), tbl.cell(idx, 1)
        c0.width, c1.width = Cm(5.4), Cm(9.2)
        p0, p1 = c0.paragraphs[0], c1.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(6)
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(6)
        r0 = p0.add_run(label + " ")
        set_run_font(r0, 13, True)
        r1 = p1.add_run(val)
        set_run_font(r1, 13, True)

    add_centered("Thái Nguyên, năm 2026", 13, True, before=72 if not is_sub_cover else 54, after=0)


def add_figure_image(doc, img_path: Path, max_width_cm: float = 14.8, max_height_cm: float = 15.0):
    with Image.open(img_path) as im:
        w_px, h_px = im.size
    ratio = h_px / max(w_px, 1)
    width_cm = max_width_cm
    if width_cm * ratio > max_height_cm:
        width_cm = max_height_cm / ratio
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(img_path), width=Cm(width_cm))


def add_non_toc_heading(doc, text: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(12)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, 16, bold=True)
    return p


def main():
    prepare_all_figures()
    raw_text = SOURCE.read_text(encoding="utf-8")

    start_marker = "## LỜI CAM ĐOAN"
    if start_marker not in raw_text:
        raise ValueError("Không tìm thấy mục LỜI CAM ĐOAN trong tệp Markdown.")
    body_text = raw_text[raw_text.index(start_marker):]

    doc = Document()
    configure_page_margins(doc.sections[0])
    add_cover_border(doc.sections[0])

    # Base ICTU styles
    set_style_font(doc.styles["Normal"], 13)
    doc.styles["Normal"].paragraph_format.line_spacing = 1.5
    doc.styles["Normal"].paragraph_format.space_before = Pt(3)
    doc.styles["Normal"].paragraph_format.space_after = Pt(6)
    doc.styles["Normal"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    set_style_font(doc.styles["Heading 1"], 16, bold=True)
    doc.styles["Heading 1"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.styles["Heading 1"].paragraph_format.space_before = Pt(6)
    doc.styles["Heading 1"].paragraph_format.space_after = Pt(12)
    doc.styles["Heading 1"].paragraph_format.keep_with_next = True

    set_style_font(doc.styles["Heading 2"], 14, bold=True)
    doc.styles["Heading 2"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    doc.styles["Heading 2"].paragraph_format.space_before = Pt(12)
    doc.styles["Heading 2"].paragraph_format.space_after = Pt(6)
    doc.styles["Heading 2"].paragraph_format.keep_with_next = True

    set_style_font(doc.styles["Heading 3"], 13, bold=True, italic=True)
    doc.styles["Heading 3"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    doc.styles["Heading 3"].paragraph_format.space_before = Pt(8)
    doc.styles["Heading 3"].paragraph_format.space_after = Pt(4)
    doc.styles["Heading 3"].paragraph_format.keep_with_next = True

    set_style_font(doc.styles["List Bullet"], 13)
    set_style_font(doc.styles["List Number"], 13)

    # Section 1: Cover & Sub-cover (border ONLY here, no page numbers)
    add_cover_page(doc, is_sub_cover=False)
    doc.add_page_break()
    add_cover_page(doc, is_sub_cover=True)

    # Section 2: Front matter (NO border, Roman numerals i, ii, iii...)
    sec_front = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_page_margins(sec_front)
    remove_page_border(sec_front)
    set_page_numbering(sec_front, "lowerRoman", start=1)

    mermaid_map = {
        0: FIGURES / "usecase-ictu.png",
        1: FIGURES / "architecture-ictu.png",
        2: FIGURES / "erd-ictu.png",
        3: FIGURES / "sequence-order-ictu.png",
        4: FIGURES / "rag-flow-ictu.png",
    }
    mermaid_idx = 0
    in_mermaid = False
    in_div_right = False
    in_toc_section = False
    in_list_section = False
    table_rows = []
    main_section_started = False
    first_heading_in_front = True

    def flush_table():
        nonlocal table_rows
        if table_rows:
            add_table(doc, table_rows)
            table_rows = []

    for raw_line in body_text.splitlines():
        line = raw_line.rstrip()
        stripped = line.strip()

        if stripped.startswith("```mermaid"):
            flush_table()
            in_mermaid = True
            continue
        if in_mermaid:
            if stripped == "```":
                in_mermaid = False
                fig_path = mermaid_map.get(mermaid_idx)
                mermaid_idx += 1
                if fig_path and fig_path.is_file():
                    add_figure_image(doc, fig_path, max_width_cm=15.0, max_height_cm=13.5)
            continue

        if stripped.startswith("<!--") and stripped.endswith("-->"):
            continue
        if stripped == '<div align="right">':
            flush_table()
            in_div_right = True
            continue
        if stripped == "</div>":
            in_div_right = False
            continue
        if stripped in ("---", "<br>", "<br><br>", "<br><br><br>"):
            flush_table()
            if stripped.startswith("<br"):
                p_sp = doc.add_paragraph()
                p_sp.paragraph_format.space_before = Pt(0)
                p_sp.paragraph_format.space_after = Pt(6)
            continue

        if in_toc_section:
            if stripped.startswith("## ") or stripped.startswith("# "):
                in_toc_section = False
            else:
                continue

        if stripped.startswith("|") and stripped.endswith("|"):
            table_rows.append([c.strip() for c in stripped.strip("|").split("|")])
            continue
        flush_table()

        if not stripped:
            continue

        # Switch to Section 3 (NO border, Arabic page numbering 1, 2, 3...)
        if stripped == "# PHẦN MỞ ĐẦU" and not main_section_started:
            main_section_started = True
            in_list_section = False
            sec_main = doc.add_section(WD_SECTION.NEW_PAGE)
            configure_page_margins(sec_main)
            remove_page_border(sec_main)
            set_page_numbering(sec_main, "decimal", start=1)
            h = doc.add_heading("PHẦN MỞ ĐẦU", level=1)
            h.alignment = WD_ALIGN_PARAGRAPH.CENTER
            continue

        # Front-matter headings
        if not main_section_started and stripped.startswith("## "):
            title = stripped[3:].strip()
            if not first_heading_in_front:
                doc.add_page_break()
            first_heading_in_front = False
            in_list_section = title in ("DANH SÁCH BẢNG", "DANH SÁCH HÌNH VẼ")
            if title == "MỤC LỤC":
                add_non_toc_heading(doc, title)
                in_toc_section = True
                p_toc = doc.add_paragraph()
                add_field(p_toc, 'TOC \\o "1-3" \\h \\z \\u')
                p_note = doc.add_paragraph()
                p_note.alignment = WD_ALIGN_PARAGRAPH.LEFT
                r_note = p_note.add_run(
                    "(Khi mở bằng Microsoft Word, bấm Yes để cập nhật trường hoặc nhấp phải → Update Field → Update entire table.)"
                )
                set_run_font(r_note, 11, italic=True)
            else:
                h = doc.add_heading(title, level=1)
                h.alignment = WD_ALIGN_PARAGRAPH.CENTER
            continue

        # Main chapter headings
        if stripped.startswith("# "):
            in_list_section = False
            doc.add_page_break()
            h = doc.add_heading(stripped[2:].strip(), level=1)
            h.alignment = WD_ALIGN_PARAGRAPH.CENTER
            continue

        if stripped.startswith("## "):
            doc.add_heading(stripped[3:].strip(), level=2)
            continue

        if stripped.startswith("### "):
            doc.add_heading(stripped[4:].strip(), level=3)
            continue

        # Images
        img_match = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", stripped)
        if img_match:
            img_path = (DOCS / img_match.group(2)).resolve()
            if img_path.is_file():
                add_figure_image(doc, img_path, max_width_cm=13.5, max_height_cm=14.5)
            continue

        # Table captions
        if re.match(r"^Bảng\s+\d+\.\d+:", stripped):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            add_formatted_runs(p, stripped, size=12, base_bold=True)
            continue

        # Figure captions
        if re.match(r"^\*Hình\s+\d+\.\d+:.*\*$", stripped):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(10)
            add_formatted_runs(p, stripped[1:-1], size=12, base_italic=True)
            continue

        # Dotted review lines
        if re.fullmatch(r"\.{10,}", stripped):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_after = Pt(6)
            r = p.add_run("." * 92)
            set_run_font(r, 13)
            continue

        # Lists
        if stripped.startswith("- "):
            if in_list_section:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.first_line_indent = Cm(0)
                p.paragraph_format.space_after = Pt(4)
                add_formatted_runs(p, stripped[2:].strip(), size=13)
            else:
                p = doc.add_paragraph(style="List Bullet")
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.line_spacing = 1.4
                p.paragraph_format.space_after = Pt(4)
                add_formatted_runs(p, stripped[2:].strip(), size=13)
            continue

        if re.match(r"^\d+\.\s+", stripped):
            p = doc.add_paragraph(style="List Number")
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.4
            p.paragraph_format.space_after = Pt(4)
            add_formatted_runs(p, re.sub(r"^\d+\.\s+", "", stripped), size=13)
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        if in_div_right:
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_after = Pt(4)
        else:
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            if not stripped.startswith("[") and not stripped.startswith("**Đánh giá") and not stripped.startswith("**Điểm"):
                p.paragraph_format.first_line_indent = Cm(1.0)
        add_formatted_runs(p, stripped.replace("&nbsp;", " "), size=13)

    flush_table()

    settings = doc.settings.element
    update_fields = OxmlElement("w:updateFields")
    update_fields.set(qn("w:val"), "true")
    settings.append(update_fields)

    import sys
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else OUTPUT
    doc.save(out_path)
    print(f"Exported successfully: {out_path} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()

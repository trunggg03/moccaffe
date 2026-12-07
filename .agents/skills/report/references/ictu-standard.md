# Quy chuẩn trình bày Đồ án / Khóa luận tốt nghiệp ICTU

Tài liệu tham chiếu quy chuẩn trình bày báo cáo Đồ án tốt nghiệp / Khóa luận tốt nghiệp (ĐA/KLTN) của **Trường Đại học Công nghệ Thông tin và Truyền thông (ICTU – Đại học Thái Nguyên)**, tổng hợp theo bộ mẫu `Template_DA_KLTN_ICTU` và quy định hình thức chung của trường.

---

## 1. Quy định định dạng văn bản (Word / PDF in A4)

| Hạng mục | Quy chuẩn ICTU |
| :--- | :--- |
| **Khổ giấy** | A4 (210 × 297 mm), in một mặt |
| **Font chữ** | **Times New Roman** (bảng mã Unicode) |
| **Cỡ chữ nội dung** | **13 pt** (hoặc 14 pt tùy yêu cầu khoa; chuẩn phổ biến là 13 pt) |
| **Giãn dòng** | `1.3 lines` đến `1.5 lines` |
| **Khoảng cách đoạn** | `Before`: 3–6 pt, `After`: 3–6 pt; thụt đầu dòng 1.0–1.27 cm |
| **Căn lề đoạn văn** | Căn đều hai bên (*Justify*) |
| **Lề trang** | Trên `2.5 cm`, Dưới `2.5 cm`, **Trái `3.0–3.5 cm`** (đóng gáy), Phải `2.0 cm` |
| **Tiêu đề chương** | In hoa, đậm, **16–18 pt**, căn giữa; mỗi chương bắt đầu ở **trang mới** (Page Break) |
| **Tiêu đề mục cấp 1** (`1.1`) | Đậm, **14–16 pt** |
| **Tiêu đề mục cấp 2** (`1.1.1`) | Đậm hoặc đậm nghiêng, **13–14 pt** |
| **Đánh số mục** | Số Ả-rập (`1.1`, `1.1.1`), tối đa 3–4 cấp; không dùng số La Mã cho mục chính |
| **Đánh số trang** | Phần đầu (Lời cam đoan, Mục lục, Danh mục...) dùng La Mã thường (`i, ii, iii...`); nội dung chính từ Phần mở đầu / Chương 1 dùng số Ả-rập (`1, 2, 3...`) |

---

## 2. Thứ tự 15 phần chuẩn trong báo cáo ICTU

Theo `Main_DA_KLTN_ICTU.tex`:

1. **Bìa chính** (ĐẠI HỌC THÁI NGUYÊN / TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG, tên đề tài, họ tên sinh viên, MSSV, lớp, ngành/chuyên ngành, GVHD, địa điểm & năm — Thái Nguyên, 20XX)
2. **Bìa phụ** (nội dung tương tự bìa chính, in giấy trắng A4)
3. **Lời cam đoan** (cam kết đề tài do sinh viên tự thực hiện, trích dẫn trung thực, không sao chép)
4. **Lời cảm ơn** (cảm ơn Ban Giám hiệu, Khoa, Bộ môn, giảng viên hướng dẫn và gia đình/bạn bè)
5. **Danh mục từ viết tắt** (sắp xếp theo thứ tự bảng chữ cái A–Z: Từ viết tắt | Tiếng Anh | Nghĩa tiếng Việt)
6. **Mục lục**
7. **Danh sách bảng**
8. **Danh sách hình vẽ**
9. **Phần mở đầu**
10. **Chương 1 – Cơ sở lý thuyết**
11. **Chương 2 – Khảo sát và phân tích hệ thống**
12. **Chương 3 – Thiết kế hệ thống** *(có thể bổ sung **Chương 4 – Cài đặt và thử nghiệm** nếu đề tài xây dựng sản phẩm phần mềm hoàn chỉnh)*
13. **Kết luận và kiến nghị**
14. **Tài liệu tham khảo**
15. **Nhận xét của giáo viên hướng dẫn** *(và Phụ lục nếu có)*

---

## 3. Nội dung chi tiết từng phần chính

### Phần mở đầu
- **Lý do chọn đề tài:** Nêu bài toán thực tế, nhu cầu và tính cấp thiết.
- **Mục tiêu nghiên cứu:** Tách rõ *mục tiêu tổng quát* và *các mục tiêu cụ thể* (đo lường được).
- **Đối tượng và phạm vi nghiên cứu:** Nêu rõ hệ thống/nhóm người dùng mục tiêu, các chức năng nằm trong phạm vi và những phần nằm ngoài phạm vi.
- **Phương pháp nghiên cứu:** Khảo sát tài liệu, phân tích thiết kế hướng đối tượng/hệ thống, cài đặt thực nghiệm, kiểm thử đơn vị/tích hợp.
- **Cấu trúc của báo cáo:** Tóm tắt nội dung từng chương trong 1–2 câu.

### Chương 1 – Cơ sở lý thuyết
- Tổng quan đề tài và bối cảnh ứng dụng.
- Cơ sở lý thuyết, công nghệ, nền tảng, framework, cơ sở dữ liệu, giao thức tích hợp được sử dụng trong dự án.
- Các công trình / hệ thống liên quan: phân tích ưu điểm, nhược điểm và bài học kế thừa.
- Định hướng giải quyết của đề tài.

### Chương 2 – Khảo sát và phân tích hệ thống
- Khảo sát hiện trạng quy trình nghiệp vụ thực tế.
- Phân tích yêu cầu:
  - **Yêu cầu chức năng** (theo từng tác nhân: Khách hàng, Quản trị viên, Hệ thống ngoài...).
  - **Yêu cầu phi chức năng** (hiệu năng, bảo mật, khả năng sử dụng, tương thích thiết bị, khả năng bảo trì).
  - **Ràng buộc hệ thống** (môi trường chạy, giới hạn cấu hình, thanh toán/vận chuyển...).
- Mô hình hóa yêu cầu: Sơ đồ Use Case tổng quát & đặc tả các Use Case chính, quy trình nghiệp vụ.
- Phương pháp thực hiện, công cụ và kế hoạch thực hiện.

### Chương 3 – Thiết kế hệ thống
- **Thiết kế tổng thể:** Kiến trúc hệ thống, luồng giao tiếp giữa các thành phần, cấu trúc mã nguồn.
- **Thiết kế dữ liệu:** Sơ đồ thực thể liên kết (ERD), mô tả chi tiết từng bảng dữ liệu (tên cột, kiểu dữ liệu, khóa chính/ngoại, ràng buộc).
- **Thiết kế chức năng:** Sơ đồ tuần tự (Sequence) hoặc hoạt động (Activity) cho các luồng nghiệp vụ trọng tâm; bảng đặc tả API endpoint (phương thức, đường dẫn, đầu vào/đầu ra, xác thực).
- **Thiết kế giao diện / mô hình thực nghiệm:** Bố cục các màn hình chính, nguyên tắc UX/UI, ảnh minh họa và giải thích luồng thao tác.

### Chương 4 – Cài đặt và thử nghiệm *(khi tách riêng khỏi Chương 3)*
- Môi trường phát triển, triển khai và cấu hình biến môi trường (che toàn bộ secret).
- Trình bày kết quả cài đặt các chức năng chính kèm ảnh chụp thực tế.
- Kế hoạch, kịch bản và kết quả kiểm thử (typecheck, unit test, test chức năng — chỉ ghi đúng những gì đã chạy và xác minh).
- Đánh giá kết quả thực nghiệm.

### Kết luận và kiến nghị
Bắt buộc đủ 3 nội dung:
1. **Kết quả đạt được:** Đối chiếu trực tiếp với từng mục tiêu đã đặt ra ở Phần mở đầu.
2. **Hạn chế:** Nêu trung thực các giới hạn kỹ thuật, lỗi còn tồn tại hoặc phạm vi chưa kịp kiểm chứng thực tế.
3. **Hướng phát triển:** Đề xuất nâng cấp khả thi, cụ thể gắn với kiến trúc hiện tại.

---

## 4. Quy chuẩn Hình ảnh, Bảng biểu, Công thức & LaTeX ICTU

- **Hình ảnh & sơ đồ:**
  - Định dạng khuyến nghị: `PNG`, `JPG`, `EPS`; lưu trong `Figures/` (LaTeX) hoặc `docs/figures/` (Markdown/Word).
  - Căn giữa; **tên hình đặt phía dưới hình** (VD: `Hình 3.1: Kiến trúc tổng thể hệ thống`).
  - Trong LaTeX dùng `\label{fig:...}` và tham chiếu bằng `\ref{fig:...}`.
- **Bảng biểu:**
  - **Tên bảng đặt phía trên bảng** (VD: `Bảng 2.1: Danh sách yêu cầu chức năng`).
  - Nhất quán số thứ tự theo chương, tên cột rõ ràng, có câu dẫn trước bảng.
  - Trong LaTeX dùng `\label{tab:...}` và `\ref{tab:...}`.
- **Công thức toán học:**
  - Dùng `$...$` cho công thức nội dòng; môi trường `equation`, `equation*`, `align` cho công thức riêng dòng.
- **LaTeX Template ICTU:**
  - Không sửa hoặc xóa `reportICTU.cls` và các file `*.sty` chuẩn của trường.
  - Nội dung bìa ở `bia/bia_chinh.tex`, `bia/bia_phu.tex`; chương ở `chuong/chuong1.tex`...; tài liệu tham khảo ở `Tai_lieu_tham_khao/tai_lieu.bib`.
  - Biên dịch duy nhất từ `Main_DA_KLTN_ICTU.tex` bằng **XeLaTeX** (2–3 lần để cập nhật mục lục và tham chiếu chéo).

---

## 5. Quy chuẩn kỹ thuật khi xuất Word (`.docx`) bằng `python-docx`

Tránh các lỗi định dạng phổ biến khi tự động xuất `.docx`:

1. **Khung viền bìa (`<w:pgBorders>`) chỉ nằm ở Section bìa:**
   - Trong `python-docx`, `doc.add_section(WD_SECTION.NEW_PAGE)` tự sao chép toàn bộ `<w:sectPr>` (kể cả `<w:pgBorders>`) từ section trước.
   - Bắt buộc gọi hàm xóa `<w:pgBorders>` ngay sau khi tạo Section phần đầu hành chính (`lowerRoman`) và Section nội dung chính (`decimal`).
2. **Bìa chính & Bìa phụ theo mẫu `bia_chinh.tex` ICTU:**
   - Bắt buộc chèn logo trường (`logo_ictu.jpg` / `.png`, rộng khoảng `3,6 cm`, căn giữa).
   - Bảng thông tin 2 cột **không viền** (`tblBorders = none`), nhãn căn phải / giá trị căn trái; căn chỉnh khoảng cách dọc vừa khít 1 trang A4 mỗi bìa.
3. **Mục lục tự động (TOC):**
   - Dùng style đoạn riêng (không phải `Heading 1`) cho tiêu đề `MỤC LỤC` để Word TOC không tự liệt kê lại "MỤC LỤC".
   - Bật `<w:updateFields w:val="true"/>` trong `doc.settings.element`.
4. **Bảng biểu & Hình ảnh:**
   - Bảng đặt chiều rộng `15,5 cm` (`8788 dxa` cho A4 lề `3,5 cm` / `2,0 cm`), có `<w:tblHeader/>` trên hàng tiêu đề và `<w:cantSplit/>` trên mọi hàng.
   - Ảnh minh họa khống chế cả `max_width` và `max_height`, bật `keep_with_next = True` để không tách khỏi chú thích hình bên dưới.
   - Sơ đồ tự vẽ bằng script phải kiểm tra đủ dấu tiếng Việt và khớp tên loại báo cáo (không dùng lại ảnh ghi "Mini Project").

---

## 6. Checklist kiểm tra trước khi nộp

- [ ] Bìa chính và bìa phụ có **logo ICTU chính thức**, khung viền đôi chỉ nằm trên 2 trang bìa, vừa khít 1 trang/bìa, đầy đủ thông tin (hoặc đánh dấu `[BỔ SUNG ...]`).
- [ ] Các trang nội dung (từ Lời cam đoan đến hết) **không có khung viền trang**; đánh số trang La Mã (`i, ii, iii...`) cho phần đầu và Ả-rập (`1, 2, 3...`) từ Phần mở đầu.
- [ ] Phần mở đầu đủ 5 mục: lý do, mục tiêu, đối tượng & phạm vi, phương pháp, cấu trúc.
- [ ] Cấu trúc chương đúng chuẩn ICTU; mỗi chương bắt đầu trên trang mới.
- [ ] Mọi mô tả kỹ thuật khớp 100% với mã nguồn; không bịa số liệu hay trạng thái deploy.
- [ ] Tất cả hình có tên ở **dưới**, tất cả bảng có tên ở **trên**, đánh số theo chương và được dẫn chiếu trong văn bản; mọi sơ đồ có đủ dấu tiếng Việt và đúng tên đề tài.
- [ ] Từ viết tắt được giải nghĩa lần đầu và gom đủ trong *Danh mục từ viết tắt*.
- [ ] Tài liệu tham khảo trích dẫn nhất quán, không có mục thừa hoặc thiếu nguồn.
- [ ] Kết luận tách rõ 3 phần: *Kết quả đạt được*, *Hạn chế*, *Hướng phát triển*.
- [ ] Không lộ secret, token, mật khẩu hoặc dữ liệu nhạy cảm trong văn bản và ảnh chụp.
- [ ] Mục lục, danh mục hình/bảng và số trang đã được cập nhật ở bản xuất cuối; đã chạy script kiểm tra XML nếu xuất `.docx`.

# BÁO CÁO TÓM TẮT YÊU CẦU MẪU ĐỒ ÁN ICTU

## 1. Mục đích tài liệu

Tài liệu này tóm lược nội dung từ bộ tài liệu mẫu Đồ án tốt nghiệp/Khóa luận tốt nghiệp (ĐA/KLTN) của Trường Đại học Công nghệ Thông tin và Truyền thông (ICTU). Tài liệu được tổng hợp để hỗ trợ chuẩn bị, trình bày và biên dịch báo cáo đồ án trong thư mục `ictu/`.

Nguồn đối chiếu gồm:

- `Hướng dẫn sử dụng mẫu ĐA/KLTN ICTU.pdf`;
- `Template_DA_KLTN_ICTU/Main_DA_KLTN_ICTU.tex`;
- các file trong `Template_DA_KLTN_ICTU/chuong/`;
- `reportICTU.cls`;
- file cơ sở trích dẫn `Tai_lieu_tham_khao/tai_lieu.bib`.

## 2. Tóm tắt mẫu ICTU

Bộ mẫu được thiết kế để soạn thảo bằng LaTeX. Nội dung chính nằm trong thư mục `chuong/`; thông tin bìa nằm trong thư mục `bia/`; hình ảnh nằm trong `Figures/`; và dữ liệu trích dẫn nằm trong `Tai_lieu_tham_khao/tai_lieu.bib`.

Các file định dạng `reportICTU.cls` cùng các file `*.sty` là phần cấu hình bắt buộc. Không chỉnh sửa hoặc xóa chúng trừ khi được hướng dẫn chính thức.

### 2.1. Môi trường soạn thảo được khuyến nghị

- **Overleaf:** thuận tiện cho cộng tác và lưu trữ trực tuyến; cấu hình trình biên dịch là XeLaTeX.
- **Máy tính cá nhân:** TeXstudio để soạn thảo và MiKTeX để biên dịch/gọi gói LaTeX trên Windows.
- Chỉ biên dịch từ `Main_DA_KLTN_ICTU.tex`. Mẫu khuyến nghị biên dịch 2–3 lần để cập nhật mục lục, danh mục hình/bảng và liên kết tham chiếu.

## 3. Cấu trúc báo cáo bắt buộc

Theo `Main_DA_KLTN_ICTU.tex`, báo cáo có thứ tự:

1. Bìa chính;
2. Bìa phụ;
3. Lời cam đoan;
4. Lời cảm ơn;
5. Danh mục từ viết tắt;
6. Mục lục;
7. Danh sách bảng;
8. Danh sách hình vẽ;
9. Phần mở đầu;
10. Cơ sở lý thuyết;
11. Khảo sát và phân tích hệ thống;
12. Thiết kế hệ thống;
13. Kết luận và kiến nghị;
14. Tài liệu tham khảo;
15. Nhận xét của giáo viên hướng dẫn.

### 3.1. Phần mở đầu

Phần mở đầu cần trình bày:

- lý do chọn đề tài;
- mục tiêu nghiên cứu, gồm mục tiêu tổng quát và mục tiêu cụ thể;
- đối tượng và phạm vi nghiên cứu;
- phương pháp nghiên cứu;
- cấu trúc tổng quát của báo cáo.

### 3.2. Chương 1 – Cơ sở lý thuyết

Chương này gồm:

- tổng quan đề tài;
- cơ sở lý thuyết;
- các công trình hoặc hệ thống liên quan;
- định hướng giải quyết.

Nội dung nên thảo luận công nghệ, mô hình, thuật toán hoặc phương pháp nền tảng; đồng thời so sánh ưu, nhược điểm và bài học có thể kế thừa từ các công trình liên quan.

### 3.3. Chương 2 – Khảo sát và phân tích hệ thống

Chương này gồm:

- khảo sát hiện trạng;
- phân tích yêu cầu;
- phương pháp thực hiện;
- kế hoạch thực hiện.

Cần mô tả yêu cầu chức năng, yêu cầu phi chức năng, ràng buộc, quy trình nghiệp vụ, công cụ, dữ liệu, giai đoạn triển khai và kết quả dự kiến.

### 3.4. Chương 3 – Thiết kế hệ thống

Chương này gồm:

- thiết kế tổng thể;
- thiết kế dữ liệu;
- thiết kế chức năng;
- thiết kế giao diện hoặc mô hình thực nghiệm.

Cần có kiến trúc, mô hình dữ liệu, luồng xử lý, use case hoặc sơ đồ khác khi phù hợp, và mô tả giao diện hoặc kịch bản vận hành.

### 3.5. Kết luận và kiến nghị

Phần kết luận có ba nội dung tối thiểu:

- kết quả đạt được so với mục tiêu;
- hạn chế;
- hướng phát triển.

## 4. Quy định trình bày trong mẫu

### 4.1. Hình ảnh và sơ đồ

- Định dạng được khuyến nghị: PNG, JPG hoặc EPS.
- Đặt tệp trong thư mục `Figures/`.
- Chú thích hình nằm phía dưới hình.
- Dùng nhãn `\label{...}` để tham chiếu bằng `\ref{...}`.

### 4.2. Bảng biểu

- Chú thích bảng nằm phía trên bảng.
- Mỗi bảng phải có tiêu đề và nhãn tham chiếu.
- Cần nhất quán số thứ tự, căn chỉnh và tên cột.

### 4.3. Công thức

Bộ mẫu đã tích hợp `amsmath`, `amssymb` và `amsfonts` nên có thể:

- viết công thức trong dòng bằng cặp `$...$`;
- viết công thức riêng dòng có đánh số bằng `equation`;
- viết công thức riêng dòng không đánh số bằng `equation*`;
- tạo hệ phương trình bằng `align`;
- trình bày phép biến đổi nhiều dòng bằng môi trường toán học phù hợp.

### 4.4. Danh sách và trích dẫn

- Có thể dùng `itemize` cho danh sách không đánh số.
- Có thể dùng `enumerate` cho danh sách có đánh số.
- Trích dẫn tài liệu bằng BibTeX trong file `tai_lieu.bib`.
- Tài liệu tham khảo phải được lập danh mục và trích dẫn nhất quán trong báo cáo.

## 5. Quy trình chỉnh sửa bộ mẫu

1. Mở `bia/bia_chinh.tex` và `bia/bia_phu.tex` để sửa tên đề tài, họ tên sinh viên, mã số sinh viên, giảng viên hướng dẫn và các thông tin bắt buộc.
2. Mở các file trong thư mục `chuong/` để thay thế nội dung mẫu.
3. Đặt hình vào `Figures/`, rồi chèn bằng `\includegraphics`.
4. Cập nhật cơ sở trích dẫn trong `Tai_lieu_tham_khao/tai_lieu.bib`.
5. Nếu bổ sung Chương 4, tạo `chuong/chuong4.tex` rồi khai báo `\input{chuong/chuong4}` trong `Main_DA_KLTN_ICTU.tex`.
6. Biên dịch bằng XeLaTeX và chạy lại ít nhất 2–3 lần để cập nhật mục lục.

## 6. Danh sách kiểm tra trước nộp

- [ ] Bìa chính và bìa phụ đã có đầy đủ thông tin sinh viên.
- [ ] Tên đề tài thống nhất trên bìa, nội dung và tệp nộp.
- [ ] Phần mở đầu nêu rõ mục tiêu, phạm vi và phương pháp.
- [ ] Ba chương chính có cấu trúc theo mẫu ICTU.
- [ ] Hình và bảng có tên, nhãn, số thứ tự và được trích dẫn trong văn bản.
- [ ] Danh mục hình và danh mục bảng đầy đủ.
- [ ] Từ viết tắt được định nghĩa ngay lần xuất hiện đầu tiên hoặc trong danh mục.
- [ ] Tài liệu tham khảo có trích dẫn trong nội dung và được liệt kê BibTeX.
- [ ] Kết luận phân biệt kết quả đã đạt, hạn chế và hướng phát triển.
- [ ] Nhận xét của giáo viên hướng dẫn đã được bổ sung nếu áp dụng.
- [ ] Tệp PDF được tạo từ `Main_DA_KLTN_ICTU.tex`, không từ file chương riêng.
- [ ] Mục lục, danh mục hình/bảng và số trang đã được cập nhật sau lần biên dịch cuối.


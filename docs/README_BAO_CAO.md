# Hướng dẫn hoàn thiện và tái tạo báo cáo

## Tệp bàn giao

- `BAO_CAO_TOM_TAT_ICTU.md`: tóm tắt yêu cầu, cấu trúc và quy trình trình bày theo mẫu ICTU.
- `BAO_CAO_DO_AN.md`: nội dung báo cáo gồm đúng 07 phần chính và phụ lục.
- `BAO_CAO_DO_AN.docx`: bản Word khổ A4, có bìa, header/footer, mục lục tự động, bảng và ảnh.
- `scripts/generate_report.py`: tạo lại Word và các ảnh minh họa từ ảnh giao diện local.
- `figures/`: ảnh giao diện được crop để đưa vào Word, sơ đồ kiến trúc và sơ đồ quy trình deploy.
- `PHAN_TICH_HE_THONG.md`, `DIEU_CHINH_BAO_CAO.md`: tài liệu đối chiếu mã nguồn.

## Điền thông tin trước khi nộp

1. Mở `BAO_CAO_DO_AN.md`, thay các trường `[BỔ SUNG ...]` bằng thông tin trường, học phần, giảng viên, địa điểm, tên/MSSV.
2. Sửa bảng phân công và tỷ lệ đóng góp theo thành viên thật; bảng hiện tại là mẫu dự kiến.
3. Điền lịch thực tế nếu cần. Các ngày trong kế hoạch là khoảng thời gian tham khảo, không phải nhật ký đã hoàn thành.
4. Chạy lại typecheck/test và chỉ cập nhật kết quả theo lần chạy cuối.
5. Không thay trạng thái “chưa xác minh” nếu chưa có log, ảnh hoặc kết quả test làm bằng chứng. Không khẳng định production đã deploy dựa trên ảnh local.

## Tạo lại tệp Word

Yêu cầu Python, `python-docx` và Pillow. Từ thư mục gốc project chạy:

```powershell
python docs/scripts/generate_report.py
```

Sau khi mở `docs/BAO_CAO_DO_AN.docx` bằng Microsoft Word, nhấp phải mục lục và chọn **Update Field** → **Update entire table** để tính số trang. Báo cáo dùng Word field nên số trang/TOC chỉ được cập nhật đầy đủ trong Word hoặc ứng dụng tương thích.

Ảnh giao diện là ảnh chụp local; sơ đồ kiến trúc và quy trình deploy là ảnh minh họa được tạo cho báo cáo, không phải ảnh Dashboard Cloudflare. Nếu có deployment thật, có thể thay bằng ảnh chụp tài khoản được phép truy cập; cần che email, ID nhạy cảm, token, URL ingest và mọi secret.

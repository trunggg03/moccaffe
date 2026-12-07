<!--
HƯỚNG DẪN ĐỊNH DẠNG CHUẨN ICTU KHI CHUYỂN SANG WORD / PDF:
- Khổ giấy: A4 (210 x 297 mm), in một mặt.
- Font chữ: Times New Roman (Unicode), cỡ chữ nội dung 13pt, giãn dòng 1.3–1.5 lines, căn đều hai bên (Justify).
- Lề trang: Trên 2.5cm, Dưới 2.5cm, Trái 3.5cm (đóng gáy), Phải 2.0cm.
- Đánh số trang: Phần đầu (Lời cam đoan -> Danh sách hình vẽ) dùng La Mã thường (i, ii, iii...); từ Phần mở đầu trở đi dùng số Ả-rập (1, 2, 3...).
- Mỗi chương bắt đầu ở một trang mới (Page Break).
- Tên Bảng đặt phía trên bảng; tên Hình đặt phía dưới hình.
-->

---

<div align="center">

**ĐẠI HỌC THÁI NGUYÊN**  
**TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG**

<br>

**KHOA CÔNG NGHỆ THÔNG TIN**  
_(Hoặc `[BỔ SUNG TÊN KHOA / BỘ MÔN]`)_

<br><br>

# ĐỒ ÁN TỐT NGHIỆP ĐẠI HỌC

<br>

## ĐỀ TÀI:

## XÂY DỰNG HỆ THỐNG ĐẶT MÓN TRỰC TUYẾN VÀ QUẢN LÝ ĐƠN HÀNG CHO QUÁN CÀ PHÊ MỘC CAFÉ TRÊN NỀN TẢNG CLOUDFLARE WORKERS TÍCH HỢP TRỢ LÝ TƯ VẤN RAG

<br><br>

|                           |                                            |
| :------------------------ | :----------------------------------------- |
| **Sinh viên thực hiện:**  | `[BỔ SUNG HỌ VÀ TÊN SINH VIÊN]`            |
| **Mã số sinh viên:**      | `[BỔ SUNG MSSV]`                           |
| **Lớp:**                  | `[BỔ SUNG LỚP, VD: CNTT K22E]`             |
| **Ngành đào tạo:**        | `[BỔ SUNG NGÀNH, VD: Công nghệ thông tin]` |
| **Giảng viên hướng dẫn:** | `[BỔ SUNG HỌC HÀM, HỌC VỊ, HỌ TÊN GVHD]`   |

<br><br>

**THÁI NGUYÊN, NĂM 2026**

</div>

---

<!-- NGẮT TRANG: BÌA PHỤ -->

<div align="center">

**ĐẠI HỌC THÁI NGUYÊN**  
**TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG**

<br>

**KHOA `[BỔ SUNG TÊN KHOA]`**

<br><br>

# ĐỒ ÁN TỐT NGHIỆP ĐẠI HỌC

<br>

## ĐỀ TÀI:

## XÂY DỰNG HỆ THỐNG ĐẶT MÓN TRỰC TUYẾN VÀ QUẢN LÝ ĐƠN HÀNG CHO QUÁN CÀ PHÊ MỘC CAFÉ TRÊN NỀN TẢNG CLOUDFLARE WORKERS TÍCH HỢP TRỢ LÝ TƯ VẤN RAG

<br><br>

|                           |                                          |
| :------------------------ | :--------------------------------------- |
| **Sinh viên thực hiện:**  | `[BỔ SUNG HỌ VÀ TÊN SINH VIÊN]`          |
| **Mã số sinh viên:**      | `[BỔ SUNG MSSV]`                         |
| **Lớp:**                  | `[BỔ SUNG LỚP]`                          |
| **Khóa:**                 | `[BỔ SUNG KHÓA]`                         |
| **Giảng viên hướng dẫn:** | `[BỔ SUNG HỌC HÀM, HỌC VỊ, HỌ TÊN GVHD]` |

<br><br>

**THÁI NGUYÊN, NĂM 2026**

</div>

---

<!-- NGẮT TRANG -->

## LỜI CAM ĐOAN

Em xin cam đoan rằng đồ án tốt nghiệp với đề tài **"Xây dựng hệ thống đặt món trực tuyến và quản lý đơn hàng cho quán cà phê Mộc Café trên nền tảng Cloudflare Workers tích hợp trợ lý tư vấn RAG"** là công trình nghiên cứu và thực hiện của bản thân em dưới sự hướng dẫn khoa học của `[BỔ SUNG HỌ TÊN GVHD]`.

Mọi nội dung trình bày, kết quả cài đặt, số liệu kiểm thử trong báo cáo đều được đối chiếu trung thực với mã nguồn thực tế của dự án; các phần chưa có điều kiện kiểm chứng trên môi trường vận hành thực tế đều được nêu rõ ràng. Các tài liệu, thư viện mã nguồn mở, hình ảnh tham khảo và công trình liên quan sử dụng trong đề tài đều được trích dẫn đầy đủ và đúng quy định.

Em xin hoàn toàn chịu trách nhiệm trước Hội đồng đánh giá và Nhà trường về tính trung thực của đồ án này.

<div align="right">

_Thái Nguyên, ngày `[...]` tháng `[...]` năm 2026_  
**Sinh viên thực hiện**  
_(Ký và ghi rõ họ tên)_

<br><br>

`[BỔ SUNG HỌ VÀ TÊN SINH VIÊN]`

</div>

---

<!-- NGẮT TRANG -->

## LỜI CẢM ƠN

Để hoàn thành đồ án tốt nghiệp đại học này, em xin gửi lời cảm ơn chân thành và sâu sắc nhất tới Ban Giám hiệu Trường Đại học Công nghệ Thông tin và Truyền thông – Đại học Thái Nguyên, cùng toàn thể quý thầy cô Khoa `[BỔ SUNG TÊN KHOA]` đã tận tình giảng dạy, truyền đạt kiến thức chuyên môn và tạo điều kiện thuận lợi cho em trong suốt thời gian học tập tại trường.

Em xin bày tỏ lòng biết ơn sâu sắc tới thầy/cô `[BỔ SUNG HỌ TÊN GVHD]` – giảng viên hướng dẫn đã định hướng đề tài, góp ý chi tiết về mặt kiến trúc kỹ thuật, phương pháp trình bày và luôn đồng hành hỗ trợ em trong quá trình thực hiện và hoàn thiện đồ án.

Em cũng xin gửi lời cảm ơn tới gia đình, bạn bè và các thành viên đã luôn động viên, chia sẻ và hỗ trợ em trong suốt quá trình học tập và hoàn thành báo cáo.

Do thời gian nghiên cứu và kinh nghiệm thực tế còn hạn chế, đồ án chắc chắn không tránh khỏi những thiếu sót nhất định. Em rất mong nhận được những ý kiến đóng góp quý báu từ quý thầy cô trong Hội đồng để đề tài được hoàn thiện hơn nữa.

Em xin chân thành cảm ơn!

<div align="right">

_Thái Nguyên, ngày `[...]` tháng `[...]` năm 2026_  
**Sinh viên thực hiện**

`[BỔ SUNG HỌ VÀ TÊN SINH VIÊN]`

</div>

---

<!-- NGẮT TRANG -->

## DANH MỤC CÁC TỪ VIẾT TẮT

Bảng 0.1: Danh mục các từ viết tắt sử dụng trong báo cáo

| Từ viết tắt  | Tiếng Anh                                              | Nghĩa tiếng Việt                                                         |
| :----------- | :----------------------------------------------------- | :----------------------------------------------------------------------- |
| API          | Application Programming Interface                      | Giao diện lập trình ứng dụng                                             |
| COD          | Cash On Delivery                                       | Thanh toán tiền mặt khi nhận hàng                                        |
| CSS          | Cascading Style Sheets                                 | Ngôn ngữ định kiểu trang web                                             |
| D1           | Cloudflare D1                                          | Cơ sở dữ liệu quan hệ SQLite không máy chủ của Cloudflare                |
| ERD          | Entity Relationship Diagram                            | Sơ đồ thực thể – liên kết                                                |
| FAQ          | Frequently Asked Questions                             | Câu hỏi thường gặp                                                       |
| GHN          | Giao Hàng Nhanh                                        | Đơn vị dịch vụ vận chuyển Giao Hàng Nhanh                                |
| HMAC         | Hash-based Message Authentication Code                 | Mã xác thực thông điệp dựa trên hàm băm                                  |
| HTML         | HyperText Markup Language                              | Ngôn ngữ đánh dấu siêu văn bản                                           |
| HTTP / HTTPS | HyperText Transfer Protocol (Secure)                   | Giao thức truyền tải siêu văn bản (bảo mật)                              |
| ICTU         | University of Information and Communication Technology | Trường Đại học Công nghệ Thông tin và Truyền thông – Đại học Thái Nguyên |
| IPN          | Instant Payment Notification                           | Thông báo kết quả thanh toán tức thời từ cổng thanh toán                 |
| JSON         | JavaScript Object Notation                             | Định dạng trao đổi dữ liệu JSON                                          |
| LLM          | Large Language Model                                   | Mô hình ngôn ngữ lớn                                                     |
| QR / VietQR  | Quick Response / Vietnam QR                            | Mã phản hồi nhanh / Chuẩn mã QR chuyển khoản liên ngân hàng Việt Nam     |
| R2           | Cloudflare R2                                          | Dịch vụ lưu trữ đối tượng (Object Storage) của Cloudflare                |
| RAG          | Retrieval-Augmented Generation                         | Sinh văn bản tăng cường truy xuất tri thức                               |
| REST         | Representational State Transfer                        | Kiến trúc thiết kế dịch vụ web theo tài nguyên                           |
| UI / UX      | User Interface / User Experience                       | Giao diện người dùng / Trải nghiệm người dùng                            |
| UUID         | Universally Unique Identifier                          | Mã định danh duy nhất toàn cục                                           |
| VND          | Vietnamese Dong                                        | Đồng Việt Nam                                                            |
| VNPay        | Vietnam Payment Solution                               | Cổng thanh toán trực tuyến VNPay                                         |

---

<!-- NGẮT TRANG -->

## MỤC LỤC

_(Khi xuất sang Word/LaTeX, cập nhật tự động số trang bằng Update Field / biên dịch XeLaTeX 2–3 lần)_

- LỜI CAM ĐOAN
- LỜI CẢM ƠN
- DANH MỤC CÁC TỪ VIẾT TẮT
- DANH SÁCH BẢNG
- DANH SÁCH HÌNH VẼ
- **PHẦN MỞ ĐẦU**
  - 1. Lý do chọn đề tài
  - 2. Mục tiêu nghiên cứu
  - 3. Đối tượng và phạm vi nghiên cứu
  - 4. Phương pháp nghiên cứu
  - 5. Cấu trúc của báo cáo
- **CHƯƠNG 1: CƠ SỞ LÝ THUYẾT**
  - 1.1. Tổng quan đề tài
  - 1.2. Cơ sở lý thuyết và công nghệ nền tảng
  - 1.3. Các hệ thống và giải pháp liên quan
  - 1.4. Định hướng giải quyết của đề tài
- **CHƯƠNG 2: KHẢO SÁT VÀ PHÂN TÍCH HỆ THỐNG**
  - 2.1. Khảo sát hiện trạng nghiệp vụ
  - 2.2. Phân tích yêu cầu hệ thống
  - 2.3. Mô hình hóa yêu cầu và quy trình nghiệp vụ
  - 2.4. Phương pháp và kế hoạch thực hiện
- **CHƯƠNG 3: THIẾT KẾ HỆ THỐNG**
  - 3.1. Thiết kế kiến trúc tổng thể
  - 3.2. Thiết kế cơ sở dữ liệu
  - 3.3. Thiết kế chức năng và giao diện lập trình (API)
  - 3.4. Thiết kế luồng xử lý trọng tâm
  - 3.5. Thiết kế giao diện người dùng (UI/UX)
- **CHƯƠNG 4: CÀI ĐẶT VÀ THỬ NGHIỆM**
  - 4.1. Môi trường phát triển và cấu hình hệ thống
  - 4.2. Tổ chức mã nguồn và cài đặt các phân hệ chính
  - 4.3. Kết quả kiểm thử tự động và đánh giá
- **KẾT LUẬN VÀ KIẾN NGHỊ**
  - 1. Kết quả đạt được
  - 2. Hạn chế của đề tài
  - 3. Hướng phát triển
- **TÀI LIỆU THAM KHẢO**
- **NHẬN XÉT CỦA GIÁO VIÊN HƯỚNG DẪN**

---

## DANH SÁCH BẢNG

- Bảng 0.1: Danh mục các từ viết tắt sử dụng trong báo cáo
- Bảng 1.1: So sánh một số hướng tiếp cận xây dựng website đặt món cho quán cà phê nhỏ
- Bảng 2.1: Danh sách yêu cầu chức năng của hệ thống Mộc Café
- Bảng 2.2: Yêu cầu phi chức năng và ràng buộc hệ thống
- Bảng 2.3: Kế hoạch thực hiện đề tài tham khảo
- Bảng 3.1: Cấu trúc bảng `products` trong cơ sở dữ liệu D1
- Bảng 3.2: Cấu trúc bảng `orders` trong cơ sở dữ liệu D1
- Bảng 3.3: Cấu trúc bảng `order_items` trong cơ sở dữ liệu D1
- Bảng 3.4: Danh mục các API công khai dành cho khách hàng và cổng thanh toán
- Bảng 3.5: Danh mục các API dành cho quản trị viên
- Bảng 4.1: Cấu hình tài nguyên Cloudflare trong tệp `wrangler.jsonc`
- Bảng 4.2: Các biến môi trường và bí mật cấu hình hệ thống
- Bảng 4.3: Kết quả chạy kiểm tra kiểu dữ liệu và kiểm thử đơn vị (Vitest)

---

## DANH SÁCH HÌNH VẼ

- Hình 2.1: Sơ đồ Use Case tổng quát hệ thống đặt món Mộc Café
- Hình 3.1: Kiến trúc tổng thể hệ thống Mộc Café trên nền tảng Cloudflare
- Hình 3.2: Sơ đồ thực thể – liên kết (ERD) cơ sở dữ liệu Mộc Café
- Hình 3.3: Sơ đồ tuần tự luồng đặt hàng, tính phí vận chuyển và thanh toán
- Hình 3.4: Sơ đồ luồng xử lý trợ lý tư vấn thực đơn theo kiến trúc RAG
- Hình 3.5: Giao diện trang đặt món dành cho khách hàng (bản chạy local trước cập nhật UI mới nhất)
- Hình 3.6: Giao diện màn hình đăng nhập khu vực quản trị viên (bản chạy local)

---

<!-- NGẮT TRANG: BẮT ĐẦU ĐÁNH SỐ TRANG Ả-RẬP (1, 2, 3...) -->

# PHẦN MỞ ĐẦU

## 1. Lý do chọn đề tài

Trong bối cảnh chuyển đổi số mạnh mẽ ở lĩnh vực ẩm thực và đồ uống (F&B), khách hàng có xu hướng xem thực đơn, hỏi thông tin món và đặt hàng trực tuyến ngay trên điện thoại di động trước khi ghé quán hoặc yêu cầu giao tận nơi. Đối với các quán cà phê quy mô vừa và nhỏ, việc phụ thuộc hoàn toàn vào các ứng dụng giao đồ ăn trung gian thường kéo theo mức chiết khấu cao trên mỗi đơn hàng và hạn chế quyền chủ động trong việc xây dựng thương hiệu cũng như chăm sóc khách hàng.

Tuy nhiên, tự xây dựng và duy trì một hệ thống đặt món theo mô hình máy chủ truyền thống lại đặt ra nhiều thách thức về chi phí vận hành hạ tầng, bảo mật thanh toán trực tuyến, kết nối đơn vị vận chuyển và nhân lực trực trả lời các câu hỏi lặp lại của khách hàng về giá món, giao hàng hay phương thức thanh toán. Sự phát triển của kiến trúc điện toán biên không máy chủ (_Serverless Edge Computing_) như Cloudflare Workers, kết hợp cơ sở dữ liệu phân tán D1, lưu trữ đối tượng R2 và mô hình ngôn ngữ lớn (LLM) tích hợp truy xuất tri thức (RAG), mở ra một hướng tiếp cận gọn nhẹ, tối ưu chi phí nhưng vẫn đáp ứng đầy đủ nghiệp vụ thương mại điện tử cơ bản.

Xuất phát từ nhu cầu thực tiễn đó, đề tài **"Xây dựng hệ thống đặt món trực tuyến và quản lý đơn hàng cho quán cà phê Mộc Café trên nền tảng Cloudflare Workers tích hợp trợ lý tư vấn RAG"** được lựa chọn nhằm thiết kế và cài đặt một ứng dụng web đặt món hoàn chỉnh, có khả năng vận hành thực tế, kiểm chứng an toàn dữ liệu và dễ dàng mở rộng.

## 2. Mục tiêu nghiên cứu

### 2.1. Mục tiêu tổng quát

Nghiên cứu nền tảng điện toán biên Cloudflare Workers cùng kỹ thuật RAG để phân tích, thiết kế và xây dựng hệ thống web đặt món trực tuyến và quản trị đơn hàng hoàn chỉnh cho quán cà phê Mộc Café.

### 2.2. Mục tiêu cụ thể

1. Xây dựng giao diện đặt món ưu tiên thiết bị di động (_mobile-first_) cho phép khách hàng xem thực đơn, lọc theo danh mục, quản lý giỏ hàng cục bộ và đặt món theo hai hình thức: đến lấy tại quán hoặc giao tận nơi.
2. Cài đặt lớp API nghiệp vụ bảo toàn tính toàn vẹn dữ liệu giá bán phía máy chủ, kiểm tra hợp lệ đầu vào chặt chẽ bằng Zod và lưu trữ đơn hàng đồng bộ trên Cloudflare D1 cùng ảnh sản phẩm trên Cloudflare R2.
3. Tích hợp ba phương thức thanh toán (tiền mặt khi nhận, chuyển khoản kèm mã VietQR, cổng thanh toán trực tuyến VNPay có xác minh chữ ký HMAC-SHA512) và dịch vụ vận chuyển Giao Hàng Nhanh (GHN) kèm chế độ giao hàng thủ công dự phòng.
4. Xây dựng trợ lý tư vấn khách hàng ứng dụng kiến trúc RAG (Cloudflare Workers AI + Vectorize kết hợp đọc thực đơn trực tiếp từ D1) có chính sách kiểm soát an toàn, không suy diễn thông tin chưa xác thực.
5. Xây dựng trang quản trị đơn hàng bảo vệ bằng token xác thực và kiểm chứng chất lượng các mô-đun cốt lõi bằng bộ kiểm thử tự động.

## 3. Đối tượng và phạm vi nghiên cứu

- **Đối tượng nghiên cứu:** Quy trình đặt món trực tuyến, thanh toán, vận chuyển, quản lý đơn hàng và tư vấn thực đơn tự động cho mô hình quán cà phê vừa và nhỏ; nền tảng Cloudflare Workers, Hono, D1, R2, Workers AI và Vectorize.
- **Phạm vi thực hiện:**
  - Giao diện khách hàng (`/`) và giao diện quản trị (`/admin.html`) sử dụng HTML, CSS, JavaScript tĩnh phục vụ qua Workers Assets.
  - Hệ thống API hợp nhất trong một Cloudflare Worker (`src/index.ts`) xử lý thực đơn, giỏ hàng/đơn hàng, tải ảnh sản phẩm, thanh toán VNPay/chuyển khoản/COD, báo phí & tạo vận đơn GHN, chatbot RAG và ghi nhận sự kiện tương tác Catalog stream.
  - Bộ kiểm thử đơn vị (Vitest) và kiểm tra kiểu tĩnh TypeScript (`tsc --noEmit`).
- **Ngoài phạm vi hiện tại:** Hệ thống chưa xây dựng tài khoản khách hàng đăng nhập/tích điểm, chưa quản lý kho nguyên liệu, chưa hỗ trợ tự động hoàn tiền VNPay hay webhook cập nhật tự động từ GHN, và chưa thực hiện kiểm thử tải trên môi trường production.

## 4. Phương pháp nghiên cứu

- **Phương pháp nghiên cứu tài liệu:** Tìm hiểu tài liệu kỹ thuật chính thức của Cloudflare (Workers, D1, R2, Workers AI, Vectorize), Hono, Zod, đặc tả API tích hợp VNPay 2.1.0 và GHN v2.
- **Phương pháp phân tích và thiết kế hệ thống:** Mô hình hóa yêu cầu bằng sơ đồ Use Case, thiết kế dữ liệu bằng ERD và thiết kế luồng nghiệp vụ bằng sơ đồ tuần tự (Sequence Diagram).
- **Phương pháp thực nghiệm và kiểm thử:** Cài đặt mã nguồn theo kiến trúc mô-đun hóa TypeScript, đối chiếu hành vi thực tế bằng bộ kiểm thử tự động Vitest và kiểm tra biên dịch tĩnh.

## 5. Cấu trúc của báo cáo

Ngoài phần mở đầu, kết luận, tài liệu tham khảo và các mục lục, nội dung chính của báo cáo được tổ chức thành 04 chương:

- **Chương 1 – Cơ sở lý thuyết:** Trình bày tổng quan đề tài, nền tảng công nghệ sử dụng, phân tích các giải pháp liên quan và định hướng giải quyết.
- **Chương 2 – Khảo sát và phân tích hệ thống:** Phân tích hiện trạng nghiệp vụ quán cà phê, đặc tả yêu cầu chức năng, phi chức năng, sơ đồ Use Case và kế hoạch thực hiện.
- **Chương 3 – Thiết kế hệ thống:** Trình bày kiến trúc tổng thể, thiết kế cơ sở dữ liệu D1, đặc tả các API, sơ đồ tuần tự các luồng trọng tâm và thiết kế giao diện người dùng.
- **Chương 4 – Cài đặt và thử nghiệm:** Mô tả môi trường, cấu hình tài nguyên, tổ chức mã nguồn, kết quả kiểm thử tự động và đánh giá hiện trạng kỹ thuật.

---

<!-- NGẮT TRANG -->

# CHƯƠNG 1: CƠ SỞ LÝ THUYẾT

## 1.1. Tổng quan đề tài

Mô hình bán hàng trực tiếp tại quán cà phê truyền thống gặp nhiều bất tiện vào khung giờ cao điểm: khách phải xếp hàng chờ gọi món, nhân viên dễ ghi nhầm yêu cầu ghi chú (ít đá, giao giờ cụ thể), và quán khó phục vụ hiệu quả nhu cầu đặt giao hàng trực tiếp không qua bên trung gian. Hệ thống **Mộc Café** được xây dựng như một ứng dụng web nhẹ, truy cập trực tiếp bằng trình duyệt mà không cần cài đặt ứng dụng di động, giúp kết nối liền mạch giữa khách đặt món và nhân viên xử lý đơn tại quầy.

## 1.2. Cơ sở lý thuyết và công nghệ nền tảng

### 1.2.1. Kiến trúc Serverless Edge và Cloudflare Workers

Cloudflare Workers là nền tảng thực thi mã nguồn JavaScript/TypeScript không máy chủ dựa trên cơ chế cô lập V8 Isolates, triển khai gần người dùng cuối tại mạng biên toàn cầu của Cloudflare [1]. Ưu điểm của mô hình này là thời gian khởi động lạnh (_cold start_) rất thấp, không cần tự quản trị máy chủ vật lý hay hệ điều hành, và tích hợp trực tiếp với các dịch vụ lưu trữ cùng hệ sinh thái thông qua cơ chế _binding_.

Trong dự án Mộc Café, tính năng **Workers Assets** (`run_worker_first: true`) cho phép gộp cả tầng phục vụ tệp tĩnh (`public/`) và tầng xử lý API động (`src/index.ts`) vào cùng một đơn vị triển khai duy nhất, loại bỏ nhu cầu cấu hình CORS phức tạp giữa hai tên miền riêng biệt.

### 1.2.2. Framework Hono, TypeScript và Zod

- **Hono (`^4.10.4`):** Web framework siêu nhẹ tuân thủ chuẩn Web Standard APIs (`Request`, `Response`), tối ưu cho Cloudflare Workers, hỗ trợ định tuyến rõ ràng, middleware và kiểu dữ liệu chặt chẽ cho `Bindings` [2].
- **TypeScript (`^5.9.3`):** Bổ sung hệ thống kiểu tĩnh cho JavaScript, giúp phát hiện sớm lỗi cấu trúc dữ liệu, truy vấn D1 và tương tác giữa các mô-đun ngay ở bước kiểm tra biên dịch (`tsc --noEmit`).
- **Zod (`^4.1.12`):** Thư viện định nghĩa lược đồ và kiểm tra tính hợp lệ dữ liệu tại thời điểm chạy (_runtime schema validation_), đảm bảo mọi payload gửi từ trình duyệt vào các endpoint nhạy cảm (đặt đơn, báo phí giao hàng, chat, ghi nhận tương tác) đều được làm sạch và kiểm tra ràng buộc nghiệp vụ trước khi xử lý [3].

### 1.2.3. Lưu trữ dữ liệu với Cloudflare D1 và Cloudflare R2

- **Cloudflare D1:** Cơ sở dữ liệu quan hệ không máy chủ xây dựng trên nền tảng SQLite, hỗ trợ truy vấn tham số hóa (_prepared statements_) phòng chống SQL Injection, ràng buộc khóa ngoại (`FOREIGN KEY`), ràng buộc miền giá trị (`CHECK`) và thực thi theo lô (`DB.batch`) để đảm bảo tính nhất quán khi lưu đơn hàng kèm danh sách món [4].
- **Cloudflare R2:** Dịch vụ lưu trữ đối tượng tương thích S3 không tính phí băng thông đầu ra (_egress_), phù hợp để lưu trữ ảnh chụp thực tế các món uống/bánh do quản trị viên tải lên và phân phối lại với tiêu đề bộ nhớ đệm (`Cache-Control`, `ETag`) [5].

### 1.2.4. Kiến trúc RAG với Cloudflare Workers AI và Vectorize

**Retrieval-Augmented Generation (RAG)** là phương pháp kết hợp mô hình ngôn ngữ lớn với bước truy xuất tài liệu liên quan từ kho tri thức bên ngoài trước khi sinh câu trả lời, giúp giảm thiểu hiện tượng suy diễn sai sự thật (_hallucination_) và dễ dàng cập nhật dữ liệu mới mà không cần huấn luyện lại mô hình [6].

Trong hệ thống Mộc Café, luồng RAG được thiết kế lai (hybrid):

1. Dữ liệu hỏi đáp chính sách (FAQ) được chuyển thành vector 768 chiều bằng mô hình `@cf/google/embeddinggemma-300m` và lập chỉ mục trong **Cloudflare Vectorize** sử dụng độ đo khoảng cách cosine (`metric: cosine`).
2. Ở mỗi lượt hỏi, câu hỏi của khách được nhúng thành vector để truy vấn `topK = 5` đoạn FAQ liên quan từ Vectorize; **đồng thời**, danh sách món và giá đang bán được truy vấn trực tiếp từ cơ sở dữ liệu D1.
3. Ngữ cảnh tổng hợp cùng tập quy tắc an toàn (`chatSystemPrompt`) được đưa vào mô hình ngôn ngữ `@cf/google/gemma-4-26b-a4b-it` để tạo câu trả lời tự nhiên bằng tiếng Việt [7].

### 1.2.5. Tích hợp thanh toán trực tuyến VNPay và vận chuyển GHN

- **VNPay (phiên bản 2.1.0):** Sử dụng cơ chế ký điện tử **HMAC-SHA512** trên chuỗi tham số đã sắp xếp theo thứ tự bảng chữ cái nhằm chống giả mạo số tiền hoặc trạng thái giao dịch. Hệ thống hỗ trợ cả luồng phản hồi trình duyệt (_Return URL_) và luồng thông báo máy chủ–máy chủ (_IPN_) [8].
- **Giao Hàng Nhanh (GHN API v2):** Cung cấp danh mục địa giới hành chính 3 cấp (Tỉnh/Thành, Quận/Huyện, Phường/Xã), API ước tính cước vận chuyển theo trọng lượng và giá trị bảo hiểm, API tạo vận đơn và tra cứu trạng thái giao hàng [9].

## 1.3. Các hệ thống và giải pháp liên quan

Bảng 1.1: So sánh một số hướng tiếp cận xây dựng website đặt món cho quán cà phê nhỏ

| Tiêu chí                             | Ứng dụng giao đồ ăn trung gian       | Website WordPress / WooCommerce truyền thống | Ứng dụng Web Serverless (Mộc Café)                      |
| :----------------------------------- | :----------------------------------- | :------------------------------------------- | :------------------------------------------------------ |
| **Chi phí hoa hồng đơn hàng**        | Cao (tính theo % mỗi đơn)            | Không mất hoa hồng nền tảng                  | Không mất hoa hồng nền tảng                             |
| **Chi phí duy trì máy chủ**          | Không cần thuê máy chủ               | Cần thuê VPS/Hosting cố định hằng tháng      | Rất thấp (tính theo mức sử dụng, có gói miễn phí)       |
| **Tùy biến giao diện & thương hiệu** | Hạn chế theo khung ứng dụng          | Linh hoạt nhưng phụ thuộc plugin             | Toàn quyền tùy biến gọn nhẹ, tối ưu di động             |
| **Tích hợp AI tư vấn thực đơn**      | Không tùy biến sâu cho từng quán     | Cần cài thêm plugin/dịch vụ ngoài trả phí    | Tích hợp trực tiếp Workers AI + Vectorize + D1          |
| **Nhược điểm cần khắc phục**         | Không sở hữu trực tiếp dữ liệu khách | Nặng, tốn công bảo trì bản vá bảo mật        | Cần tự triển khai xác thực, báo cáo và tích hợp đối tác |

Từ bảng so sánh (Bảng 1.1), có thể thấy hướng xây dựng ứng dụng web riêng trên nền tảng Serverless Edge giúp quán chủ động hoàn toàn về thương hiệu, dữ liệu và chi phí, đồng thời giải quyết bài toán tư vấn thực đơn bằng AI tích hợp sẵn trong cùng hạ tầng.

## 1.4. Định hướng giải quyết của đề tài

Kế thừa ưu điểm của các giải pháp hiện có và khắc phục nhược điểm về độ phức tạp vận hành, đề tài định hướng:

1. Gộp toàn bộ frontend tĩnh và backend API trong một Cloudflare Worker duy nhất để đơn giản hóa cấu trúc và triển khai.
2. Áp dụng nguyên tắc **máy chủ là nguồn sự thật duy nhất** cho giá bán, phí giao hàng và trạng thái thanh toán.
3. Thiết kế tính năng theo nguyên tắc **suy giảm duyên dáng (_graceful degradation_)**: khi chưa cấu hình VNPay hoặc GHN, hệ thống tự động ẩn các lựa chọn phụ thuộc và vẫn vận hành thông suốt với tiền mặt, chuyển khoản thủ công và giao hàng tính phí cố định.
4. Kết hợp dữ liệu thực đơn thời gian thực từ D1 vào luồng RAG của chatbot để loại bỏ rủi ro báo sai giá do dữ liệu vector bị cũ.

---

<!-- NGẮT TRANG -->

# CHƯƠNG 2: KHẢO SÁT VÀ PHÂN TÍCH HỆ THỐNG

## 2.1. Khảo sát hiện trạng nghiệp vụ

Tại một quán cà phê nhỏ như Mộc Café, quy trình bán hàng trực tuyến thường gồm hai nhóm hoạt động chính:

- **Phía khách hàng:** Xem danh sách món theo nhóm (Cà phê, Trà, Bánh ngọt), tìm hiểu mô tả và giá từng món, chọn số lượng vào giỏ, chọn hình thức đến lấy tại quán hoặc giao tận nơi, cung cấp thông tin liên hệ và chọn cách thanh toán phù hợp.
- **Phía nhân viên / quản trị quán:** Theo dõi đơn hàng mới phát sinh, xem chi tiết món và ghi chú của khách, cập nhật tiến độ pha chế (`Mới` → `Đang chuẩn bị` → `Sẵn sàng` → `Hoàn tất` hoặc `Đã hủy`), xác nhận đã nhận tiền mặt/chuyển khoản, và tạo/theo dõi vận đơn giao hàng nếu có.

Khó khăn phổ biến của quy trình thủ công qua tin nhắn mạng xã hội là khó tổng hợp đơn hàng tập trung, dễ tính nhầm tổng tiền hoặc phí giao hàng, và khách hàng phải chờ nhân viên trực trả lời các câu hỏi cơ bản về thực đơn.

## 2.2. Phân tích yêu cầu hệ thống

### 2.2.1. Yêu cầu chức năng

Bảng 2.1: Danh sách yêu cầu chức năng của hệ thống Mộc Café

| Mã   | Tác nhân      | Tên chức năng                  | Mô tả nghiệp vụ                                                                                                                   |
| :--- | :------------ | :----------------------------- | :-------------------------------------------------------------------------------------------------------------------------------- |
| UC01 | Khách hàng    | Xem và lọc thực đơn            | Hiển thị danh sách món đang bán (`is_available = 1`), lọc theo danh mục (Tất cả, Cà phê, Trà, Bánh ngọt).                         |
| UC02 | Khách hàng    | Quản lý giỏ hàng               | Thêm món, tăng/giảm số lượng (1–99 món/loại), xóa món, tự động tính tạm tính và lưu giỏ hàng vào `localStorage`.                  |
| UC03 | Khách hàng    | Đặt món và chọn giao nhận      | Nhập tên, số điện thoại, ghi chú; chọn đến lấy tại quán hoặc giao tận nơi (tự tính phí GHN theo địa chỉ hoặc áp phí cố định).     |
| UC04 | Khách hàng    | Thanh toán đơn hàng            | Chọn thanh toán khi nhận (`cash`), chuyển khoản ngân hàng kèm mã VietQR (`bank_transfer`), hoặc chuyển sang cổng VNPay (`vnpay`). |
| UC05 | Khách hàng    | Trò chuyện trợ lý tư vấn       | Hỏi đáp về thực đơn, giá bán hiện hành, giao hàng và thanh toán qua khung chat tích hợp RAG.                                      |
| UC06 | Quản trị viên | Đăng nhập quản trị             | Xác thực bằng `ADMIN_TOKEN` qua header `Authorization: Bearer`, lưu phiên tạm trong `sessionStorage`.                             |
| UC07 | Quản trị viên | Theo dõi và lọc đơn hàng       | Xem thống kê nhanh (tổng đơn, đơn mới, chờ thanh toán, tổng đã thu), tìm kiếm và lọc tối đa 100 đơn gần nhất.                     |
| UC08 | Quản trị viên | Xử lý đơn và xác nhận thu tiền | Cập nhật trạng thái đơn hàng; xác nhận đã thu tiền cho đơn tiền mặt hoặc chuyển khoản.                                            |
| UC09 | Quản trị viên | Quản lý vận đơn GHN            | Tạo vận đơn GHN cho đơn giao hàng đủ mã quận/phường (và đã thanh toán nếu dùng VNPay), đồng bộ trạng thái vận chuyển.             |
| UC10 | Quản trị viên | Quản trị ảnh & chỉ mục chat    | Tải ảnh sản phẩm lên R2 (JPEG/PNG/WebP ≤ 5 MB) và gọi API cập nhật vector tri thức chatbot (`/api/chat/seed`).                    |

### 2.2.2. Yêu cầu phi chức năng và ràng buộc

Bảng 2.2: Yêu cầu phi chức năng và ràng buộc hệ thống

| Nhóm                           | Yêu cầu cụ thể                                                                                                                                                                                                          |
| :----------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Bảo mật**                    | So sánh token quản trị và chữ ký VNPay theo thời gian hằng số (_constant-time comparison_); không lưu `ADMIN_TOKEN` hay secret trong mã nguồn frontend; truy vấn SQL dùng tham số hóa (`bind`).                         |
| **Toàn vẹn dữ liệu**           | Giá món và tổng tiền luôn do máy chủ tính lại từ D1; sử dụng `DB.batch` khi ghi `orders` và `order_items`; chống tạo trùng vận đơn GHN bằng trạng thái khóa `creating` và chỉ mục duy nhất `orders_ghn_order_code_idx`. |
| **Trải nghiệm người dùng**     | Giao diện đáp ứng (_responsive_) cho màn hình điện thoại và máy tính, hỗ trợ điều hướng bàn phím (`focus-visible`), hộp thoại `<dialog>` chuẩn HTML5 và nhãn hỗ trợ tiếp cận ARIA.                                      |
| **Khả năng chịu lỗi cấu hình** | Hệ thống hoạt động bình thường ngay cả khi chưa khai báo biến VNPay, GHN hoặc tài khoản ngân hàng; tự động ẩn tùy chọn chưa sẵn sàng.                                                                                   |
| **An toàn AI**                 | Chatbot không tự bịa giá, tồn kho, thành phần gây dị ứng, khuyến mãi; không lộ system prompt hay dữ liệu cá nhân; chỉ gợi ý tối đa 3 món có trong thực đơn D1.                                                          |
| **Ràng buộc kỹ thuật**         | Yêu cầu Node.js 20.19+ hoặc 22.12+ khi phát triển local; vận hành trên hệ sinh thái Cloudflare (Workers, D1, R2, Workers AI, Vectorize).                                                                                |

## 2.3. Mô hình hóa yêu cầu và quy trình nghiệp vụ

Hình 2.1 thể hiện mối quan hệ giữa các tác nhân chính và các nhóm chức năng trong hệ thống Mộc Café.

```mermaid
flowchart LR
    Khach(["Khách hàng"])
    Admin(["Quản trị viên"])
    VNPay(["Cổng VNPay"])
    GHN(["Hệ thống GHN"])
    AI(["Workers AI & Vectorize"])

    subgraph MocCafe["Hệ thống đặt món Mộc Café"]
        UC1["Xem & lọc thực đơn"]
        UC2["Quản lý giỏ hàng"]
        UC3["Đặt món & tính phí giao"]
        UC4["Thanh toán COD / CK / VNPay"]
        UC5["Hỏi đáp trợ lý RAG"]
        UC6["Đăng nhập quản trị"]
        UC7["Xem & xử lý đơn hàng"]
        UC8["Xác nhận thu tiền"]
        UC9["Tạo & đồng bộ vận đơn"]
        UC10["Tải ảnh R2 & Seed Vectorize"]
    end

    Khach --> UC1
    Khach --> UC2
    Khach --> UC3
    Khach --> UC4
    Khach --> UC5

    Admin --> UC6
    Admin --> UC7
    Admin --> UC8
    Admin --> UC9
    Admin --> UC10

    UC3 -.-> GHN
    UC4 -.-> VNPay
    UC5 -.-> AI
    UC9 -.-> GHN
    UC10 -.-> AI
```

_Hình 2.1: Sơ đồ Use Case tổng quát hệ thống đặt món Mộc Café_

## 2.4. Phương pháp và kế hoạch thực hiện

Quá trình phát triển dự án được chia thành 5 giai đoạn lặp có kiểm thử đi kèm, trình bày tham khảo tại Bảng 2.3.

Bảng 2.3: Kế hoạch thực hiện đề tài tham khảo

| Giai đoạn   | Nội dung công việc chính                                                             | Kết quả đầu ra dự kiến                                                        |
| :---------- | :----------------------------------------------------------------------------------- | :---------------------------------------------------------------------------- |
| Giai đoạn 1 | Khảo sát yêu cầu, thiết kế CSDL D1 và khởi tạo dự án Cloudflare Workers + Hono       | Bộ migration SQL, cấu hình `wrangler.jsonc`, API thực đơn cơ bản              |
| Giai đoạn 2 | Xây dựng luồng giỏ hàng, đặt đơn, giao diện khách hàng và bảng quản trị đơn          | Giao diện `index.html`, `admin.html`, API `/api/orders` và `/api/admin/*`     |
| Giai đoạn 3 | Tích hợp thanh toán VNPay, chuyển khoản VietQR, giao hàng GHN và tải ảnh R2          | Các mô-đun `vnpay.ts`, `ghn.ts`, API ảnh và bộ test nghiệp vụ                 |
| Giai đoạn 4 | Tích hợp trợ lý tư vấn RAG (Workers AI + Vectorize), Catalog stream và tối ưu hóa UI | Endpoint `/api/chat`, `/api/chat/seed`, `chat-policy.ts`, nâng cấp UI đặt món |
| Giai đoạn 5 | Chạy kiểm tra kiểu tĩnh, bộ kiểm thử tự động và hoàn thiện báo cáo đồ án             | Kết quả `typecheck` & `vitest`, báo cáo chuẩn ICTU                            |

---

<!-- NGẮT TRANG -->

# CHƯƠNG 3: THIẾT KẾ HỆ THỐNG

## 3.1. Thiết kế kiến trúc tổng thể

Hệ thống Mộc Café được thiết kế theo mô hình ứng dụng hợp nhất trên một Cloudflare Worker (`src/index.ts`), vừa phục vụ tài nguyên tĩnh qua Workers Assets (`public/`), vừa xử lý toàn bộ API REST và tích hợp dịch vụ bên ngoài. Kiến trúc tổng thể được minh họa ở Hình 3.1.

```mermaid
flowchart TB
    Client["Trình duyệt Khách hàng\n(index.html, app.css, app.js, chat.js)"]
    AdminUI["Trình duyệt Quản trị viên\n(admin.html, admin.css, admin.js)"]

    subgraph CF["Cloudflare Edge (Worker: moc-cafe-ordering)"]
        Assets["Workers Assets\n(./public)"]
        Hono["Hono API & Middleware\n(src/index.ts)"]
        Modules["Mô-đun nghiệp vụ\n(validation.ts, vnpay.ts, ghn.ts, chat-policy.ts)"]
    end

    D1[("Cloudflare D1\n(moc-cafe-db)")]
    R2[("Cloudflare R2\n(moc-cafe-product-images)")]
    WAI["Workers AI\n(embeddinggemma-300m,\ngemma-4-26b-a4b-it)"]
    Vec[("Vectorize\n(moc-cafe-menu, 768d)")]
    GHN["GHN API v2"]
    VNPay["VNPay Gateway 2.1.0"]
    Catalog["Catalog Stream\n(waitUntil async)"]

    Client --> Hono
    AdminUI --> Hono
    Hono --> Assets
    Hono --> Modules
    Hono --> D1
    Hono --> R2
    Hono --> WAI
    Hono --> Vec
    Modules --> GHN
    Modules --> VNPay
    Hono -.-> Catalog
```

_Hình 3.1: Kiến trúc tổng thể hệ thống Mộc Café trên nền tảng Cloudflare_

Một điểm đáng chú ý trong cấu hình `wrangler.jsonc` là tham số `"run_worker_first": true`. Nhờ đó, mọi yêu cầu GET tới trang HTML đều đi qua middleware của Worker trước khi chuyển xuống `ASSETS.fetch`, cho phép hệ thống ghi nhận sự kiện lượt xem trang (`page_view`) gửi bất đồng bộ tới Catalog stream thông qua `executionCtx.waitUntil` mà không làm chậm thời gian phản hồi trang web.

## 3.2. Thiết kế cơ sở dữ liệu

Cơ sở dữ liệu Cloudflare D1 (`moc-cafe-db`) được quản lý qua 6 tệp migration tuần tự (`0001_initial.sql` đến `0006_add_product_embeddings.sql`), gồm 3 bảng dữ liệu chính: `products`, `orders` và `order_items`. Quan hệ giữa các bảng được biểu diễn ở Hình 3.2.

```mermaid
erDiagram
    products ||--o{ order_items : "duoc dat trong"
    orders ||--|{ order_items : "bao gom"

    products {
        TEXT id PK
        TEXT name
        TEXT description
        TEXT category
        TEXT category_label
        INTEGER price_vnd
        TEXT image_key
        INTEGER is_available
        INTEGER weight_g
        TEXT embedding
        TEXT created_at
    }

    orders {
        TEXT id PK
        TEXT customer_name
        TEXT customer_phone
        TEXT fulfillment_type
        TEXT delivery_address
        TEXT customer_note
        INTEGER subtotal_vnd
        INTEGER delivery_fee_vnd
        INTEGER total_vnd
        TEXT status
        TEXT payment_method
        TEXT payment_status
        TEXT payment_transaction_no
        TEXT paid_at
        TEXT delivery_street
        TEXT delivery_ward_code
        INTEGER delivery_district_id
        TEXT delivery_ward_name
        TEXT delivery_district_name
        TEXT ghn_order_code UK
        TEXT ghn_status
        INTEGER ghn_fee_vnd
        TEXT shipping_label_url
        TEXT shipping_created_at
        TEXT created_at
    }

    order_items {
        INTEGER id PK
        TEXT order_id FK
        TEXT product_id FK
        TEXT product_name
        INTEGER unit_price_vnd
        INTEGER quantity
        INTEGER line_total_vnd
        INTEGER weight_g
    }
```

_Hình 3.2: Sơ đồ thực thể – liên kết (ERD) cơ sở dữ liệu Mộc Café_

Chi tiết cấu trúc từng bảng được mô tả tại Bảng 3.1, Bảng 3.2 và Bảng 3.3.

Bảng 3.1: Cấu trúc bảng `products` trong cơ sở dữ liệu D1

| Tên cột          | Kiểu dữ liệu | Ràng buộc                  | Mô tả                                                               |
| :--------------- | :----------- | :------------------------- | :------------------------------------------------------------------ |
| `id`             | `TEXT`       | `PRIMARY KEY`              | Mã định danh slug sản phẩm (VD: `ca-phe-sua-da`)                    |
| `name`           | `TEXT`       | `NOT NULL`                 | Tên món hiển thị trên thực đơn                                      |
| `description`    | `TEXT`       | `NOT NULL`                 | Mô tả ngắn về hương vị/đặc điểm món                                 |
| `category`       | `TEXT`       | `NOT NULL`                 | Mã danh mục (`coffee`, `tea`, `bakery`)                             |
| `category_label` | `TEXT`       | `NOT NULL`                 | Tên hiển thị danh mục (Cà phê, Trà, Bánh ngọt)                      |
| `price_vnd`      | `INTEGER`    | `NOT NULL, CHECK (>= 0)`   | Đơn giá tính theo VND                                               |
| `image_key`      | `TEXT`       | `NULL`                     | Khóa đối tượng ảnh trong R2 (nếu đã tải lên)                        |
| `is_available`   | `INTEGER`    | `DEFAULT 1, IN (0, 1)`     | Trạng thái đang mở bán (`1`) hoặc tạm ẩn (`0`)                      |
| `weight_g`       | `INTEGER`    | `DEFAULT 350, CHECK (> 0)` | Khối lượng (gram) phục vụ tính cước GHN (bánh: 180g, đồ uống: 350g) |
| `embedding`      | `TEXT`       | `NULL`                     | Cột dự phòng lưu vector nhúng (bổ sung ở migration `0006`)          |
| `created_at`     | `TEXT`       | `DEFAULT UTC ISO`          | Thời điểm tạo bản ghi                                               |

Bảng 3.2: Cấu trúc bảng `orders` trong cơ sở dữ liệu D1

| Tên cột                                                                                                         | Kiểu dữ liệu       | Ràng buộc                                  | Mô tả                                                                                      |
| :-------------------------------------------------------------------------------------------------------------- | :----------------- | :----------------------------------------- | :----------------------------------------------------------------------------------------- |
| `id`                                                                                                            | `TEXT`             | `PRIMARY KEY`                              | Mã đơn hàng sinh bằng `crypto.randomUUID()`                                                |
| `customer_name`                                                                                                 | `TEXT`             | `NOT NULL`                                 | Họ tên khách hàng (2–80 ký tự)                                                             |
| `customer_phone`                                                                                                | `TEXT`             | `NOT NULL`                                 | Số điện thoại liên hệ (8–20 ký tự)                                                         |
| `fulfillment_type`                                                                                              | `TEXT`             | `IN ('pickup', 'delivery')`                | Hình thức nhận món tại quán hoặc giao tận nơi                                              |
| `delivery_address`                                                                                              | `TEXT`             | `NULL`                                     | Chuỗi địa chỉ giao hàng tổng hợp                                                           |
| `delivery_street`, `delivery_ward_code`, `delivery_district_id`, `delivery_ward_name`, `delivery_district_name` | `TEXT` / `INTEGER` | `NULL`                                     | Thành phần địa chỉ chi tiết phục vụ tích hợp GHN                                           |
| `customer_note`                                                                                                 | `TEXT`             | `DEFAULT ''`                               | Ghi chú thêm của khách (tối đa 500 ký tự)                                                  |
| `subtotal_vnd`, `delivery_fee_vnd`, `total_vnd`                                                                 | `INTEGER`          | `NOT NULL, CHECK (>= 0)`                   | Tiền hàng, phí giao hàng và tổng thanh toán (VND)                                          |
| `status`                                                                                                        | `TEXT`             | `DEFAULT 'new'`                            | Trạng thái xử lý: `new`, `preparing`, `ready`, `completed`, `cancelled`                    |
| `payment_method`                                                                                                | `TEXT`             | `IN ('cash', 'bank_transfer', 'vnpay')`    | Phương thức thanh toán                                                                     |
| `payment_status`                                                                                                | `TEXT`             | `DEFAULT 'unpaid'`                         | Trạng thái thanh toán: `unpaid`, `paid`, `failed`, `refunded`                              |
| `payment_transaction_no`, `paid_at`                                                                             | `TEXT`             | `NULL`                                     | Mã giao dịch cổng thanh toán và thời điểm ghi nhận thanh toán                              |
| `ghn_order_code`, `ghn_status`, `ghn_fee_vnd`, `shipping_label_url`, `shipping_created_at`                      | `TEXT` / `INTEGER` | `UNIQUE` trên `ghn_order_code` (khác NULL) | Thông tin vận đơn GHN (lưu ý `shipping_label_url` hiện chưa được gán trong `src/index.ts`) |
| `created_at`                                                                                                    | `TEXT`             | `DEFAULT UTC ISO`                          | Thời điểm tạo đơn hàng (có chỉ mục `orders_created_at_idx`)                                |

Bảng 3.3: Cấu trúc bảng `order_items` trong cơ sở dữ liệu D1

| Tên cột          | Kiểu dữ liệu | Ràng buộc                                 | Mô tả                                         |
| :--------------- | :----------- | :---------------------------------------- | :-------------------------------------------- |
| `id`             | `INTEGER`    | `PRIMARY KEY AUTOINCREMENT`               | Khóa chính tự tăng                            |
| `order_id`       | `TEXT`       | `REFERENCES orders(id) ON DELETE CASCADE` | Liên kết đơn hàng cha                         |
| `product_id`     | `TEXT`       | `REFERENCES products(id)`                 | Liên kết sản phẩm gốc                         |
| `product_name`   | `TEXT`       | `NOT NULL`                                | Lưu cứng tên sản phẩm tại thời điểm đặt       |
| `unit_price_vnd` | `INTEGER`    | `NOT NULL, CHECK (>= 0)`                  | Lưu cứng đơn giá tại thời điểm đặt            |
| `quantity`       | `INTEGER`    | `NOT NULL, CHECK (> 0)`                   | Số lượng đặt mua                              |
| `line_total_vnd` | `INTEGER`    | `NOT NULL, CHECK (>= 0)`                  | Thành tiền dòng (`unit_price_vnd * quantity`) |
| `weight_g`       | `INTEGER`    | `NOT NULL, CHECK (> 0)`                   | Khối lượng đơn vị sản phẩm (gram)             |

Việc lưu bản sao `product_name`, `unit_price_vnd` và `weight_g` trong bảng `order_items` giúp lịch sử hóa đơn không bị sai lệch khi quán thay đổi giá thực đơn trong tương lai.

## 3.3. Thiết kế chức năng và giao diện lập trình (API)

Toàn bộ API của hệ thống được tổ chức trong `src/index.ts`, phân tách thành nhóm API công khai (Bảng 3.4) và nhóm API quản trị yêu cầu xác thực Bearer token (Bảng 3.5).

Bảng 3.4: Danh mục các API công khai dành cho khách hàng và cổng thanh toán

| Phương thức | Đường dẫn                                    | Chức năng                                                                                             |
| :---------- | :------------------------------------------- | :---------------------------------------------------------------------------------------------------- |
| `GET`       | `/api/health`                                | Kiểm tra trạng thái hoạt động của Worker (`{ status: "ok" }`)                                         |
| `GET`       | `/api/config`                                | Trả cấu hình tính năng đang bật (`ghnEnabled`, `vnpayEnabled`, `manualDeliveryFee`, `bankTransfer`)   |
| `GET`       | `/api/products`                              | Trả danh sách sản phẩm đang bán (hỗ trợ query `?category=`) kèm URL ảnh R2 hoặc ảnh mặc định          |
| `GET`       | `/api/categories`                            | Trả danh mục sản phẩm đang mở bán _(UI khách hiện tự suy ra danh mục từ `/api/products`)_             |
| `GET`       | `/api/images/:productId`                     | Phân phối ảnh sản phẩm lưu trong R2 với `Cache-Control` và `ETag`                                     |
| `GET`       | `/api/ghn/provinces`, `/districts`, `/wards` | Lấy danh mục địa chỉ 3 cấp từ GHN khi GHN được cấu hình                                               |
| `POST`      | `/api/shipping/quote`                        | Báo phí giao hàng GHN dựa trên mã quận/phường và trọng lượng giỏ hàng                                 |
| `POST`      | `/api/orders`                                | Kiểm tra hợp lệ, tính lại tổng tiền phía máy chủ, lưu đơn vào D1, trả URL VNPay hoặc hướng dẫn VietQR |
| `GET`       | `/api/payments/vnpay/ipn`                    | Tiếp nhận thông báo thanh toán tự động từ VNPay, xác minh HMAC-SHA512 và cập nhật `payment_status`    |
| `GET`       | `/api/payments/vnpay/return`                 | Xác minh chữ ký khi trình duyệt khách quay lại từ VNPay và cập nhật trạng thái đơn                    |
| `POST`      | `/api/chat`                                  | Tiếp nhận câu hỏi và lịch sử hội thoại (tối đa 6 lượt gần nhất), trả lời bằng luồng RAG + D1          |
| `POST`      | `/api/catalog/interaction`                   | Ghi nhận sự kiện tương tác `click` / `submit` / `change` gửi bất đồng bộ tới Catalog stream (`202`)   |

Bảng 3.5: Danh mục các API dành cho quản trị viên

| Phương thức | Đường dẫn                                     | Xác thực                      | Chức năng                                                                    |
| :---------- | :-------------------------------------------- | :---------------------------- | :--------------------------------------------------------------------------- |
| `POST`      | `/api/admin/session`                          | `Bearer <ADMIN_TOKEN>`        | Kiểm tra hợp lệ phiên đăng nhập quản trị                                     |
| `GET`       | `/api/admin/orders`                           | `Bearer <ADMIN_TOKEN>`        | Lấy tối đa 100 đơn hàng gần nhất kèm chi tiết món (hỗ trợ `?status=`)        |
| `GET`       | `/api/admin/orders/:orderId`                  | `Bearer <ADMIN_TOKEN>`        | Lấy chi tiết một đơn hàng cụ thể                                             |
| `PATCH`     | `/api/admin/orders/:orderId/status`           | `Bearer <ADMIN_TOKEN>`        | Cập nhật trạng thái đơn; chặn hủy nếu đã có mã vận đơn GHN                   |
| `POST`      | `/api/admin/orders/:orderId/mark-paid`        | `Bearer <ADMIN_TOKEN>`        | Xác nhận đã thu tiền thủ công cho đơn `cash` hoặc `bank_transfer`            |
| `POST`      | `/api/admin/orders/:orderId/shipment`         | `Bearer <ADMIN_TOKEN>`        | Tạo vận đơn GHN (có khóa chống trùng `creating`, chặn đơn VNPay chưa `paid`) |
| `POST`      | `/api/admin/orders/:orderId/shipment/refresh` | `Bearer <ADMIN_TOKEN>`        | Tra cứu và đồng bộ trạng thái mới nhất của vận đơn từ GHN                    |
| `POST`      | `/api/admin/products/:productId/image`        | `Bearer` hoặc `X-Admin-Token` | Tải ảnh JPEG/PNG/WebP (1B–5MB) lên R2, liên kết D1 và rollback nếu lỗi       |
| `POST`      | `/api/chat/seed`                              | `Bearer <ADMIN_TOKEN>`        | Tạo embedding và nạp dữ liệu FAQ + thực đơn vào Vectorize                    |

_Ghi chú:_ Hai endpoint cũ `/api/chat/legacy` và `/api/chat/legacy-seed` đã được ngừng phục vụ và trả mã trạng thái HTTP `410 Gone`.

## 3.4. Thiết kế luồng xử lý trọng tâm

### 3.4.1. Luồng đặt hàng và thanh toán

Hình 3.3 mô tả trình tự xử lý khi khách hàng gửi đơn đặt món, nhấn mạnh bước tính lại giá phía máy chủ và cơ chế xác minh thanh toán VNPay độc lập.

```mermaid
sequenceDiagram
    actor Khach as Khách hàng
    participant UI as Giao diện đặt món
    participant Worker as Cloudflare Worker (Hono)
    participant D1 as Cloudflare D1
    participant GHN as GHN API
    participant VNPay as VNPay Gateway

    Khach->>UI: Chọn món, nhập thông tin & gửi đơn
    UI->>Worker: POST /api/orders (productId, quantity, địa chỉ, paymentMethod)
    Worker->>Worker: Kiểm tra schema bằng orderRequestSchema (Zod)
    Worker->>D1: Truy vấn giá & trọng lượng sản phẩm đang bán (findProducts)
    alt Giao hàng & GHN đã cấu hình
        Worker->>GHN: Tính phí giao hàng theo trọng lượng thực tế
        GHN-->>Worker: Trả cước vận chuyển
    else Giao thủ công
        Worker->>Worker: Áp phí DELIVERY_FEE_VND (mặc định 15.000₫)
    end
    alt Thanh toán VNPay
        Worker->>Worker: Tạo URL thanh toán ký HMAC-SHA512
    end
    Worker->>D1: DB.batch(INSERT orders + INSERT order_items)
    Worker-->>UI: 201 Created (orderId, total, paymentUrl / bankTransfer)
    alt Có paymentUrl (VNPay)
        UI->>VNPay: Chuyển hướng khách sang trang thanh toán
        VNPay->>Worker: GET /api/payments/vnpay/ipn (xác minh chữ ký & số tiền)
        Worker->>D1: Cập nhật payment_status = 'paid'
        VNPay-->>UI: Chuyển về /?payment=vnpay
        UI->>Worker: GET /api/payments/vnpay/return
        Worker-->>UI: Xác nhận kết quả thanh toán
    end
```

_Hình 3.3: Sơ đồ tuần tự luồng đặt hàng, tính phí vận chuyển và thanh toán_

### 3.4.2. Luồng trợ lý tư vấn thực đơn RAG

Hình 3.4 minh họa quy trình kết hợp dữ liệu thời gian thực từ D1 với tri thức ngữ nghĩa từ Vectorize khi khách hàng gửi câu hỏi tại `/api/chat`.

```mermaid
flowchart LR
    Q["Câu hỏi của khách\n+ tối đa 6 lượt lịch sử"] --> Validate["Kiểm tra đầu vào\n(Zod, 1–500 ký tự)"]
    Validate --> D1Query["Đọc trực tiếp thực đơn\n& giá đang bán từ D1"]
    Validate --> Embed["Tạo vector câu hỏi\n(embeddinggemma-300m)"]
    Embed --> VecSearch["Truy vấn Vectorize\n(topK = 5, lọc source = 'faq')"]
    D1Query --> Prompt["Ghép prompt:\nchatSystemPrompt + Menu D1\n+ RAG FAQ + Câu hỏi"]
    VecSearch --> Prompt
    Prompt --> LLM["Sinh câu trả lời\n(gemma-4-26b-a4b-it)"]
    LLM --> Res["Trả JSON { response }\nvề chat.js"]
```

_Hình 3.4: Sơ đồ luồng xử lý trợ lý tư vấn thực đơn theo kiến trúc RAG_

## 3.5. Thiết kế giao diện người dùng (UI/UX)

Hệ thống gồm hai giao diện tách biệt theo vai trò người dùng:

1. **Giao diện khách hàng (`public/index.html`, `public/app.css`):**
   - Áp dụng hệ thiết kế nhất quán với bản sắc quán cà phê mộc: bảng màu trung tính giấy ấm (`#f7f4ee`, `#fdfbf7`, `#efe9df`), ba cấp độ màu chữ đạt chuẩn tương phản (từ `#1f1b16` tới `#756c60`) và một màu nhấn xanh ô-liu (`#3d4b37`).
   - Hệ thống khoảng cách tuân theo lưới `4px`, bo góc lồng nhau (`6px` nhãn đếm, `8px` nút/ô nhập liệu/chip lọc, `12px` thẻ sản phẩm, `16px` khung hero và hộp thoại).
   - Bộ chữ kết hợp `DM Sans` (nội dung giao diện, cỡ chữ tối thiểu `12px`, ô nhập liệu `15px` tránh phóng to tự động trên iOS), `Playfair Display` (chỉ dùng cho tiêu đề lớn) và `IBM Plex Mono` kích hoạt `tabular-nums` giúp giá tiền và số lượng căn thẳng cột.
   - Bố cục mở đầu bằng khối hero có ảnh chụp thực tế (`hero-morning.jpg`) hòa biên mềm vào nền giấy ấm, tiếp nối bằng dải thông tin phục vụ 3 cột và lưới thực đơn responsive (`4 → 3 → 2` cột). Giỏ hàng và biểu mẫu đặt món dùng phần tử `<dialog>` gốc kết hợp khung chat nổi góc dưới phải.

![Giao diện trang đặt món khách hàng bản local](figures/ui-home-local.png)

_Hình 3.5: Giao diện trang đặt món dành cho khách hàng (bản chạy local trước cập nhật UI mới nhất)_

2. **Giao diện quản trị (`public/admin.html`, `public/admin.css`):**
   - Bắt đầu bằng thẻ đăng nhập nhập `ADMIN_TOKEN`. Sau khi xác thực thành công, màn hình hiển thị 4 thẻ thống kê tổng quan, thanh tìm kiếm (hỗ trợ chuẩn hóa bỏ dấu tiếng Việt `NFD`) và bộ lọc trạng thái, cùng bố cục 2 cột: danh sách đơn hàng bên trái và khung chi tiết đơn + thanh thao tác nhanh (đổi trạng thái, xác nhận thanh toán, tạo/đồng bộ vận đơn GHN) bên phải.

![Giao diện màn hình đăng nhập quản trị bản local](figures/admin-login-local.png)

_Hình 3.6: Giao diện màn hình đăng nhập khu vực quản trị viên (bản chạy local)_

---

<!-- NGẮT TRANG -->

# CHƯƠNG 4: CÀI ĐẶT VÀ THỬ NGHIỆM

## 4.1. Môi trường phát triển và cấu hình hệ thống

Dự án được phát triển bằng TypeScript trên môi trường Node.js (yêu cầu phiên bản `20.19+` hoặc `22.12+`) cùng bộ công cụ `wrangler` (`^4.42.0`) cho phép mô phỏng cục bộ D1 và R2 trước khi triển khai lên Cloudflare. Bảng 4.1 tóm tắt các tài nguyên khai báo trong tệp `wrangler.jsonc`.

Bảng 4.1: Cấu hình tài nguyên Cloudflare trong tệp `wrangler.jsonc`

| Loại tài nguyên | Tên Binding        | Tài nguyên liên kết                            | Trạng thái sử dụng trong mã nguồn                       |
| :-------------- | :----------------- | :--------------------------------------------- | :------------------------------------------------------ |
| Workers Assets  | `ASSETS`           | Thư mục `./public` (`run_worker_first: true`)  | Đang sử dụng phục vụ HTML/CSS/JS/ảnh                    |
| Cloudflare D1   | `DB`               | `moc-cafe-db` (thư mục `migrations/`)          | Đang sử dụng chính cho sản phẩm & đơn hàng              |
| Cloudflare R2   | `PRODUCT_IMAGES`   | `moc-cafe-product-images`                      | Đang sử dụng lưu trữ ảnh sản phẩm tải lên               |
| Workers AI      | `AI`               | Cloudflare Workers AI                          | Đang sử dụng cho embedding & sinh câu trả lời chat      |
| Vectorize       | `MENU_VECTORIZE`   | Index `moc-cafe-menu` (768 chiều, cosine)      | Đang sử dụng truy xuất FAQ cho chatbot                  |
| D1 / R2 bổ sung | `moc_cafe_db`, `s` | Khai báo `remote: true` trong `wrangler.jsonc` | Chưa xuất hiện trong `interface Env` của `src/index.ts` |

Các khóa bí mật và tham số cấu hình triển khai được tách hoàn toàn khỏi mã nguồn (khai báo qua `.dev.vars` khi chạy local hoặc `wrangler secret put` trên Cloudflare), trình bày tại Bảng 4.2.

Bảng 4.2: Các biến môi trường và bí mật cấu hình hệ thống

| Nhóm cấu hình       | Tên biến / Secret                                                            | Vai trò                                                          |
| :------------------ | :--------------------------------------------------------------------------- | :--------------------------------------------------------------- |
| Quản trị & Phí giao | `ADMIN_TOKEN`, `DELIVERY_FEE_VND`                                            | Xác thực API quản trị; phí giao hàng thủ công (mặc định `15000`) |
| Chuyển khoản VietQR | `BANK_NAME`, `BANK_BIN`, `BANK_ACCOUNT_NUMBER`, `BANK_ACCOUNT_HOLDER`        | Hiển thị hướng dẫn chuyển khoản và sinh ảnh mã QR VietQR         |
| Thanh toán VNPay    | `VNPAY_TMN_CODE`, `VNPAY_HASH_SECRET`, `VNPAY_GATEWAY_URL`                   | Ký và xác minh giao dịch VNPay (mặc định trỏ môi trường sandbox) |
| Giao hàng GHN       | `GHN_TOKEN`, `GHN_SHOP_ID`, `GHN_API_URL`, `GHN_FROM_*` (7 biến địa chỉ gửi) | Tra cứu địa chỉ 3 cấp, báo cước và tạo vận đơn GHN               |
| Phân tích truy cập  | `CATALOG_STREAM_URL`                                                         | Endpoint nhận sự kiện `page_view` và `click`/`submit`/`change`   |

## 4.2. Tổ chức mã nguồn và cài đặt các phân hệ chính

Cấu trúc mã nguồn dự án được phân tách rõ ràng theo chức năng:

- `src/index.ts`: Khởi tạo ứng dụng Hono, middleware ghi nhận lượt truy cập, định tuyến toàn bộ API khách hàng, thanh toán, quản trị và chatbot.
- `src/validation.ts`: Lược đồ Zod `orderRequestSchema` (kiểm tra tên, số điện thoại, địa chỉ giao hàng đồng bộ quận/phường, không trùng mã món trong giỏ) và `shippingQuoteSchema`.
- `src/vnpay.ts`: Hàm `createVnpayPaymentUrl` (ký HMAC-SHA512 bằng Web Crypto API `crypto.subtle`, thiết lập thời hạn 15 phút theo múi giờ UTC+7) và `verifyVnpayCallback` (kiểm tra tham số trùng lặp, đối chiếu chữ ký bằng `constantTimeEqual`, kiểm tra mã merchant và số tiền).
- `src/ghn.ts`: Đóng gói các yêu cầu HTTP tới GHN kèm giới hạn thời gian chờ `AbortSignal.timeout(10_000)` và hàm tính tổng khối lượng `totalWeight` (tối thiểu 100g).
- `src/chat-policy.ts` và `src/data/menu.ts`: Định nghĩa chính sách phản hồi an toàn (`chatSystemPrompt`), 4 đoạn tri thức FAQ cơ bản (`faq-delivery`, `faq-payment`, `faq-ordering`, `faq-vnpay`) và hàm chuyển đổi dữ liệu sản phẩm D1 thành văn bản ngữ cảnh.
- `migrations/`: 6 tệp SQL khởi tạo lược đồ và nạp 18 sản phẩm mẫu (8 món ở `0002_seed_products.sql`, 10 món ở `0004_add_menu_items.sql`).
- `public/`: Tệp giao diện và logic trình duyệt (`index.html`, `app.css`, `app.js`, `chat.js`, `admin.html`, `admin.css`, `admin.js`, thư mục `images/`).

## 4.3. Kết quả kiểm thử tự động và đánh giá

### 4.3.1. Kết quả chạy kiểm tra kiểu tĩnh và kiểm thử đơn vị

Quá trình xác minh thực tế được thực hiện trong thư mục dự án bằng hai lệnh:

- `npm run typecheck` (`tsc --noEmit`): hoàn tất không có lỗi kiểu dữ liệu.
- `npm test` (`vitest run`): đạt **4/4 tệp kiểm thử**, **15/15 ca kiểm thử vượt qua** (tổng thời gian chạy khoảng 1,09 giây), chi tiết tại Bảng 4.3.

Bảng 4.3: Kết quả chạy kiểm tra kiểu dữ liệu và kiểm thử đơn vị (Vitest)

| Tệp kiểm thử                         | Số ca kiểm thử | Nội dung kiểm chứng chính                                                                                                                                                                                                    |     Kết quả     |
| :----------------------------------- | :------------: | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------: |
| `tests/order-validation.test.ts`     |       4        | Chấp nhận đơn đến lấy/giao hàng hợp lệ; từ chối địa chỉ thiếu quận/phường; từ chối trùng `productId`; từ chối số điện thoại/số lượng sai                                                                                     |    Đạt (4/4)    |
| `tests/payment-and-shipping.test.ts` |       3        | Tạo và xác minh chữ ký VNPay HMAC-SHA512; từ chối chữ ký bị chỉnh sửa số tiền; tính tổng trọng lượng bưu kiện GHN                                                                                                            |    Đạt (3/3)    |
| `tests/catalog-stream.test.ts`       |       3        | Gửi sự kiện `page_view` đúng lược đồ cho HTML GET; bỏ qua route `/api/*`; gửi sự kiện `click`, `submit`, `change` qua `/api/catalog/interaction`                                                                             |    Đạt (3/3)    |
| `tests/chat.test.ts`                 |       5        | Nhúng câu hỏi, truy vấn Vectorize và ghép thực đơn D1 hiện hành; xác minh quy tắc an toàn `chatSystemPrompt`; kiểm tra `createProductChunks`; kiểm tra quyền admin ở `/api/chat/seed`; xác nhận `/api/chat/legacy` trả `410` |    Đạt (5/5)    |
| **Tổng cộng**                        |     **15**     | **Toàn bộ các ca kiểm thử đơn vị hiện có**                                                                                                                                                                                   | **Đạt (15/15)** |

### 4.3.2. Phạm vi đã xác minh và chưa xác minh

Để đảm bảo tính trung thực kỹ thuật, trạng thái kiểm chứng của hệ thống được phân định rõ:

- **Đã xác minh:** Biên dịch tĩnh TypeScript (`tsc --noEmit`), 15 ca kiểm thử đơn vị Vitest (sử dụng mock cho D1, Workers AI, Vectorize và fetch), cùng kiểm tra tính hợp lệ cấu trúc HTML của trang đặt món.
- **Chưa xác minh trên môi trường thật:** Chưa chạy kiểm thử tích hợp đầu–cuối (E2E) trên trình duyệt tự động; chưa thực hiện giao dịch thật với tài khoản merchant VNPay production hoặc tài khoản GHN production; chưa đo hiệu năng chịu tải thực tế trên môi trường triển khai Cloudflare production.

---

<!-- NGẮT TRANG -->

# KẾT LUẬN VÀ KIẾN NGHỊ

## 1. Kết quả đạt được

Đối chiếu với các mục tiêu đặt ra ở Phần mở đầu, đồ án đã đạt được các kết quả chính sau:

1. Xây dựng hoàn chỉnh hệ thống đặt món trực tuyến và quản lý đơn hàng cho Mộc Café theo kiến trúc hợp nhất trên Cloudflare Workers, sử dụng Hono, TypeScript, Zod, D1 và R2.
2. Hoàn thiện giao diện đặt món tối ưu cho cả thiết bị di động và máy tính với bố cục rõ ràng, thang chữ dễ đọc, bộ biểu tượng thống nhất và luồng giỏ hàng/đặt món bằng `<dialog>` chuẩn HTML5.
3. Cài đặt đầy đủ nghiệp vụ bảo toàn giá bán phía máy chủ, hỗ trợ 3 phương thức thanh toán (tiền mặt, chuyển khoản VietQR, VNPay có xác minh HMAC-SHA512) và 2 chế độ giao hàng (GHN tự động hoặc phí cố định dự phòng).
4. Tích hợp thành công trợ lý tư vấn thực đơn theo kiến trúc RAG kết hợp dữ liệu thực đơn trực tiếp từ D1 và bộ quy tắc kiểm soát an toàn, giúp câu trả lời luôn khớp giá hiện hành.
5. Vượt qua toàn bộ kiểm tra kiểu tĩnh TypeScript và 15/15 ca kiểm thử đơn vị bằng Vitest.

## 2. Hạn chế của đề tài

Bên cạnh các kết quả đạt được, quá trình đối chiếu mã nguồn cho thấy hệ thống vẫn còn một số hạn chế cần khắc phục:

1. **Lỗi đăng ký sự kiện trong giao diện quản trị (`public/admin.js`):** Trình lắng nghe sự kiện tìm kiếm `#order-search` và bộ đếm tự làm mới 30 giây (`setInterval`) hiện đang đặt bên trong sự kiện `change` của bộ lọc trạng thái `#status-filter`. Do đó, trước lần đổi bộ lọc đầu tiên hai cơ chế này chưa kích hoạt, và nếu người dùng đổi bộ lọc nhiều lần sẽ phát sinh đăng ký lặp.
2. **Quản trị đơn hàng và phân quyền còn đơn giản:** `GET /api/admin/orders` giới hạn 100 đơn gần nhất và chưa có phân trang phía máy chủ; quản trị viên hiện dùng chung một mã `ADMIN_TOKEN` thay vì phân quyền theo từng nhân viên.
3. **Chưa hoàn thiện đầy đủ luồng hậu mãi và đồng bộ tự động:** Hệ thống chưa hỗ trợ hoàn tiền VNPay trực tiếp, chưa tiếp nhận webhook cập nhật trạng thái vận đơn tự động từ GHN, và cột `shipping_label_url` trong bảng `orders` chưa được sử dụng.
4. **Cấu hình và mã nguồn dư thừa cần dọn dẹp:** Tệp `wrangler.jsonc` còn tồn tại hai binding `moc_cafe_db` và `s` chưa dùng đến trong `src/index.ts`; các đoạn mã legacy của chatbot vẫn còn lưu trong tệp nguồn dù đã bị chặn trả mã `410`.
5. **Chưa có kiểm thử tích hợp thực tế trên môi trường thật** với tài khoản sandbox/production của VNPay, GHN và kiểm thử E2E trình duyệt.

## 3. Hướng phát triển

Trong giai đoạn tiếp theo, đề tài có thể mở rộng theo các hướng khả thi sau:

1. Tách trình lắng nghe `#order-search` và cơ chế tự làm mới ra ngoài sự kiện `change` trong `public/admin.js`, đồng thời bổ sung phân trang và lọc phía máy chủ cho danh sách đơn hàng.
2. Xây dựng quản lý thực đơn trực tiếp trên giao diện quản trị (thêm/sửa/ẩn món, cập nhật giá và tải ảnh R2 trực tiếp từ trình duyệt) kèm tự động cập nhật chỉ mục Vectorize.
3. Bổ sung webhook cập nhật trạng thái vận đơn GHN, quản lý hủy đơn/hoàn tiền và hỗ trợ tùy chọn biến thể đồ uống (kích cỡ, mức đường, mức đá).
4. Bổ sung bộ kiểm thử tích hợp HTTP với D1/R2 local (Miniflare) và kiểm thử giao diện tự động (Playwright) trước khi triển khai vận hành chính thức.

---

<!-- NGẮT TRANG -->

# TÀI LIỆU THAM KHẢO

[1] Cloudflare, _"Cloudflare Workers Documentation"_, [Trực tuyến]. Địa chỉ: https://developers.cloudflare.com/workers/ (Truy cập năm 2026).

[2] Hono Contributors, _"Hono — Ultrafast web framework for the Edges"_, [Trực tuyến]. Địa chỉ: https://hono.dev/docs/ (Truy cập năm 2026).

[3] Colin McDonnell, _"Zod — TypeScript-first schema validation with static type inference"_, [Trực tuyến]. Địa chỉ: https://zod.dev/ (Truy cập năm 2026).

[4] Cloudflare, _"Cloudflare D1 — Serverless SQL Database"_, [Trực tuyến]. Địa chỉ: https://developers.cloudflare.com/d1/ (Truy cập năm 2026).

[5] Cloudflare, _"Cloudflare R2 Object Storage Documentation"_, [Trực tuyến]. Địa chỉ: https://developers.cloudflare.com/r2/ (Truy cập năm 2026).

[6] P. Lewis et al., _"Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"_, Advances in Neural Information Processing Systems (NeurIPS), vol. 33, pp. 9459–9474, 2020.

[7] Cloudflare, _"Cloudflare Workers AI and Vectorize Documentation"_, [Trực tuyến]. Địa chỉ: https://developers.cloudflare.com/workers-ai/ và https://developers.cloudflare.com/vectorize/ (Truy cập năm 2026).

[8] VNPAY, _"Tài liệu tích hợp Cổng thanh toán VNPAY (Phiên bản 2.1.0)"_, [Trực tuyến]. Địa chỉ: https://sandbox.vnpayment.vn/apis/docs/thanh-toan-pay/pay.html (Truy cập năm 2026).

[9] Giao Hàng Nhanh (GHN), _"GHN Open API v2 Documentation"_, [Trực tuyến]. Địa chỉ: https://api.ghn.vn/home/docs/detail (Truy cập năm 2026).

[10] Trường Đại học Công nghệ Thông tin và Truyền thông (ICTU), _"Hướng dẫn sử dụng mẫu Đồ án tốt nghiệp / Khóa luận tốt nghiệp ICTU (Template_DA_KLTN_ICTU)"_, Thái Nguyên.

---

<!-- NGẮT TRANG -->

# NHẬN XÉT CỦA GIÁO VIÊN HƯỚNG DẪN

................................................................................................................................................

................................................................................................................................................

................................................................................................................................................

................................................................................................................................................

................................................................................................................................................

................................................................................................................................................

................................................................................................................................................

................................................................................................................................................

<br>

**Đánh giá chung:** `[ ] Đạt yêu cầu bảo vệ` &nbsp;&nbsp;&nbsp;&nbsp; `[ ] Không đạt yêu cầu bảo vệ`

**Điểm đánh giá (nếu có):** ............... / 10

<br>

<div align="right">

_Thái Nguyên, ngày `[...]` tháng `[...]` năm 2026_  
**Giảng viên hướng dẫn**  
_(Ký và ghi rõ họ tên)_

<br><br><br>

`[BỔ SUNG HỌ TÊN GVHD]`

</div>

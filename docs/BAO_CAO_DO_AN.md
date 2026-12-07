# BÁO CÁO MINI PROJECT

## HỆ THỐNG ĐẶT MÓN TRỰC TUYẾN MỘC CAFÉ TRÊN NỀN TẢNG CLOUD

**Trường:** [BỔ SUNG TÊN TRƯỜNG]  
**Khoa/Bộ môn:** [BỔ SUNG KHOA/BỘ MÔN]  
**Học phần:** [BỔ SUNG TÊN HỌC PHẦN]  
**Nhóm:** Nhóm 06 — CNTTK22E *(đối chiếu lại tên nhóm/lớp trước khi nộp)*  
**Sinh viên thực hiện:** [BỔ SUNG HỌ TÊN VÀ MSSV CỦA TỪNG THÀNH VIÊN]  
**Giảng viên hướng dẫn:** [BỔ SUNG HỌ TÊN]  
**Địa điểm, năm:** [BỔ SUNG ĐỊA ĐIỂM], 2026

---

## LỜI CAM ĐOAN

Nhóm cam đoan nội dung báo cáo được biên soạn từ mã nguồn, cấu hình, migration và kiểm thử có trong mini project. Những kết quả chưa có bằng chứng triển khai thực tế được ghi rõ là chưa xác minh; kế hoạch và phân công trong báo cáo là phương án dự kiến để nhóm đối chiếu, cập nhật theo quá trình thực hiện thực tế. Nhóm không đưa thông tin xác thực, khóa bí mật hoặc dữ liệu cá nhân thật vào báo cáo.

## TÓM TẮT

Mini project xây dựng website đặt món cho Mộc Café và triển khai theo mô hình serverless trên Cloudflare. Bài toán chính là hỗ trợ khách xem thực đơn, chọn món, đặt lấy tại quán hoặc giao hàng, đồng thời cung cấp giao diện quản trị để quán tiếp nhận và xử lý đơn. Hệ thống có thêm chatbot tư vấn dựa trên thực đơn hiện tại và luồng ghi nhận sự kiện truy cập/tương tác để đưa dữ liệu lên Catalog stream phục vụ thống kê lượt xem theo quốc gia và loại thiết bị.

Frontend sử dụng HTML, CSS và JavaScript; API viết bằng TypeScript với Hono; dữ liệu menu/đơn hàng được thiết kế cho Cloudflare D1; hình ảnh sản phẩm được lưu bằng R2; Workers Assets phục vụ các tệp giao diện. Mã nguồn còn có tích hợp tùy cấu hình với GHN, VNPay, Workers AI và Vectorize. Đây là mô tả về mã nguồn và cấu hình hiện diện, không đồng nghĩa mọi dịch vụ bên ngoài đã được cấu hình hoặc kiểm thử đầu-cuối trên tài khoản Cloudflare thật.

Trong phạm vi khảo sát, giao diện website và trang đăng nhập quản trị đã được mở ở môi trường local. Ngày 22/11/2026, `npm run typecheck` hoàn tất thành công và `npm test` pass 4 file/15 test. Một lần áp dụng migration local trong môi trường khảo sát gặp lỗi bảng `products` đã tồn tại trong khi Wrangler dự kiến chạy lại migration đầu; vì vậy trạng thái D1 local chưa được coi là một lần triển khai sạch. Không có bằng chứng xác nhận deployment production, thanh toán VNPay/GHN thật, upload R2 production hoặc dữ liệu Catalog production.

## DANH MỤC TỪ VIẾT TẮT

| Từ viết tắt | Diễn giải |
|---|---|
| API | Giao diện lập trình ứng dụng |
| D1 | Dịch vụ cơ sở dữ liệu SQL của Cloudflare, dựa trên SQLite |
| R2 | Dịch vụ lưu trữ object của Cloudflare |
| Worker | Mã serverless chạy trên Cloudflare Workers |
| GHN | Giao Hàng Nhanh |
| VNPay | Cổng thanh toán điện tử VNPay |
| AI | Trí tuệ nhân tạo |
| RAG | Retrieval-Augmented Generation, sinh câu trả lời có truy xuất ngữ cảnh |
| IPN | Instant Payment Notification |
| UI | Giao diện người dùng |
| CRUD | Tạo, đọc, cập nhật và xóa dữ liệu |

<!-- report-body -->

# PHẦN 1. MÔ TẢ BÀI TOÁN VÀ VẤN ĐỀ MINI PROJECT GIẢI QUYẾT

## 1.1. Bối cảnh

Một quán cà phê nhỏ thường tiếp nhận yêu cầu qua nhiều kênh như tại quầy, điện thoại hoặc tin nhắn. Khi menu, giá, thông tin nhận món và trạng thái đơn không tập trung, khách có thể khó tra cứu món; nhân viên có thể phải nhập lại thông tin hoặc theo dõi đơn bằng phương tiện rời rạc. Website đặt món là một kênh thống nhất để công bố menu, thu nhận yêu cầu và hỗ trợ nhân viên xử lý.

Mini project lấy Mộc Café làm bối cảnh cụ thể. Phạm vi thể hiện trong mã nguồn bao gồm website dành cho khách, trang quản trị, API xử lý đơn, cơ sở dữ liệu, lưu trữ ảnh, tùy chọn thanh toán/giao hàng, chatbot và luồng gửi sự kiện truy cập. Báo cáo không giả định rằng đây đã là hệ thống vận hành kinh doanh thực tế; các chức năng tích hợp bên ngoài chỉ được xác nhận ở mức có mã nguồn/config cho đến khi có test sandbox hoặc bằng chứng production.

## 1.2. Phát biểu bài toán

Xây dựng một ứng dụng web cho phép khách truy cập trên máy tính hoặc điện thoại để xem danh mục đồ uống/bánh, lựa chọn sản phẩm và số lượng, cung cấp thông tin nhận món, chọn phương thức thanh toán, rồi gửi đơn tới hệ thống. Nhân viên có thể truy cập khu vực quản trị để xem và cập nhật trạng thái các đơn. Ngoài luồng đặt món, website cần:

1. Tư vấn câu hỏi cơ bản về menu bằng chatbot, ưu tiên dữ liệu sản phẩm hiện tại.
2. Gửi sự kiện page view và tương tác tới Catalog stream để có thể phân tích lượt truy cập theo khoảng thời gian, quốc gia và thiết bị.
3. Có khả năng tích hợp dịch vụ giao hàng GHN, VNPay, D1, R2 và dịch vụ AI theo cấu hình.

## 1.3. Input, xử lý và output

| Nhóm | Nội dung |
|---|---|
| Input từ khách | Sản phẩm được chọn, số lượng, tên/số điện thoại, hình thức nhận hàng, địa chỉ giao hàng khi chọn giao, phương thức thanh toán; câu hỏi dạng văn bản khi dùng chatbot |
| Input hệ thống | Menu và giá từ D1; phí giao hàng/cấu hình GHN; cấu hình ngân hàng/VNPay; thông tin quốc gia và user-agent do lớp Cloudflare cung cấp; Catalog URL ở dạng secret |
| Input quản trị | Mã `ADMIN_TOKEN`; thao tác cập nhật trạng thái đơn, xác nhận thanh toán thủ công, tạo/làm mới vận đơn, tải ảnh sản phẩm |
| Xử lý chính | Kiểm tra dữ liệu bằng Zod; truy vấn lại sản phẩm/giá ở máy chủ; tính tổng tiền; ghi order và order items; gọi GHN/VNPay/AI khi đủ cấu hình; phát sự kiện bất đồng bộ lên Catalog |
| Output cho khách | Menu, giá, giỏ hàng, phản hồi tạo đơn, hướng dẫn chuyển khoản hoặc URL thanh toán khi được cấu hình; phản hồi chatbot |
| Output cho nhân viên | Danh sách tối đa 100 đơn mới nhất, chi tiết đơn, trạng thái thanh toán/giao hàng và thao tác quản trị |
| Output phân tích | Sự kiện có thời điểm, quốc gia, loại thiết bị, IP và metadata loại sự kiện/đường dẫn/đích tương tác; dùng để nhóm và thống kê trong Catalog |

Giá do trình duyệt hiển thị chỉ phục vụ tham khảo. Payload tạo đơn gửi ID sản phẩm và số lượng, sau đó máy chủ đọc lại giá cùng trạng thái bán từ D1 trước khi ghi đơn; đây là điểm quan trọng để không dùng tổng tiền do client tự khai báo làm nguồn quyết định.

## 1.4. Nội hàm và ranh giới bài toán

**Trong phạm vi:** duyệt menu; lọc danh mục; quản lý giỏ trên trình duyệt; tạo đơn pickup/delivery; tính phí GHN hoặc phí cấu hình thủ công; thanh toán tiền mặt/chuyển khoản/VNPay theo cấu hình; quản trị đơn; quản lý ảnh qua R2; chatbot tư vấn; thu nhận sự kiện truy cập và tương tác.

**Ngoài phạm vi hoặc chưa có bằng chứng:** tài khoản khách hàng; điểm thưởng/khuyến mãi; quản lý tồn kho nguyên vật liệu; đa chi nhánh; hoàn tiền VNPay tự động; xác minh chuyển khoản tự động; nhãn vận đơn; dashboard báo cáo Catalog được tích hợp vào website; kiểm thử tải; tính sẵn sàng production, sao lưu/khôi phục và CI/CD. Không mô tả các nội dung này như tính năng đã hoàn thành.

## 1.5. Yêu cầu chức năng

| Mã | Yêu cầu | Tiêu chí quan sát |
|---|---|---|
| FR-01 | Hiển thị menu | Lấy sản phẩm còn bán từ API; hiển thị tên, mô tả, danh mục, giá và ảnh |
| FR-02 | Lọc và chọn món | Chọn danh mục; thêm sản phẩm vào giỏ; tăng/giảm số lượng |
| FR-03 | Gửi đơn | Hỗ trợ nhận tại quán hoặc giao hàng; kiểm tra thông tin trước khi ghi |
| FR-04 | Quản lý đơn | Admin xem danh sách/chi tiết và thay đổi trạng thái hợp lệ |
| FR-05 | Thanh toán | Hỗ trợ lựa chọn cash/bank transfer/VNPay theo điều kiện cấu hình |
| FR-06 | Giao hàng | Báo phí và tạo/làm mới vận đơn GHN khi đủ thông tin GHN |
| FR-07 | Tư vấn menu | Chatbot giới hạn độ dài đầu vào, dùng menu D1 và ngữ cảnh FAQ truy xuất |
| FR-08 | Thu thập sự kiện | Gửi page view và click/submit/change gồm quốc gia, thiết bị, thời gian, metadata |
| FR-09 | Quản lý ảnh | Admin tải ảnh JPEG/PNG/WebP trong giới hạn kích thước lên R2 |

## 1.6. Yêu cầu phi chức năng và giả định

Giao diện cần dễ dùng trên màn hình nhỏ; dữ liệu đầu vào cần được kiểm tra; thông tin giá cần lấy từ máy chủ; secret không được đưa vào mã nguồn hoặc báo cáo; lỗi từ các dịch vụ ngoài cần có phản hồi phù hợp. Hệ thống sử dụng một Worker cùng origin thay vì tách backend/frontend thành các dịch vụ độc lập.

Giả định của mô hình: menu được nhân viên cập nhật trước khi bán; khách có kết nối Internet; GHN/VNPay/AI chỉ hoạt động khi tài khoản và credentials hợp lệ; dữ liệu thống kê cần được quyền truy cập Catalog tương ứng. Vì sự kiện hiện gửi IP đầy đủ, nhóm cần rà soát mục đích, thông báo quyền riêng tư, thời hạn lưu trữ và cơ sở xử lý dữ liệu trước khi triển khai cho người dùng thật.

# PHẦN 2. DỊCH VỤ CLOUD ĐƯỢC LỰA CHỌN VÀ MỨC ĐỘ PHÙ HỢP

## 2.1. Dịch vụ và cấu phần lựa chọn

Dịch vụ nền tảng được chọn là **Cloudflare Developer Platform**, trọng tâm là Cloudflare Workers. Mã nguồn khai báo Workers Assets, D1, R2, Workers AI và Vectorize trong `wrangler.jsonc`; các API đối tác GHN/VNPay được gọi qua HTTPS. Catalog stream là điểm ingest sự kiện bên ngoài, được cấu hình qua secret thay vì ghi URL vào báo cáo.

| Thành phần | Vai trò trong project | Bằng chứng trong project |
|---|---|---|
| Workers | Chạy API TypeScript/Hono và điều phối nghiệp vụ | `src/index.ts`, `wrangler.jsonc` |
| Workers Assets | Phục vụ HTML/CSS/JavaScript/ảnh tĩnh cùng origin | `public/`, binding `ASSETS` |
| D1 | Lưu menu, đơn và chi tiết đơn | `DB`, thư mục `migrations/` |
| R2 | Lưu object ảnh sản phẩm do admin tải lên | `PRODUCT_IMAGES`, endpoint upload ảnh |
| Workers AI | Tạo embedding và câu trả lời chatbot | Binding `AI`, `/api/chat` |
| Vectorize | Truy xuất các đoạn FAQ liên quan cho chatbot | Binding `MENU_VECTORIZE` |
| Catalog stream | Nhận sự kiện page view và tương tác | Middleware và `/api/catalog/interaction` |
| GHN/VNPay | Tùy chọn giao hàng/thanh toán | Module `src/ghn.ts`, `src/vnpay.ts` |

Mô hình phù hợp là **modular monolith/serverless**: một Worker chứa API và nghiệp vụ, giao diện tĩnh được phục vụ cùng ứng dụng. Báo cáo không gọi đây là microservices. Một số binding thừa trong cấu hình (`moc_cafe_db`, `s`) chưa được giải thích trong interface/logic hiện tại; cần rà soát và bỏ hoặc xác định rõ mục đích trước khi deploy.

![Sơ đồ kiến trúc logic Mộc Café](figures/architecture.png)

**Hình 2.1.** Các thành phần logic và luồng tích hợp theo mã nguồn; không biểu thị trạng thái deployment production.

## 2.2. Thông tin dịch vụ và giao diện sau đăng nhập

Sau khi tạo tài khoản Cloudflare và đăng nhập Dashboard, người triển khai có thể quản lý các sản phẩm từ thanh điều hướng Dashboard. Tên menu có thể thay đổi theo phiên bản giao diện/tài khoản; các đường dẫn dưới đây là vị trí chức năng cần tìm, không phải ảnh chụp một tài khoản project:

| Khu vực Dashboard | Thao tác tương ứng |
|---|---|
| Workers & Pages | Xem Worker đã deploy, deployment/version, domain/route, logs và settings |
| D1 SQL Database | Tạo database, xem database ID, chạy query/migration và theo dõi dữ liệu |
| R2 Object Storage | Tạo bucket, xem object và đặt chính sách truy cập phù hợp |
| Workers AI | Kiểm tra khả năng dùng model và binding AI cho Worker |
| Vectorize | Tạo index với số chiều/metric đúng với embedding; xem index và upsert/query vector |
| Worker Settings / Variables and Secrets | Khai báo biến thường và secrets; giá trị bí mật không nên hiển thị hoặc đưa vào báo cáo |
| Analytics / Observability | Theo dõi request, lỗi và logs tùy sản phẩm/gói được bật |

Việc nhìn thấy sản phẩm trong Dashboard không chứng minh ứng dụng đã hoạt động. Mỗi binding phải trỏ đúng tài nguyên; migration phải chạy đúng database; secret phải có giá trị hợp lệ; sau deploy cần kiểm tra HTTP và nghiệp vụ.

## 2.3. Tính hợp lý với bài toán

Workers phù hợp với API đặt món có lượng xử lý ngắn theo request và phục vụ gần người dùng; Workers Assets tránh phải quản lý một máy chủ web riêng. D1 là nơi hợp lý để lưu các quan hệ menu–đơn–chi tiết đơn; R2 phù hợp với ảnh sản phẩm là object độc lập. Workers AI/Vectorize hỗ trợ chatbot có truy xuất; Catalog stream tách luồng telemetry khỏi dữ liệu giao dịch. Tổ hợp này cho phép nhóm triển khai một mini project mà không phải vận hành máy chủ ảo thường trực.

Những đánh đổi cần trình bày: giới hạn/kích thước/chi phí phụ thuộc gói và cách dùng; D1/R2 cần binding và migration chính xác; tích hợp bên ngoài phụ thuộc credentials, hạn mức và sandbox; cấu hình service không thay thế kiểm thử tải, backup, bảo mật hoặc quy trình vận hành. Mã nguồn chưa cung cấp số đo chi phí, latency, uptime hay quy mô người dùng, nên báo cáo không kết luận lợi ích định lượng.

## 2.4. Ranh giới xác minh

Đã quan sát mã nguồn cấu hình Workers, D1/R2, AI, Vectorize, endpoint GHN/VNPay và giao diện local. Chưa có ảnh chụp Cloudflare Dashboard đăng nhập, URL Worker production, log deployment thành công, test sandbox GHN/VNPay hoặc truy vấn Catalog production. Vì vậy phần tiếp theo là hướng dẫn triển khai dự kiến; không khẳng định project đã được deploy lên tài khoản Cloudflare thật.

# PHẦN 3. PHÂN CÔNG CÔNG VIỆC TRONG NHÓM

## 3.1. Nguyên tắc phân công

Workspace không có biên bản phân công hoặc danh sách thành viên đầy đủ. Bảng dưới đây là **mẫu phân công đề xuất**, không phải ghi nhận lịch sử làm việc. Nhóm cần thay các ô “Thành viên …” bằng họ tên/MSSV và điều chỉnh tỷ trọng theo đóng góp thực tế. Nếu nhóm ít hơn năm người, có thể gộp các vai trò; nếu nhiều hơn, có thể chia nhỏ kiểm thử và nội dung báo cáo.

| Vai trò | Người phụ trách (cần cập nhật) | Nhiệm vụ chính | Sản phẩm bàn giao dự kiến | Tỷ trọng tham khảo |
|---|---|---|---|---:|
| Điều phối/Phân tích | Thành viên 1: [Họ tên, MSSV] | Chốt phạm vi, use case, tiêu chí, điều phối và tổng hợp nội dung | Yêu cầu, kế hoạch, nội dung phần 1–4 | 20% |
| Giao diện khách | Thành viên 2: [Họ tên, MSSV] | Menu, bộ lọc, giỏ, checkout, responsive, chatbot UI | `public/index.html`, `app.js`, CSS, `chat.js` | 20% |
| API và nghiệp vụ | Thành viên 3: [Họ tên, MSSV] | API Hono, validate, tạo đơn, admin, thanh toán/giao hàng | `src/index.ts`, `validation.ts`, module GHN/VNPay | 20% |
| Cloud và dữ liệu | Thành viên 4: [Họ tên, MSSV] | D1 migrations, R2/AI/Vectorize bindings, cấu hình Wrangler và quy trình deploy | `migrations/`, `wrangler.jsonc`, hướng dẫn deploy | 20% |
| Kiểm thử/tài liệu | Thành viên 5: [Họ tên, MSSV] | Test case, kiểm thử giao diện/API, ảnh minh họa, biên tập và kiểm tra báo cáo | `tests/`, bằng chứng kiểm thử, báo cáo cuối | 20% |

Tỷ trọng chỉ là mốc để thảo luận, không dùng để xác nhận điểm đóng góp. Nhóm nên lưu lại ngày hoàn thành, pull request/commit hoặc nhật ký làm việc để có căn cứ thay thế bảng mẫu.

## 3.2. Phối hợp và quản lý thay đổi

1. Thống nhất nhánh làm việc và quy tắc review; tránh nhiều người sửa đồng thời cùng một module.
2. Thay đổi schema phải đi qua migration mới, không chỉnh dữ liệu production thủ công mà không có kế hoạch sao lưu.
3. Thay đổi endpoint cần cập nhật frontend và test tương ứng.
4. Credentials được chia sẻ qua secret manager/Cloudflare settings; không gửi trong báo cáo, screenshot, commit hoặc chat nhóm công khai.
5. Người điều phối xác nhận checklist nghiệm thu trước khi nhóm kết luận một chức năng hoàn tất.

# PHẦN 4. KẾ HOẠCH DỰ KIẾN HOÀN THÀNH MINI PROJECT

## 4.1. Kế hoạch theo giai đoạn

Kế hoạch tham khảo dưới đây giả định nhóm có khoảng hai tuần làm việc. Ngày bắt đầu/kết thúc phải được thay bằng lịch học phần thật. Giai đoạn có thể chạy song song khi giao diện, API và dữ liệu đã thống nhất contract.

| Giai đoạn | Thời lượng dự kiến | Nội dung | Kết quả dự kiến | Phụ trách |
|---|---:|---|---|---|
| 1. Khảo sát và chốt yêu cầu | Ngày 1–2 | Xác định tác nhân, luồng đặt món, dữ liệu input/output, ranh giới | Tài liệu yêu cầu, use case, tiêu chí nghiệm thu | Điều phối + cả nhóm |
| 2. Thiết kế dữ liệu/kiến trúc | Ngày 3 | Chọn Cloudflare, vẽ kiến trúc, thiết kế schema/API | ERD, danh sách binding, API contract | API + Cloud |
| 3. Xây dựng giao diện | Ngày 4–7 | Menu, bộ lọc, giỏ, checkout, trang admin, chatbot UI | Luồng UI chạy trên local | Frontend |
| 4. Xây dựng API/tích hợp | Ngày 4–8 | Validation, tạo đơn, trạng thái admin, tích hợp tùy chọn | Worker API, mock/sandbox được cấu hình | Backend |
| 5. Tích hợp Cloud | Ngày 8–9 | Tạo D1/R2/Vectorize, cấu hình secret, migrate, deploy staging | Deployment preview và checklist vận hành | Cloud + Backend |
| 6. Kiểm thử và sửa lỗi | Ngày 10–11 | Typecheck, unit, API, responsive, test tích hợp sandbox | Biên bản test, lỗi đã xử lý | QA + cả nhóm |
| 7. Hoàn thiện báo cáo/demo | Ngày 12–14 | Chụp ảnh, rà soát bằng chứng, tập demo, cập nhật tài liệu | Báo cáo, sản phẩm demo, phân công/đóng góp | Điều phối + cả nhóm |

## 4.2. Mốc nghiệm thu đề xuất

- **Mốc A — Bài toán rõ:** có input/output, sơ đồ luồng và danh sách phạm vi/ngoài phạm vi.
- **Mốc B — Chạy local:** menu tải được; API health/products phản hồi; giỏ hoạt động.
- **Mốc C — Luồng đặt món:** request sai bị từ chối; request hợp lệ tạo đơn trong D1 local; giá được lấy lại ở máy chủ.
- **Mốc D — Admin:** token sai không được phép; thao tác quản trị được kiểm tra với dữ liệu thử nghiệm.
- **Mốc E — Tích hợp ngoài:** GHN/VNPay/AI/Catalog thử ở sandbox/preview nếu có tài khoản; nếu chưa có thì ghi rõ là chưa xác minh.
- **Mốc F — Bàn giao:** kiểm thử chạy lại, không để secret trong repository, ảnh chụp có chú thích môi trường.

## 4.3. Rủi ro kế hoạch

Rủi ro chính là thiếu tài khoản/credentials của dịch vụ ngoài; lỗi cấu hình binding hoặc ID database; schema local đã tồn tại nhưng migration journal không đồng bộ; chậm tích hợp API bên thứ ba; thiếu thành viên cung cấp thông tin cá nhân/tổ chức cho bìa. Biện pháp giảm thiểu gồm dùng dữ liệu giả ở local, kiểm tra status migration trước khi áp dụng, ưu tiên hoàn thành luồng cốt lõi trước, và không để phần phụ thuộc dịch vụ ngoài làm chặn giao diện/validation.

# PHẦN 5. HƯỚNG DẪN TRIỂN KHAI LÊN CLOUD CLOUDFLARE

## 5.1. Sơ đồ luồng triển khai

![Sơ đồ minh họa các bước triển khai Cloudflare](figures/deploy-flow.png)

**Hình 5.1.** Luồng triển khai tham khảo. Đây là sơ đồ quy trình do báo cáo tạo, không phải ảnh chụp dashboard hay bằng chứng đã triển khai production.

## 5.2. Chuẩn bị tài khoản và công cụ

1. Tạo/đăng nhập tài khoản Cloudflare; bật xác thực đa yếu tố cho tài khoản có quyền triển khai.
2. Cài Node.js theo phiên bản nêu trong README của project và cài dependencies bằng `npm install`.
3. Xác thực Wrangler bằng `npx wrangler login`; kiểm tra tài khoản hiện hành bằng `npx wrangler whoami`.
4. Tạo môi trường staging/preview riêng để tránh chạy migration hoặc đặt đơn thử trên dữ liệu production.
5. Kiểm tra `wrangler.jsonc` và xóa binding thừa/chưa dùng hoặc ghi rõ mục đích. Đặc biệt, xác nhận D1 database ID và tên R2 binding trước khi chạy lệnh `--remote`.

## 5.3. Tạo tài nguyên Cloud

Tại Dashboard hoặc Wrangler CLI, tạo các tài nguyên theo tên dự kiến trong project:

```powershell
npx wrangler d1 create moc-cafe-db
npx wrangler r2 bucket create moc-cafe-product-images
npx wrangler vectorize create moc-cafe-menu --dimensions=768 --metric=cosine
```

Sau khi tạo D1, lấy ID do Cloudflare trả về và cập nhật đúng trường `database_id` cho binding `DB` trong `wrangler.jsonc`. Xác nhận R2 bucket name trùng chính xác với `PRODUCT_IMAGES`. Vectorize index cần số chiều và metric phù hợp với mô hình embedding đang dùng. Workers AI phải sẵn sàng cho tài khoản và được binding với tên `AI`.

Không sao chép ID mẫu/placeholder vào production. Không khai báo binding tới tài nguyên production trong môi trường local nếu không chủ ý; `remote: true` có thể khiến lệnh local truy cập dịch vụ thật.

## 5.4. Khai báo biến và secrets

Giữ biến không bí mật như phí giao thủ công hoặc URL sandbox trong `vars` nếu phù hợp. Khai báo secret qua Wrangler hoặc Dashboard → Worker → Settings → Variables and Secrets. Ví dụ tên secret cần thiết tùy luồng:

```powershell
npx wrangler secret put ADMIN_TOKEN
npx wrangler secret put CATALOG_STREAM_URL
npx wrangler secret put GHN_TOKEN
npx wrangler secret put GHN_SHOP_ID
npx wrangler secret put VNPAY_TMN_CODE
npx wrangler secret put VNPAY_HASH_SECRET
```

Chỉ tạo secret cho chức năng được sử dụng; giá trị nhập tương tác tại dấu nhắc, không đưa vào dòng lệnh có thể lưu history. `ADMIN_TOKEN` phải dài, ngẫu nhiên và chỉ chia sẻ với người vận hành. URL ingest Catalog cũng được xem là thông tin cấu hình riêng của project: không in giá trị vào tài liệu, screenshot hoặc log. Bank settings có thể được trả tới trình duyệt để hiển thị hướng dẫn thanh toán, vì vậy chỉ cấu hình tài khoản nhận tiền công khai của quán, không dùng thông tin cá nhân không được phép.

Nếu bật GHN, cấu hình đủ thông tin điểm gửi (tên, số điện thoại, địa chỉ, mã/tên phường và quận) cùng shop ID/token. Nếu bật VNPay, cấu hình merchant code/hash secret riêng cho sandbox trước, xác nhận quy trình IPN sau khi có URL Worker. Không chuyển sang production chỉ để tạo ảnh demo.

## 5.5. Áp dụng schema và triển khai Worker

Trước khi chạy migration từ đầu, kiểm tra migration status và database mục tiêu. Khi môi trường mới đã được xác nhận:

```powershell
npm run typecheck
npm test
npm run db:migrate:remote
npm run deploy
```

Đọc kỹ nội dung Wrangler cho biết đang thao tác với **remote** database nào trước khi xác nhận. Tránh áp dụng migration vào database đang có dữ liệu mà chưa kiểm tra backup/restore. Sau deploy, lấy URL Worker do Wrangler/Dashboard cung cấp; không tự đoán URL.

## 5.6. Khởi tạo chatbot và cấu hình dịch vụ đối tác

Sau khi AI binding, Vectorize và quyền admin đã được xác minh, chạy endpoint seed FAQ theo hướng dẫn README bằng token quản trị qua header Authorization. Không đưa token vào screenshot, shell history chia sẻ hoặc báo cáo. Chatbot lấy menu và giá hiện tại trực tiếp từ D1; Vectorize phục vụ truy xuất đoạn FAQ.

Đối với VNPay, đăng ký URL IPN phù hợp trong Merchant Portal sandbox và thực hiện giao dịch kiểm thử theo tài khoản test được cấp. Đối với GHN, xác minh địa chỉ người gửi, báo phí, tạo/làm mới vận đơn trong môi trường thử. Không ghi nhận “đã tích hợp thành công” chỉ dựa vào việc mã nguồn có module gọi API.

## 5.7. Kiểm tra sau triển khai

| Bước | Kiểm tra | Kết quả mong đợi |
|---|---|---|
| 1 | Mở trang gốc qua HTTPS | HTML và CSS tải thành công |
| 2 | Gọi `/api/health`, `/api/products`, `/api/config` | JSON hợp lệ; không lộ secret |
| 3 | Xem menu trên điện thoại/máy tính | Món, giá và ảnh phù hợp; lỗi asset có thông báo/fallback |
| 4 | Thử tạo đơn pickup/delivery ở staging | Validation hoạt động; máy chủ tính giá từ DB |
| 5 | Mở `/admin.html` | Token sai bị từ chối; token đúng chỉ cấp quyền cần thiết |
| 6 | Thử chatbot, GHN, VNPay | Chỉ ghi nhận pass nếu có phản hồi sandbox kiểm chứng |
| 7 | Kiểm tra Catalog | Sự kiện có page_view/tương tác, timestamp, country, device; thống kê khoảng 24 giờ |
| 8 | Theo dõi logs | Có thể phát hiện lỗi; không ghi token, payload nhạy cảm hoặc URL secret |

Mã nguồn cấu hình Catalog gửi dữ liệu bất đồng bộ; nếu thiếu URL secret, local có thể log lỗi ingest. Một lần chạy local trong đợt lập báo cáo ghi nhận request trang gốc vẫn trả 200 nhưng ghi lỗi do biến URL Catalog chưa được cấu hình. Trước khi demo cần dùng cấu hình test hợp lệ hoặc tắt/giả lập sink theo cách an toàn; không dùng endpoint production tùy tiện.

## 5.8. Bằng chứng triển khai và giới hạn

Ảnh giao diện trong báo cáo được chụp tại `http://127.0.0.1:8787` (local), không phải địa chỉ Cloudflare production. Lần thử `npm run db:migrate:local` trong môi trường khảo sát bị dừng do bảng `products` đã có sẵn trong khi Wrangler liệt kê lại các migration. Không tiếp tục xóa/reset dữ liệu; cần kiểm tra local migration journal/SQLite state riêng trước lần chạy lại. Đây không phải bằng chứng về lỗi của remote Cloudflare database, cũng không phải bằng chứng migration production đã thành công.

# PHẦN 6. KẾT QUẢ, GIAO DIỆN VÀ HƯỚNG DẪN SỬ DỤNG SẢN PHẨM

## 6.1. Kết quả hiện có

Repository có giao diện khách, giao diện admin, Worker API, các migration, test đơn vị và cấu hình cho dịch vụ Cloud. Dữ liệu seed trong migration chứa 18 sản phẩm mẫu. Giao diện local đã trả trang HTML, API menu và cấu hình thành công khi chụp ảnh; không có đơn thật hoặc dữ liệu production được đưa vào ảnh.

![Giao diện trang chủ và thực đơn Mộc Café chạy local](figures/ui-home-local.png)

**Hình 6.1.** Trang chủ và thực đơn trong môi trường local. Ảnh thể hiện giao diện đã chạy, không xác nhận deployment Cloudflare.

![Giao diện đăng nhập quản trị Mộc Café chạy local](figures/admin-login-local.png)

**Hình 6.2.** Trang đăng nhập admin. Ảnh không chứa token; sau khi đăng nhập, token được lưu trong sessionStorage của tab. Không có ảnh chụp danh sách đơn có dữ liệu thật.

## 6.2. Hướng dẫn khách đặt món

1. Mở trang chủ và kéo tới khu vực “Món đang phục vụ hôm nay”.
2. Chọn bộ lọc danh mục nếu muốn thu hẹp thực đơn; xem tên, mô tả và giá.
3. Nhấn nút dấu cộng trên thẻ sản phẩm để thêm vào giỏ; mở nút “Giỏ hàng” để xem và thay đổi số lượng.
4. Chọn tiếp tục đặt món; nhập thông tin liên hệ và chọn nhận tại quán hoặc giao hàng.
5. Nếu chọn giao hàng, nhập/chọn thông tin địa chỉ. Khi GHN được cấu hình, lựa chọn địa chỉ và phí có thể phụ thuộc API GHN; nếu chưa cấu hình, README mô tả phí thủ công và địa chỉ dạng văn bản.
6. Chọn phương thức thanh toán khả dụng và xác nhận đơn. Với VNPay, chỉ tiếp tục nếu cấu hình merchant được bật; với chuyển khoản, hướng dẫn/QR chỉ hiện theo cấu hình ngân hàng.
7. Lưu ý chatbot hỗ trợ câu hỏi về menu, giá và dịch vụ nhưng không tra cứu đơn, xác nhận tiền, hủy đơn hoặc hoàn tiền.

Giỏ hàng được lưu trên trình duyệt. Khi tạo đơn, server kiểm tra lại sản phẩm còn bán và giá trong D1. Không gửi thông tin nhạy cảm như mật khẩu, OTP hoặc dữ liệu thẻ cho chatbot.

## 6.3. Hướng dẫn quản trị

1. Người có quyền vận hành mở `/admin.html`.
2. Nhập `ADMIN_TOKEN` đã được quản lý an toàn; không dùng token demo hoặc chia sẻ trên máy công cộng.
3. Xem danh sách tối đa 100 đơn mới nhất; giao diện hiện lọc dữ liệu tải về ở trình duyệt.
4. Mở chi tiết để xem thông tin nhận hàng và món; cập nhật trạng thái theo quy trình quán.
5. Với chuyển khoản, nhân viên tự đối chiếu giao dịch trong tài khoản ngân hàng rồi mới chọn xác nhận đã thanh toán; project không tự xác minh giao dịch ngân hàng.
6. Với GHN, chỉ tạo/làm mới vận đơn khi tích hợp và dữ liệu điểm gửi hợp lệ; nếu đã tạo vận đơn, xử lý hủy với GHN trước khi thao tác hủy đơn nội bộ.
7. Tải ảnh chỉ cho admin; định dạng chấp nhận JPEG/PNG/WebP, giới hạn 1 byte–5 MB. Ảnh được đưa lên R2 và khóa ảnh liên kết với sản phẩm trong D1.
8. Đăng xuất/xóa token khỏi session khi kết thúc. Mã nguồn admin hiện dùng token dùng chung, không có tài khoản theo từng nhân viên hoặc phân quyền nhiều vai trò.

## 6.4. Chatbot và thống kê truy cập

Chatbot nằm ở nút “Chat với Mộc”. Người dùng nhập câu hỏi ngắn; ứng dụng gửi tối đa tám phần lịch sử hội thoại, mỗi thông điệp tối đa 500 ký tự. API đọc menu đang bán từ D1, truy xuất FAQ bằng Vectorize, rồi gọi model Workers AI để tạo câu trả lời. Hệ thống được hướng dẫn không tự khẳng định tồn kho, trạng thái đơn, giao dịch hoặc hoàn tiền nếu không có dữ liệu xác minh. Model và tài nguyên AI cần được cấu hình, do đó giao diện hiện hữu không đồng nghĩa chatbot đã được kiểm thử trên tài khoản thật.

Luồng analytics ghi nhận page view khi có GET HTML phù hợp; sự kiện tương tác có loại `click`, `submit` hoặc `change`, cùng target và path đã giới hạn định dạng. Metadata sự kiện không ghi giá trị người dùng nhập theo README, nhưng payload còn có IP đầy đủ. Để thống kê 24 giờ, phía Catalog cần lọc `meta.event_type = page_view`, giới hạn `time` theo timestamp 24 giờ gần nhất, rồi nhóm theo `country` và `device`. Cần phân biệt số sự kiện page view với số người dùng duy nhất; mã nguồn hiện không cung cấp cơ chế nhận diện người dùng duy nhất.

## 6.5. Kiểm thử và đánh giá

Ngày 22/11/2026, `npm run typecheck` hoàn tất thành công; `npm test` pass 4 file/15 test (`catalog-stream`, `chat`, `order-validation`, `payment-and-shipping`). Bộ test kiểm tra các nhánh validation, chatbot/Catalog và logic thanh toán/giao hàng trong phạm vi test hiện có; chưa thay thế integration test với D1/R2, E2E trình duyệt, kiểm thử tải, bảo mật hoặc test thật với GHN/VNPay/AI/Catalog.

| Nội dung | Mức bằng chứng |
|---|---|
| TypeScript typecheck | Đã chạy ngày 22/11/2026: thành công |
| Unit test | Đã chạy ngày 22/11/2026: 4 file, 15 test pass |
| Giao diện home/admin | Mở được local và có ảnh chụp trong báo cáo |
| Đọc menu qua API local | Quan sát thành công trong phiên chụp giao diện |
| Migrate D1 sạch từ đầu | Chưa xác minh; lần chạy local xung đột với bảng tồn tại |
| GHN/VNPay/R2/AI/Vectorize thật | Chưa xác minh end-to-end |
| Catalog production/24h | Chưa xác minh; không có truy vấn/dataset thật kèm theo |
| Deploy production | Chưa có bằng chứng deployment thành công |

## 6.6. Hạn chế đã biết

Trang admin trả tối đa 100 đơn mới nhất; bộ lọc hiện tại lọc trên client và mã nguồn có vấn đề ở vị trí đăng ký listener/timer tìm kiếm và tự làm mới. Do đó không được khẳng định tự làm mới hoạt động ổn định. `shipping_label_url` có trong schema nhưng chưa thấy luồng ghi/trả trường này. Hai binding cấu hình cần được rà soát. Luồng bank transfer cần xác nhận thủ công. Các hạn chế này nên được đưa vào demo và kế hoạch cải tiến, không nên che đi bằng mô tả chức năng quá mức.

# PHẦN 7. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 7.1. Kết luận

Mini project giải quyết bài toán nhận đơn trực tuyến cho một quán cà phê bằng một ứng dụng web gồm giao diện khách, API nghiệp vụ, trang admin và lưu trữ dữ liệu trên nền tảng Cloud. Lựa chọn Cloudflare Workers/D1/R2 phù hợp với kiến trúc gọn, cùng origin và triển khai serverless; Workers AI/Vectorize bổ sung khả năng tư vấn, trong khi Catalog stream phục vụ phân tích sự kiện. Điểm đáng chú ý về kỹ thuật là máy chủ truy vấn lại giá sản phẩm trước khi ghi đơn và các luồng tích hợp được bật theo điều kiện cấu hình.

Ở thời điểm lập báo cáo, có bằng chứng về mã nguồn, giao diện local và cấu trúc test; chưa có bằng chứng production. Một lỗi trạng thái migration local cùng secret thiếu cấu hình cho thấy cần hoàn tất kiểm tra môi trường trước khi tuyên bố hệ thống đã triển khai. Kết luận của báo cáo vì vậy giới hạn ở khả năng thiết kế/triển khai theo source; không đại diện cho mức sẵn sàng vận hành thương mại.

## 7.2. Hướng phát triển ưu tiên

1. **Ổn định môi trường triển khai:** chuẩn hóa binding, tách staging/production, xác nhận migration history và quy trình backup/restore trước khi cập nhật dữ liệu.
2. **Tăng độ tin cậy đơn hàng:** bổ sung idempotency, kiểm thử cạnh tranh/trạng thái, và cảnh báo khi ghi đơn hoặc tích hợp ngoài thất bại.
3. **Cải thiện admin:** sửa listener/timer tìm kiếm và làm mới, phân trang API, xác thực theo người dùng, RBAC/MFA và audit log.
4. **Hoàn thiện thanh toán/giao nhận:** kiểm thử VNPay/GHN sandbox, xử lý webhook lặp, quy trình đối soát/chuyển khoản, quy tắc hủy và hoàn tiền rõ ràng.
5. **Bảo vệ dữ liệu:** đánh giá việc thu thập IP, thông báo quyền riêng tư, giới hạn thời gian lưu, kiểm soát truy cập Catalog và cân nhắc giảm/ẩn danh dữ liệu.
6. **Đảm bảo chất lượng:** thêm integration/E2E test, test responsive/accessibility, kiểm tra lỗi khi AI hoặc dịch vụ ngoài không khả dụng.
7. **Vận hành:** thiết lập dashboard/log/alert, ngân sách/hạn mức, theo dõi lỗi và diễn tập khôi phục.
8. **Mở rộng nghiệp vụ:** tồn kho, khuyến mãi, lịch sử khách hàng, báo cáo doanh thu và đa chi nhánh chỉ triển khai khi có yêu cầu nghiệp vụ rõ.

## 7.3. Kết luận cuối

Sản phẩm có nền tảng chức năng để minh họa một mini project Cloud: khách đặt món, nhân viên xử lý, dữ liệu giao dịch được lưu trữ, AI hỗ trợ hỏi đáp và sự kiện có thể được gửi tới dịch vụ phân tích. Để nâng từ bản demo lên dịch vụ đáng tin cậy, nhóm cần hoàn thiện triển khai staging, kiểm chứng tích hợp, giải quyết các hạn chế kỹ thuật đã nêu và bổ sung thông tin thành viên cũng như bằng chứng tiến độ thật.

## TÀI LIỆU THAM KHẢO

1. Cloudflare Developers, *Workers Documentation*, https://developers.cloudflare.com/workers/
2. Cloudflare Developers, *D1 Documentation*, https://developers.cloudflare.com/d1/
3. Cloudflare Developers, *R2 Documentation*, https://developers.cloudflare.com/r2/
4. Cloudflare Developers, *Workers AI Documentation*, https://developers.cloudflare.com/workers-ai/
5. Cloudflare Developers, *Vectorize Documentation*, https://developers.cloudflare.com/vectorize/
6. Hono, *Hono Documentation*, https://hono.dev/docs/
7. Zod, *Zod Documentation*, https://zod.dev/
8. Vitest, *Vitest Documentation*, https://vitest.dev/
9. Giao Hàng Nhanh, *GHN API Documentation*, https://api.ghn.vn/home/docs
10. VNPay, *Tài liệu và cổng kiểm thử VNPay*, https://sandbox.vnpayment.vn/
11. Mã nguồn mini project Mộc Café: `src/`, `public/`, `migrations/`, `tests/`, `wrangler.jsonc`, `README.md`.

## PHỤ LỤC A. CẤU TRÚC MÃ NGUỒN TIÊU BIỂU

| Đường dẫn | Nội dung |
|---|---|
| `src/index.ts` | Hono routes, D1, Catalog, chatbot, admin và luồng đơn |
| `src/validation.ts` | Schema kiểm tra request |
| `src/ghn.ts` | Client và logic tích hợp GHN |
| `src/vnpay.ts` | Tạo URL và xác minh chữ ký VNPay |
| `src/chat-policy.ts` | Quy tắc phản hồi chatbot |
| `src/data/menu.ts` | Chuẩn bị nội dung menu/FAQ phục vụ retrieval |
| `public/index.html`, `app.js`, `app.css` | Giao diện và luồng khách |
| `public/admin.html`, `admin.js`, `admin.css` | Giao diện quản trị |
| `public/chat.js` | Giao diện chatbot |
| `migrations/` | Schema và dữ liệu menu mẫu |
| `tests/` | Test đơn vị hiện có |
| `wrangler.jsonc` | Worker, assets, bindings và biến cấu hình |

## PHỤ LỤC B. CHECKLIST TRƯỚC KHI NỘP

- [ ] Điền trường, khoa, học phần, giảng viên, địa điểm, tên và MSSV thực tế.
- [ ] Chỉnh bảng phân công theo đóng góp thật; không giữ tỷ trọng minh họa nếu không đúng.
- [ ] Điền ngày bắt đầu/kết thúc thực tế vào kế hoạch hoặc ghi rõ đây là kế hoạch dự kiến.
- [ ] Chạy lại `npm run typecheck` và `npm test`; cập nhật kết quả đúng với lần chạy cuối.
- [ ] Chỉ thêm ảnh Dashboard/deployment nếu có thể chụp từ tài khoản được phép; che email, ID nhạy cảm và mọi secret.
- [ ] Cập nhật mục lục trong Word bằng **Update Field → Update entire table**.
- [ ] Không thay trạng thái “chưa xác minh” nếu chưa có log, ảnh hoặc kết quả test làm bằng chứng.
- [ ] Không đưa URL ingest, token admin, token GHN, secret VNPay hoặc thông tin tài khoản thật vào báo cáo.
